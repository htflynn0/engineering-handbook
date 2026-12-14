# Security

> **Draft.** The baseline is in place; two questions are still open. See [Open questions](#open-questions).

## Baseline for every repo

- Secret scanning and push protection on.
- Dependabot alerts, malware alerts and security updates on; reviewed promptly - see [Handle a vulnerability alert](../playbooks/vulnerability-alert.md).
- Actions and tools pinned, workflows audited with zizmor (see [CI/CD](ci-cd.md)).
- Repo settings: Actions must be pinned to full-length commit SHAs; the default workflow token is read-only.
- No secrets in code, config or logs.
- AI agents use their own account with Write access only; admin credentials never live where agents run
  ([AI-use policy](../principles/ai-use-policy.md)).

## Dependencies

Adding a dependency is a significant decision: say why in the pull request, and write an ADR if it's more than a
small, well-maintained library.

## Reporting

Every public repo has a `SECURITY.md` that asks for reports through GitHub's private vulnerability reporting
(which must be turned on in the repo's security settings), not public issues.

## Open questions

| Question | Candidates |
| --- | --- |
| Where secrets live | GitHub Actions secrets and environments; a password manager for local use |
| Criteria for a new dependency | Maintenance activity, licence, transitive size, security history |
