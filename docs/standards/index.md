# Standards

Concrete rules every repo follows. Where a rule can be checked automatically, CI checks it.

| Standard | Status |
| --- | --- |
| [Git & pull requests](git-and-prs.md) | In force |
| [CI/CD](ci-cd.md) | In force |
| [Security](security.md) | In force, with open questions |
| [Documentation](docs.md) | In force, with open questions |
| [Python](python.md) | In force |
| [Testing](testing.md) | In force |
| [Observability](observability.md) | Draft |

A standard changes through a pull request to this handbook. If the change is a
significant decision, record it as an [ADR](../architecture/adr/index.md) too. Changes are listed in the
[changelog](https://github.com/htflynn0/engineering-handbook/blob/main/CHANGELOG.md).

## Exceptions

Sometimes a standard doesn't fit a repo. Don't break it silently - record the exception:

1. Agree it in the pull request that needs it.
2. Add it under **Exceptions** in that repo's `AGENTS.md` ("This repo" section): which rule, why, and a review date.
3. If the exception is a significant decision, write an ADR in that repo instead, and link to it.

If the same exception keeps appearing in several repos, the standard is probably wrong - change it here.
