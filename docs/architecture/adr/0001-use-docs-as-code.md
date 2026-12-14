# ADR-0001: Use docs-as-code (MkDocs Material) for the handbook

- **Status:** Accepted
- **Date:** 2026-12-14
- **Deciders:** htflynn0

## Context

I need a handbook of principles, standards and playbooks that applies to all my
repos. It must be versioned, reviewable, easy for both humans and AI agents to
read, and publicly viewable as part of my portfolio - at no cost.

## Decision

Write the handbook as Markdown in a Git repository, build it with
[MkDocs](https://www.mkdocs.org/) and the
[Material theme](https://squidfunk.github.io/mkdocs-material/), and publish it to
GitHub Pages using GitHub Actions. Every change goes through a pull request that
runs markdown lint, a link check and `mkdocs build --strict`.

## Options considered

1. **MkDocs Material on GitHub Pages** - plain Markdown, Python tooling, good search and navigation, free hosting. Chosen.
2. **GitHub wiki** - no pull-request review, no CI, weak structure.
3. **Notion / Confluence** - not version-controlled with the code, not reviewable via pull requests, less useful to AI agents.
4. **Docusaurus** - capable, but brings a Node/React toolchain I don't otherwise need.

## Consequences

- Docs change through the same review and CI process as code.
- AI agents can read the standards directly from the repo.
- The site depends on Python tooling, managed with uv and a lockfile.
- Broken links or nav entries fail the build, so the site can't silently rot.
- Material for MkDocs reaches end of life on 2027-05-05 (critical fixes until then). Its successor,
  Zensical, reads the same `mkdocs.yml`; evaluating a migration is a future ADR.
