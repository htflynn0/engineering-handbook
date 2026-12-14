# AGENTS.md

Rules for AI coding agents working in this repo and every other repo owned by
htflynn0. Agents work on GitHub as `htflynn0-bot` (Write access only). A human (htflynn0)
reviews and approves every change and is the only one who merges.

## Follow the handbook

The engineering handbook is the source of truth:
<https://htflynn0.github.io/engineering-handbook/> (source: `docs/` in this repo).

- Follow the [standards](docs/standards/index.md) for Python, Git & PRs, CI/CD, security, docs and testing.
- Follow the [AI-use policy](docs/principles/ai-use-policy.md).
- If a significant decision isn't covered, propose an ADR using the [template](docs/architecture/adr/template.md); don't decide silently.

## Git workflow

- **Never commit or push to `main`.** Create a branch named `<type>/<short-description>` (e.g. `feat/add-search`) before your first commit.
- **Every change goes through a pull request** that htflynn0 reviews and merges. Never merge or approve a pull request yourself, and never create tags or releases.
- **Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)**: `feat:`, `fix:`, `docs:`, `chore:`, `ci:`, `refactor:`, `test:`, `build:`.
- Keep pull requests small: one logical change, with a description of what, why and how it was tested.
- **Never** force-push (any branch), run `git reset --hard` or `git clean -f`, discard uncommitted work, delete branches, or rewrite history.
  To update a branch, merge `main` into it - don't rebase pushed commits.

### Guardrails

- Locally, a Claude Code hook (`.claude/hooks/`) blocks these commands on a best-effort basis. On GitHub, the `main` ruleset blocks any change that doesn't arrive through a pull request with passing checks.
- If a guardrail blocks you, **stop**: don't retry variants or look for a way round it. Tell htflynn0 the command and why you needed it.
- Don't edit `.claude/`, `.github/workflows/`, `AGENTS.md` or `CLAUDE.md` unless the task explicitly asks for it, and call those changes out at the top of the pull request.

## Before opening a pull request

Run the same checks as CI:

```bash
uv run --locked mkdocs build --strict
uv run --locked pytest
```

Markdown lint and link checks run in CI (`.github/workflows/ci.yml`).

## Security

- Never commit secrets, tokens or personal data. Never paste them into prompts.
- Pin GitHub Actions to full commit SHAs with the version in a comment.
- Read from the GitHub API freely; never write to it. Don't change repo settings, rulesets, secrets, auth or security features - ask htflynn0.
