# Changelog

Changes to the handbook's rules: principles, standards, playbooks, ADRs and the shared core of `AGENTS.md`.
Other repos say which shared core they follow by its version (`core vN`).
Newest first. Each pull request that changes a rule adds a line under **Unreleased**.

## Unreleased

- **New-repo playbook, faster settings:** a one-time account step turns on most security features for new repos; the
  two `main` rulesets are imported from the template's `.github/rulesets/` straight after the repo is created (required
  checks don't have to run first); `scripts/verify-settings.sh` replaces the hand-typed verification commands.
- **New-repo playbook:** start from
  [python-project-template](https://github.com/htflynn0/python-project-template), then do the settings by hand, with
  click paths, the order that works (required checks after the first pull request) and how to verify from the agent
  account. No longer a draft.
- **Security standard:** Dependabot malware alerts are part of the baseline.
- **Python and Testing standards are in force** ([ADR-0003](docs/architecture/adr/0003-python-toolchain.md)):
  Python latest stable minus one, Ruff (format and a curated lint rule set), mypy strict, `src/` layout, pytest with
  coverage reported but no minimum, unit tests offline with integration tests marked, and code-style rules for
  docstrings, type hints and errors.
- **Repeatable multi-model review:** four reviewer agents and a `/handbook-review` skill; reports and a decisions log
  in `reviews/`, which every review reads so declined findings aren't raised again.
- **Principles:** each principle now has a "why" and "in practice"; "Leave it better" (never defined) is replaced by
  "Enforce it, then say exactly what's enforced".
- **Standards:** Draft status shown per page with open questions instead of TODOs; new **Observability** draft;
  adding a dependency is a significant decision (Security).
- **Playbooks:** "when to use" and "last reviewed" on each; new **Recover from a bad change**; the new-repo checklist
  links to the standards instead of restating them and includes the settings from Groups C and D.
- **C4 conventions:** the example now follows the page's own rules (title, scope, key, one level); container diagrams
  only when there's more than one deployable unit.
- **CI/CD standard:** pin tools (uv, `uv.lock`) as well as actions; Dependabot for both with a 3-day cooldown; job
  timeouts; comment every write permission; zizmor workflow audit on every PR; PR checks never depend on external
  sites (external links are checked weekly and reported in an issue); a list of standard checks and one local command.
- **Security standard:** repo settings for SHA-pinned actions and a read-only default token; `SECURITY.md` with
  private vulnerability reporting.
- **Vulnerability playbook:** dismissed alerts get a `security-review` issue as their reminder.
- **Shared core v2.** Pull requests are squash-merged and their titles must be Conventional Commits (enforced by a
  required **PR title** check). Exceptions to a standard are recorded under **Exceptions** in a repo's `AGENTS.md`.
- **ADR process:** merging the pull request is the acceptance; statuses Accepted, Rejected, Deprecated, Superseded;
  only the status line may change after merge; ADR scope (cross-repo here, single-repo in that repo).
- **ADR-0002:** use awesome-nav for the site navigation; numbered ADRs appear in the navigation automatically.
- **Standards:** an Exceptions process; the Git & PRs standard now defines squash-only merging and PR titles.
- Added this changelog.

## 2026-12-14

- **Shared core v1** of `AGENTS.md`: portable rules for agents in every repo, a pull request template, and when to stop
  and ask ([#4](https://github.com/htflynn0/engineering-handbook/pull/4)).
- Agents work as a separate `htflynn0-bot` account; agent pull requests need the owner's approval
  ([#3](https://github.com/htflynn0/engineering-handbook/pull/3)).
- Hardened the Claude Code git guard (whole-command parsing, fails closed, 138 tests) and made the docs describe what's
  actually enforced ([#2](https://github.com/htflynn0/engineering-handbook/pull/2)).
- Initial handbook skeleton and ADR-0001: docs-as-code with MkDocs Material
  ([#1](https://github.com/htflynn0/engineering-handbook/pull/1)).
