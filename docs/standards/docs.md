# Documentation

## Docs-as-code

Documentation lives in the repo, in Markdown, and changes through pull requests
like code. See [ADR-0001](../architecture/adr/0001-use-docs-as-code.md).

## Every repo has

- a `README.md`: what it is, how to run it locally, how it was built;
- an `AGENTS.md` for AI agents (and a `CLAUDE.md` that imports it);
- ADRs for significant decisions.

## Style

- Markdown is linted with markdownlint; links are checked in CI.
- _TODO: tone, headings, when to use diagrams._
