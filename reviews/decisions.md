# Review decisions

What the owner decided about each review finding. Reviewers read this before reviewing: a **declined** or
**dropped** finding is raised again only if something has changed since - and the reviewer says what.

Newest first. Add rows as decisions are made (see the `handbook-review` skill, step 7).

| Date | Finding | Decision | Reason or PR |
| --- | --- | --- | --- |
| 2026-12-14 | Add a link to Zensical (mkdocs-material's successor) in ADR-0001 | declined | ADRs are immutable after merge except for the status line. Record it in a new ADR when migrating. |
| 2026-12-14 | Deploy can run from any branch | dropped | The `github-pages` environment allows only `main`; a workflow `if:` guard was added too ([#6](https://github.com/htflynn0/engineering-handbook/pull/6)). |
| 2026-12-14 | Make the default workflow token read-only | dropped | Already read-only in repo settings. |
| 2026-12-14 | markdownlint should ignore `site/` and `.venv/` | dropped | Already ignored in `.markdownlint-cli2.yaml`. |
| 2026-12-14 | Pass a GitHub token to the link checker | dropped | `lychee-action` passes `github.token` by default. |
| 2026-12-14 | Group E: reader polish | accepted | [#7](https://github.com/htflynn0/engineering-handbook/pull/7) |
| 2026-12-14 | Group D: CI hardening | accepted | [#6](https://github.com/htflynn0/engineering-handbook/pull/6) |
| 2026-12-14 | Group C: process (squash merges, ADR process, awesome-nav, changelog) | accepted | [#5](https://github.com/htflynn0/engineering-handbook/pull/5) |
| 2026-12-14 | Group B: portable `AGENTS.md` | accepted | [#4](https://github.com/htflynn0/engineering-handbook/pull/4) |
| 2026-12-14 | Agent shares the owner's GitHub sign-in | accepted | Separate agent account ([#3](https://github.com/htflynn0/engineering-handbook/pull/3)) |
| 2026-12-14 | Group A: hook bypasses and overclaimed guardrails | accepted | [#2](https://github.com/htflynn0/engineering-handbook/pull/2) |
