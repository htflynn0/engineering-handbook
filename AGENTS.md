# AGENTS.md

Rules for AI coding agents working in this repo and every other repo owned by
htflynn0. A human (htflynn0) reviews and approves every change.

## Follow the handbook

The engineering handbook is the source of truth:
<https://htflynn0.github.io/engineering-handbook/> (source: `docs/` in this repo).

- Follow the [standards](docs/standards/index.md) for Python, Git & PRs, CI/CD, security, docs and testing.
- Follow the [AI-use policy](docs/principles/ai-use-policy.md).
- If a significant decision isn't covered, propose an ADR using the [template](docs/architecture/adr/template.md); don't decide silently.

## Git workflow

- **Never push to `main`.** Work on a branch named `<type>/<short-description>` (e.g. `feat/add-search`).
- **Every change goes through a pull request** that htflynn0 approves. Never merge a pull request yourself.
- **Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)**: `feat:`, `fix:`, `docs:`, `chore:`, `ci:`, `refactor:`, `test:`, `build:`.
- Keep pull requests small: one logical change, with a description of what, why and how it was tested.
- **Never** force-push, run `git reset --hard` or `git clean -f`, delete branches, or rewrite published history.
  These are blocked by `.claude/settings.json` and by the `main` branch ruleset; don't try to work around them - ask instead.

## Before opening a pull request

Run the same checks as CI:

```bash
uv run mkdocs build --strict
```

Markdown lint and link checks run in CI (`.github/workflows/ci.yml`).

## Security

- Never commit secrets, tokens or personal data. Never paste them into prompts.
- Pin GitHub Actions to full commit SHAs with the version in a comment.
- Don't change repo settings, rulesets, secrets or security features - ask htflynn0.
