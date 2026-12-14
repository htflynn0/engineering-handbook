# ADR-0002: Use awesome-nav for the site navigation

- **Status:** Accepted
- **Date:** 2026-12-14
- **Deciders:** htflynn0

## Context

With MkDocs' built-in `nav`, every new ADR had to be added in three places: its own file, the ADR log and the `nav`
in `mkdocs.yml`. The multi-model review flagged this as bookkeeping that would drift as the log grows.

## Decision

Add the [awesome-nav](https://lukasgeiter.github.io/mkdocs-awesome-nav/) plugin (v3) and move the navigation from
`mkdocs.yml` to `docs/.nav.yml`. The "Decision records" section uses a glob, so every numbered ADR file appears in the
navigation automatically, in number order.

## Options considered

1. **awesome-nav plugin** - ADRs appear automatically; the rest of the navigation stays explicit. One more dependency. Chosen.
2. **Keep MkDocs' built-in `nav`** - no dependency, but three places to update per ADR. The strict build catches a missing entry, so the cost is effort rather than risk.
3. **Drop the ADR log table** - one fewer place, but loses the at-a-glance status and date of every decision.

## Consequences

- A new ADR needs two steps: the file and a row in the [log](index.md).
- Other new pages still need an entry in `docs/.nav.yml`; the strict build fails if one is missing.
- `nav:` in `mkdocs.yml` is ignored by awesome-nav v3, so it has been removed to avoid confusion.
- Another dependency to keep updated, and one more piece to check if we migrate from Material for MkDocs (see [ADR-0001](0001-use-docs-as-code.md)).
