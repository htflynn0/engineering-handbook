# Python

> **Draft.** The tooling base is decided; the rest will be settled while building the Python template repo.
> See [Open questions](#open-questions).

## Decided

- **Environment and dependencies:** [uv](https://docs.astral.sh/uv/) - `pyproject.toml` plus a committed `uv.lock`;
  CI runs with `--locked`, and the uv version is pinned with `required-version`.
- **Dependency updates:** Dependabot, weekly ([CI/CD](ci-cd.md)).

## Open questions

To be decided in the template-repo work:

| Question | Candidates |
| --- | --- |
| Supported Python version | Latest stable, or latest minus one |
| Formatting and linting | Ruff (format + lint) |
| Type checking | mypy, pyright |
| Project layout | `src/` layout; tests in `tests/` |
| Code style beyond the linter | Naming, docstrings, error handling |
