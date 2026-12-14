# Documentation

## Docs-as-code

Documentation lives in the repo, in Markdown, and changes through pull requests
like code. See [ADR-0001](../architecture/adr/0001-use-docs-as-code.md).

## Every repo has

- a `README.md`: what it is, how to run it locally, how it was built;
- an `AGENTS.md` for AI agents (and a `CLAUDE.md` that imports it) - see [AGENTS.md in every repo](#agentsmd-in-every-repo);
- a pull request template (`.github/pull_request_template.md`) with the sections What, Why, How tested, Decisions needing review, Out of scope;
- ADRs for significant decisions.

## AGENTS.md in every repo

`AGENTS.md` has two parts:

1. **The shared core**, between `BEGIN SHARED CORE` and `END SHARED CORE` comments. It's maintained in
   [this handbook's `AGENTS.md`](https://github.com/htflynn0/engineering-handbook/blob/main/AGENTS.md) and copied
   unchanged into every repo. It links to the handbook by full URL so it works anywhere. Changes are made here first,
   through a pull request, and the version number in its heading goes up.
2. **A "This repo" section** with that repo's checks, commands and conventions. Only this part differs between repos.

A repo whose shared core is older than the handbook's should be updated in its next pull request.

## Style

- Markdown is linted with markdownlint; links are checked in CI.
- Underscores for emphasis (`_text_`), `-` for lists, a language on every code block.
- Plain, direct language; say what's true now, and mark what isn't decided yet as a draft with open questions.

## Open questions

- Heading and page-structure conventions beyond the linter.
- When a diagram is expected (see [C4 conventions](../architecture/c4-conventions.md)).
