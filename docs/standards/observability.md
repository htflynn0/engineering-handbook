# Observability

> **Draft.** A placeholder so the gap is visible; it will be filled in with the first repo that runs as a service.
> See [Open questions](#open-questions).

## Rules

- Errors are never swallowed silently: handle them, or let them surface with enough context to act on.
- Logs never contain secrets or personal data ([Security](security.md)).

## Open questions

| Question | Candidates |
| --- | --- |
| Logging format | Structured (JSON) logs vs. plain text |
| Error reporting | What gets alerted on, and where |
| Metrics and tracing | Needed at all for small projects? |
