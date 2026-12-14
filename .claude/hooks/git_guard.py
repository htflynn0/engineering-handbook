#!/usr/bin/env python3
"""Claude Code PreToolUse hook: block destructive or main-branch Git commands.

Reads the tool call as JSON on stdin. Exit code 2 blocks the call and shows
stderr to Claude; exit code 0 allows it. See AGENTS.md for the rules.
"""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys

PROTECTED_BRANCHES = {"main", "master"}

# Split a shell line into separate commands on ; && || | and newlines.
COMMAND_SEPARATORS = re.compile(r"&&|\|\||[;|\n]")

# Git global options that take a separate value, e.g. `git -C path push`.
GIT_OPTS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}


def git_subcommand(tokens: list[str]) -> tuple[str, list[str]] | None:
    """Return (subcommand, args) if tokens are a git command, else None."""
    # Skip leading env assignments such as GIT_TRACE=1.
    while tokens and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tokens[0]):
        tokens = tokens[1:]
    if not tokens or tokens[0].rsplit("/", 1)[-1] != "git":
        return None
    i = 1
    while i < len(tokens) and tokens[i].startswith("-"):
        i += 2 if tokens[i] in GIT_OPTS_WITH_VALUE else 1
    if i >= len(tokens):
        return None
    return tokens[i], tokens[i + 1 :]


def current_branch(cwd: str | None) -> str | None:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=cwd, capture_output=True, text=True, timeout=5, check=False,
        )
        return out.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def check_push(args: list[str], cwd: str | None) -> str | None:
    flags = [a for a in args if a.startswith("-")]
    positional = [a for a in args if not a.startswith("-")]

    if any(f in ("-f", "--force", "--force-with-lease", "--force-if-includes")
           or f.startswith("--force-with-lease=")
           or (re.fullmatch(r"-[a-zA-Z]+", f) and "f" in f)
           for f in flags):
        return "force-push is not allowed"
    if any(f in ("-d", "--delete", "--mirror", "--prune") for f in flags):
        return "deleting remote branches is not allowed"

    refspecs = positional[1:]  # positional[0] is the remote
    for ref in refspecs:
        if ref.startswith("+"):
            return "force-push (+refspec) is not allowed"
        if ref.startswith(":"):
            return "deleting remote branches is not allowed"
        target = ref.split(":", 1)[-1].removeprefix("refs/heads/")
        if target in PROTECTED_BRANCHES:
            return f"pushing directly to '{target}' is not allowed - open a pull request"
    if "--all" in flags:
        return "`git push --all` is not allowed - push a single feature branch"
    if not refspecs and current_branch(cwd) in PROTECTED_BRANCHES:
        return "you are on a protected branch; pushing it is not allowed - use a feature branch"
    return None


def check(sub: str, args: list[str], cwd: str | None) -> str | None:
    if sub == "push":
        return check_push(args, cwd)
    if sub == "reset" and "--hard" in args:
        return "`git reset --hard` is not allowed - it discards work"
    if sub == "clean" and any(
        a == "--force" or (re.fullmatch(r"-[a-zA-Z]+", a) and "f" in a) for a in args
    ):
        return "`git clean -f` is not allowed - it deletes untracked files"
    if sub == "branch" and any(
        a in ("-d", "-D", "--delete") or (re.fullmatch(r"-[a-zA-Z]+", a) and ("d" in a or "D" in a))
        for a in args
    ):
        return "deleting branches is not allowed"
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if payload.get("tool_name") != "Bash":
        return 0
    command = payload.get("tool_input", {}).get("command", "")
    cwd = payload.get("cwd")

    for part in COMMAND_SEPARATORS.split(command):
        try:
            tokens = shlex.split(part)
        except ValueError:
            tokens = part.split()
        parsed = git_subcommand(tokens)
        if not parsed:
            continue
        reason = check(*parsed, cwd)
        if reason:
            print(
                f"Blocked by git guardrail: {reason}. "
                "See AGENTS.md; ask htflynn0 if this is really needed.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
