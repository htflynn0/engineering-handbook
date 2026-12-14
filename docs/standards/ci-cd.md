# CI/CD

## Rules

- **CI runs on every pull request** and must pass before merge (enforced by the `main` ruleset).
- **Pin every action to a full commit SHA**, with the version in a comment: `uses: actions/checkout@<sha> # v7.0.1`.
- **Pin the tools too:** the uv version (`required-version` in `pyproject.toml`) and every Python tool through `uv.lock`.
- **Dependabot** updates both, weekly, with a 3-day cooldown so brand-new releases settle first.
- **Least-privilege tokens:** set `permissions:` explicitly in every workflow; default to `contents: read`, and comment every write permission with why it's needed.
- **Every job has a `timeout-minutes`.**
- **Audit the workflows themselves** with [zizmor](https://docs.zizmor.sh/) on every pull request.
- **Deploy only from `main`**, after merge - guarded in the workflow and by the deployment environment.
- **Don't let the outside world block a merge:** pull request checks only depend on the repo itself. Checks of
  external things (such as links to other sites) run on a schedule and open an issue instead.

## Standard checks

Every repo runs these on each pull request; the template repo provides them.

| Check | What it does |
| --- | --- |
| PR title | The title is a Conventional Commit (it becomes the squash commit on `main`). |
| Markdown lint | markdownlint-cli2 on all Markdown. |
| Link check | Internal links and links to the repo's own files, offline. |
| Workflow audit | zizmor on `.github/workflows`. |
| Tests / build | Whatever the repo needs, e.g. `mkdocs build --strict` or `pytest`. |

Run them all locally with one command before opening a pull request (here: `scripts/check.sh`).
