# Security

## Baseline for every repo

- Secret scanning and push protection on.
- Dependabot alerts and security updates on; reviewed promptly - see [Handle a vulnerability alert](../playbooks/vulnerability-alert.md).
- Actions and tools pinned, workflows audited with zizmor (see [CI/CD](ci-cd.md)).
- Repo settings: Actions must be pinned to full-length commit SHAs; the default workflow token is read-only.
- No secrets in code, config or logs. _TODO: where secrets do live._

## Dependencies

_TODO: criteria for adding a dependency._

## Reporting

Every public repo has a `SECURITY.md` that asks for reports through GitHub's private vulnerability reporting
(which must be turned on in the repo's security settings), not public issues.
