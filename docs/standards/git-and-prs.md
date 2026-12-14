# Git & pull requests

## Branches

- `main` is protected: changes land only through a pull request with passing checks, squash-merged.
- Work happens on short-lived branches named `<type>/<short-description>`, e.g. `feat/add-search`, `fix/broken-link`.
- Branches are deleted automatically after merge.

## Commits

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<optional scope>): <description>
```

Allowed types: `feat`, `fix`, `docs`, `chore`, `ci`, `refactor`, `test`, `build`. The description starts with a
lowercase letter.

## Pull requests

- One logical change per pull request.
- The **title** is a Conventional Commit line - it becomes the commit on `main`. A required **PR title** check enforces it.
- The **description** follows the pull request template: What, Why, How tested, Decisions needing review, Out of scope.
- All required checks pass before merge.
- I review every pull request and I'm the only one who merges. Pull requests from AI agents (opened as `htflynn0-bot`) need my approval first; GitHub enforces this.

## Merging

- **Squash merge only.** Each pull request becomes one commit on `main`, titled with the PR title, with the PR
  description as its body. Merge commits and rebase merging are turned off.
- Commits on a branch can be as small and frequent as useful; only the PR title has to be polished.

## Never

- Force-push any branch. To update a branch, merge `main` into it.
- Rewrite history that has been pushed.
