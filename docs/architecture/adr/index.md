# Decision records (ADRs)

An ADR records one significant decision: the context, what was decided and the consequences.

**Significant** means: adding a dependency, service or tool; changing a data model or public interface; or anything
hard to reverse. Decisions that affect several repos go here; decisions about one repo go in that repo's
`docs/adr/`, using the same template and process.

## How to add one

1. Copy the [template](template.md) to `NNNN-short-title.md`, using the next number.
2. Write it with status **Accepted** and today's date, and add a row to the log below.
3. Open a pull request. **Merging it is the acceptance**; reviewing the pull request is the review of the decision.

The navigation picks up numbered ADR files automatically ([ADR-0002](0002-use-awesome-nav-for-navigation.md)).

## Statuses

| Status | Meaning |
| --- | --- |
| Accepted | In force. |
| Rejected | Considered and turned down. Merge it anyway when the reasoning is worth keeping, so it isn't re-proposed. |
| Deprecated | No longer applies, and nothing replaces it. |
| Superseded by ADR-NNNN | Replaced by a later decision. |

## Changing an ADR

ADRs are a record, so their content isn't rewritten after merge. The only later edit allowed is the **Status** line
(to Deprecated or Superseded), made in the same pull request as the change that causes it, with the log updated to match.
To change a decision, write a new ADR that supersedes the old one.

## Log

| ADR | Title | Status | Date |
| --- | --- | --- | --- |
| [0001](0001-use-docs-as-code.md) | Use docs-as-code (MkDocs Material) for the handbook | Accepted | 2026-12-14 |
| [0002](0002-use-awesome-nav-for-navigation.md) | Use awesome-nav for the site navigation | Accepted | 2026-12-14 |
| [0003](0003-python-toolchain.md) | Use Ruff, mypy strict and pytest on latest-minus-one Python | Accepted | 2026-12-14 |
