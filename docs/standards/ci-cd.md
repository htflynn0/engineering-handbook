# CI/CD

## Rules

- **CI runs on every pull request** and must pass before merge (enforced by the `main` ruleset).
- **Pin every action to a full commit SHA**, with the version in a comment: `uses: actions/checkout@<sha> # v7.0.1`.
- **Dependabot** keeps pinned actions up to date.
- **Least-privilege tokens:** set `permissions:` explicitly in every workflow; default to `contents: read`.
- **Deploy only from `main`**, after merge.

## Standard checks

_TODO: list the baseline checks every repo type runs (lint, test, build, …)._
