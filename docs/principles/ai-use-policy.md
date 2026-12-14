# AI-use policy

**In one line: agents write, I approve and merge, and GitHub enforces it.**

How I use AI coding agents (such as Claude Code) in my repos.

_Last reviewed 2026-12-14 · next review by 2027-06-14._

## Principles

1. **I own the result.** An agent writes code and explains it. I review and approve every change it makes, and I'm the only one who merges.
2. **Same bar as human work.** AI-written changes follow the same [standards](../standards/index.md), pass the same CI and go through the same [pull request process](../standards/git-and-prs.md).
3. **Layered guardrails, honestly described.** GitHub enforces the hard limits; local checks catch mistakes early. See [Agent guardrails](#agent-guardrails) for exactly what each layer does - and doesn't - cover.
4. **Transparency.** Repos built with AI help say so in their README.
5. **No secrets or private data in prompts.** Credentials, tokens and other people's personal data never go to an AI tool.

## Agent guardrails

| Layer | What it enforces | Strength |
| --- | --- | --- |
| Separate agent account (`htflynn0-bot`) | Agents sign in to GitHub as a machine account with **Write** access only. It can push branches and open pull requests; it can't approve its own pull requests, merge without my approval, or change settings, rulesets or secrets. My own credentials never live where agents run. | **Hard** - enforced by GitHub permissions |
| GitHub rulesets on `main` | **Protect main:** every change arrives through a pull request with all required checks passing; no force-push, no deletion; nobody can bypass it. **Require approval:** one approval, dismissed if new commits are pushed, and the last pusher can't approve. I can bypass _only this approval rule_, only when merging my own pull requests (I can't approve my own) - never the checks. | **Hard** - enforced by GitHub |
| Claude Code hook and permission rules (`.claude/`) | Blocks force-push, pushes to `main`, committing on `main`, discarding work (`reset --hard`, `clean -f`, `checkout -- .` ...), deleting branches, rewriting history, pushing tags, and merging, approving or writing to GitHub through `gh`. Asks before an agent edits its own guardrails, workflows or `AGENTS.md`. Fails closed when unsure. Covered by tests in CI. | **Best effort** - a tripwire for mistakes |
| `AGENTS.md` | Conventions, workflow, when to stop and ask. | **Instructions only** |

### Known gaps

- **My own pull requests skip the approval rule**, because GitHub doesn't let me approve them. The required checks still apply.
- **The agent account's sign-in covers every repo it's added to.** Add it only to repos where agents work, with Write access, and give each new repo the same two rulesets.
- **The hook only sees shell commands** run through Claude Code's Bash and PowerShell tools in a repo that contains it. It's there to catch mistakes early; the account and rulesets are what actually stop them.

## What agents may and may not do

| Allowed | Not allowed |
| --- | --- |
| Create branches, commit and push feature branches | Push or commit to `main`; merge or approve pull requests |
| Open and update pull requests | Force-push, `git reset --hard`, `git clean -f`, or otherwise discard work |
| Run tests, linters and builds | Delete branches or rewrite history |
| Propose dependency updates | Create tags or releases |
| Read from the GitHub API | Write to the GitHub API, change repo settings, secrets or auth |
| Propose changes to their own guardrails, with my explicit OK | Change their guardrails, workflows or `AGENTS.md` without asking |
