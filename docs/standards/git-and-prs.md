# Git & pull requests

## Branches

- `main` is protected: changes land only through a pull request with passing checks.
- Work happens on short-lived branches named `<type>/<short-description>`, e.g. `feat/add-search`, `fix/broken-link`.
- Branches are deleted automatically after merge.

## Commits

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<optional scope>): <description>
```

Common types: `feat`, `fix`, `docs`, `chore`, `ci`, `refactor`, `test`, `build`.

## Pull requests

- One logical change per pull request.
- The description says **what** changed and **why**, and how it was tested.
- All required checks pass before merge.
- I review every pull request and I'm the only one who merges. Pull requests from AI agents (opened as `htflynn0-bot`) need my approval first; GitHub enforces this.
- _TODO: merge strategy (squash vs. merge commit)._

## Never

- Force-push any branch. To update a branch, merge `main` into it.
- Rewrite history that has been pushed.
