# C4 conventions

Architecture diagrams follow the [C4 model](https://c4model.com/): four zoom
levels, each answering a different question.

| Level | Question it answers | Draw it when |
| --- | --- | --- |
| 1. System context | Who uses the system and what does it talk to? | Always |
| 2. Container | What are the deployable parts and how do they communicate? | Always |
| 3. Component | What's inside a container? | Only when it helps |
| 4. Code | How is a component implemented? | Rarely - let the code speak |

## Conventions

- Diagrams are text (Mermaid), stored next to the docs they explain, so they're reviewed in pull requests.
- Every diagram has a title, a key and a one-line scope statement.
- _TODO: colours, naming, how to show external systems._

## Example

```mermaid
flowchart LR
    reader([Reader]) -->|reads| site[Handbook site<br/>GitHub Pages]
    author([Author]) -->|pull request| repo[engineering-handbook repo]
    repo -->|GitHub Actions build| site
```
