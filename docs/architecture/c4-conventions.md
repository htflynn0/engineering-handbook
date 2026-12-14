# C4 conventions

Architecture diagrams follow the [C4 model](https://c4model.com/): four zoom levels, each answering a different
question.

| Level | Question it answers | Draw it when |
| --- | --- | --- |
| 1. System context | Who uses the system and what does it talk to? | Always |
| 2. Container | What are the deployable parts and how do they communicate? | There's more than one deployable unit |
| 3. Component | What's inside a container? | Only when it helps |
| 4. Code | How is a component implemented? | Rarely - let the code speak |

## Conventions

- Diagrams are text (Mermaid), stored in the repo's `docs/architecture/`, so they're reviewed in pull requests.
- Every diagram has a **title**, a one-line **scope** statement and a **key**.
- One level per diagram - don't mix people and systems with containers or code.
- People are rounded; the system in scope is a plain box; external systems are marked _(external)_.

## Example: system context (level 1)

**Title:** Engineering handbook - system context
**Scope:** the handbook as one system, the people who use it, and the external systems it relies on.

```mermaid
flowchart LR
    reader([Reader])
    author([Author - htflynn0])
    agent([AI agent - htflynn0-bot])
    handbook[Engineering handbook]
    github[GitHub<br/>repo, Actions, Pages<br/>_external_]

    reader -->|reads the site| handbook
    author -->|reviews, approves, merges| github
    agent -->|opens pull requests| github
    github -->|builds and publishes| handbook
```

**Key:** rounded = person · plain box = the system in scope · _external_ = outside my control · arrows = the main
interaction, in the direction it starts.

## Open questions

- Colour conventions, and whether to use Mermaid's dedicated C4 syntax once it's stable.
