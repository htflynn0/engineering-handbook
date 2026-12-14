# AI-use policy

How I use AI coding agents (such as Claude Code) in my repos.

## Principles

1. **I own the result.** An agent writes code and explains it; I review and approve every change. Nothing merges without my approval.
2. **Same bar as human work.** AI-written changes follow the same [standards](../standards/index.md), pass the same CI and go through the same [pull request process](../standards/git-and-prs.md).
3. **Guardrails, not trust.** Agents run under enforced limits: they cannot push to `main`, force-push, delete branches or discard work. See [Agent guardrails](#agent-guardrails).
4. **Transparency.** Repos built with AI help say so in their README.
5. **No secrets or private data in prompts.** Credentials, tokens and other people's personal data never go to an AI tool.

## Agent guardrails

Every repo has:

- an `AGENTS.md` with the rules agents must follow (and a `CLAUDE.md` that imports it);
- project Claude Code settings that block destructive Git commands;
- a branch ruleset on `main` that requires a pull request and passing checks - enforced by GitHub, whatever tool is used.

## What agents may and may not do

| Allowed | Not allowed |
| --- | --- |
| Create branches, commit, push feature branches | Push to `main` or merge pull requests |
| Open pull requests | Force-push, `git reset --hard`, `git clean -f` |
| Run tests, linters and builds | Delete branches |
| Propose dependency updates | Handle credentials or change repo security settings |

_TODO: review this policy every six months._
