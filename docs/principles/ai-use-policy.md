# AI-use policy

How I use AI coding agents (such as Claude Code) in my repos.

## Principles

1. **I own the result.** An agent writes code and explains it. I review every change, and I'm the only one who merges.
2. **Same bar as human work.** AI-written changes follow the same [standards](../standards/index.md), pass the same CI and go through the same [pull request process](../standards/git-and-prs.md).
3. **Layered guardrails, honestly described.** GitHub enforces the hard limits; local checks catch mistakes early. See [Agent guardrails](#agent-guardrails) for exactly what each layer does - and doesn't - cover.
4. **Transparency.** Repos built with AI help say so in their README.
5. **No secrets or private data in prompts.** Credentials, tokens and other people's personal data never go to an AI tool.

## Agent guardrails

| Layer | What it enforces | Strength |
| --- | --- | --- |
| GitHub ruleset on `main` | Every change arrives through a pull request with all required checks passing. No force-push to `main`, no deleting it. Applies to everyone, including me. | **Hard** - enforced by GitHub |
| Claude Code hook and permission rules (`.claude/`) | Blocks force-push, pushes to `main`, committing on `main`, discarding work (`reset --hard`, `clean -f`, `checkout -- .` ...), deleting branches, rewriting history, pushing tags, and merging, approving or writing to GitHub through `gh`. Asks before an agent edits its own guardrails, workflows or `AGENTS.md`. Fails closed when unsure. Covered by tests in CI. | **Best effort** - a tripwire for mistakes |
| `AGENTS.md` | Conventions, workflow, when to stop and ask. | **Instructions only** |

### Known gaps

- **The ruleset requires no approvals.** GitHub doesn't let me approve my own pull requests, so a required approval would block every merge. The control is that only I merge.
- **Agents use my GitHub credentials.** A determined agent could find a command the hook doesn't recognise and use my access. The fix is giving agents their own token without merge or admin rights - tracked as a follow-up.
- **The hook only sees shell commands** run through Claude Code's Bash and PowerShell tools in a repo that contains it.

## What agents may and may not do

| Allowed | Not allowed |
| --- | --- |
| Create branches, commit and push feature branches | Push or commit to `main`; merge or approve pull requests |
| Open and update pull requests | Force-push, `git reset --hard`, `git clean -f`, or otherwise discard work |
| Run tests, linters and builds | Delete branches or rewrite history |
| Propose dependency updates | Create tags or releases |
| Read from the GitHub API | Write to the GitHub API, change repo settings, secrets or auth |
| Propose changes to their own guardrails, with my explicit OK | Change their guardrails, workflows or `AGENTS.md` without asking |

_TODO: review this policy every six months._
