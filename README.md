# Engineering Handbook

[![CI](https://github.com/htflynn0/engineering-handbook/actions/workflows/ci.yml/badge.svg)](https://github.com/htflynn0/engineering-handbook/actions/workflows/ci.yml)
[![Deploy](https://github.com/htflynn0/engineering-handbook/actions/workflows/deploy.yml/badge.svg)](https://github.com/htflynn0/engineering-handbook/actions/workflows/deploy.yml)

How I build software: principles, standards, decision records and playbooks for my repos - and the rules AI agents
follow when they work in them. Read it at **<https://htflynn0.github.io/engineering-handbook/>**.

**Status: early and growing.** The working rules are in place and enforced; pages marked Draft list their open
questions. Start with the [AI-use policy](docs/principles/ai-use-policy.md) and the
[Learning log](docs/learning-log/index.md).

## What's inside

| Section | Contents |
| --- | --- |
| Principles | Core values and my AI-use policy |
| Standards | Python, Git & PRs, CI/CD, security, documentation, testing, observability |
| Architecture | C4 diagram conventions and decision records (ADRs) |
| Playbooks | Start a new repo, cut a release, handle a vulnerability alert, recover from a bad change |
| Learning log | Dated notes on what went wrong and what I changed |

## Run it locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/htflynn0/engineering-handbook.git
cd engineering-handbook
uv run mkdocs serve          # live preview at http://127.0.0.1:8000
scripts/check.sh             # every CI check, locally
```

`uv run` creates the virtual environment from `uv.lock` on first use.

## How it's checked and published

- **Every pull request** runs markdown lint, an internal link check, `mkdocs build --strict`, Ruff and mypy on the
  guardrail hook, the guardrail tests and a [zizmor](https://docs.zizmor.sh/) audit of the workflows
  ([`ci.yml`](.github/workflows/ci.yml)), and checks its title is a Conventional Commit ([`pr-title.yml`](.github/workflows/pr-title.yml)). Pull requests are squash-merged.
- **Every week** all external links are checked; breakage opens an issue rather than blocking merges ([`links-weekly.yml`](.github/workflows/links-weekly.yml)).
- **Every merge to `main`** builds the site and deploys it to GitHub Pages ([`deploy.yml`](.github/workflows/deploy.yml)).
- **Pinned and patched:** actions are pinned to commit SHAs, Python tools are locked in `uv.lock`, uv itself is pinned,
  and [Dependabot](.github/dependabot.yml) updates all of them weekly.
- **Protected:** rulesets on `main` require a pull request and passing checks. Secret scanning and push protection are
  on; see [SECURITY.md](SECURITY.md) to report a vulnerability.
- **Rule changes** are listed in the [changelog](CHANGELOG.md).

## How this was built

This repo is built with [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview), an AI coding agent,
under guardrails I set. The agent writes the changes and explains them; I review every one, and I'm the only one who merges.

- **Rules for agents:** [`AGENTS.md`](AGENTS.md) - follow the handbook standards, use Conventional Commits,
  never commit or push to `main`, and land every change through a pull request. [`CLAUDE.md`](CLAUDE.md) imports it.
- **Enforced by GitHub (hard limit):** agents work as a separate machine account, `htflynn0-bot`, with Write access
  only - they can push branches and open pull requests, but can't approve, merge or change settings. Rulesets on `main`
  require a pull request, all checks passing and my approval; my admin credentials never live where agents run.
- **Caught locally (best effort):** a [Claude Code hook](.claude/hooks/git_guard.py) checks every shell command an agent
  runs and blocks force-pushes, pushes to `main`, discarding work, branch deletion, history rewrites, and merging or
  writing to GitHub through `gh`. It fails closed when unsure, and [138 tests](tests/test_git_guard.py) run in CI.
  It's a tripwire for mistakes, not a security boundary.
- **Reviewed by other models:** the handbook was reviewed by a panel of AI agents on different models (security,
  standards, AI-agent usability and first-time-reader views). That review found the first version of the hook could be
  bypassed and that these docs overstated it; this section is the corrected version. The review is now repeatable:
  four reviewer agents ([`.claude/agents/`](.claude/agents/)) run by a Claude Code skill (`/handbook-review`), with
  dated reports and a log of what I accepted or declined in [`reviews/`](reviews/) - later reviews read that log,
  so declined findings don't come back.

See the [AI-use policy](docs/principles/ai-use-policy.md) for what each layer covers and the known gaps.

## Licence

[MIT](LICENSE)
