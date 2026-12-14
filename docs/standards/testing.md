# Testing

> **Draft.** The rules are decided; tooling and scope will be settled in the template-repo work.
> See [Open questions](#open-questions).

## Rules

- Tests run in CI on every pull request, as a required check.
- A bug fix comes with a test that would have caught it.
- Security controls are tested against bypass attempts, not just the happy path - see the
  [guardrail tests](https://github.com/htflynn0/engineering-handbook/blob/main/tests/test_git_guard.py) for an example.

## Open questions

| Question | Candidates |
| --- | --- |
| Test runner | pytest |
| Coverage expectations | A minimum percentage, or none - review what's tested instead |
| Unit vs. integration | Where the line is, and what may touch the network or disk |
| Test data and fixtures | Where they live, how they're named |
