# Testing

## Rules

- Tests run in CI on every pull request, as a required check.
- A bug fix comes with a test that would have caught it.
- Security controls are tested against bypass attempts, not just the happy path - see the
  [guardrail tests](https://github.com/htflynn0/engineering-handbook/blob/main/tests/test_git_guard.py) for an example.

## Tooling

- **Runner:** [pytest](https://docs.pytest.org/), a dev dependency pinned through `uv.lock`. Run it with
  `uv run --locked pytest`.
- **Coverage:** [pytest-cov](https://pytest-cov.readthedocs.io/) measures line and branch coverage on every run and
  prints the uncovered lines. There is **no minimum percentage**: a number invites tests written to hit it. Instead the
  reviewer checks that the change's behaviour is tested, using the report to spot gaps.

## Unit and integration tests

- **Unit tests** are the default. They don't touch the network, and they touch the disk only through pytest's
  `tmp_path` fixture. They must be fast enough to run before every push.
- **Integration tests** are anything else: real network calls, external services, or files outside `tmp_path`.
  Mark them `@pytest.mark.integration`. They are skipped by default and run with `pytest -m integration`.
- A pull request check never depends on an external site ([CI/CD](ci-cd.md)), so integration tests that need the
  network run on a schedule, not on pull requests.

## Test data and fixtures

- Tests live in `tests/`, in files named `test_<module>.py`, mirroring the package's modules.
- Fixtures shared by several test files go in `tests/conftest.py`; fixtures used by one file stay in that file.
- Test data files go in `tests/data/`, named for what they contain, such as `invalid-config.toml`. Never use real
  personal data or secrets in test data.
