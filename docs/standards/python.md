# Python

The toolchain and conventions for every Python repo. The
[python-project-template](https://github.com/htflynn0/python-project-template) repo sets them up - start new repos from
it ([new-repo playbook](../playbooks/new-repo.md)). The reasoning is in
[ADR-0003](../architecture/adr/0003-python-toolchain.md).

## Tooling

| Concern | Tool | Rule |
| --- | --- | --- |
| Environment and dependencies | [uv](https://docs.astral.sh/uv/) | `pyproject.toml` plus a committed `uv.lock`; CI runs with `--locked`; the uv version is pinned with `required-version`. |
| Formatting | [Ruff](https://docs.astral.sh/ruff/) formatter | Ruff's defaults (Black-compatible, 88 characters). CI fails on unformatted code. |
| Linting | Ruff linter | The [rule set below](#lint-rules). |
| Type checking | [mypy](https://mypy.readthedocs.io/) | `strict = true`. CI fails on any error. |
| Tests | [pytest](https://docs.pytest.org/) | See [Testing](testing.md). |
| Dependency updates | Dependabot | Weekly, with a 3-day cooldown ([CI/CD](ci-cd.md)). |

Every tool is a dev dependency pinned through `uv.lock`, so local runs and CI use the same versions.

## Supported Python versions

**Latest stable minus one.** Today that means `requires-python = ">=3.14"`, with CI testing 3.14 and 3.15.

- When a new Python release comes out (each October), raise the minimum by one version in the template and add the
  new release to CI.
- Repos follow when Dependabot or the next change gives a reason to; nothing forces an immediate bump.

## Project layout

```text
src/<package>/        # the code, importable only once installed
    __init__.py
    py.typed          # tells type checkers the package ships types
tests/
    conftest.py       # shared fixtures
    data/             # test data files
pyproject.toml
uv.lock
```

The `src/` layout means tests run against the installed package, not whatever happens to be in the working directory.

## Lint rules

Ruff's defaults plus these rule groups, chosen so each one can be explained:

| Code | Group | Catches |
| --- | --- | --- |
| `E`, `W`, `F` | pycodestyle, Pyflakes | Style errors, unused names, undefined names. |
| `I` | isort | Unsorted imports. |
| `B` | flake8-bugbear | Likely bugs, such as mutable default arguments. |
| `UP` | pyupgrade | Syntax older than the supported Python versions need. |
| `N` | pep8-naming | Names that break PEP 8. |
| `D` | pydocstyle (Google convention) | Missing or malformed docstrings. |
| `SIM` | flake8-simplify | Code that has a simpler equivalent. |
| `S` | flake8-bandit | Security problems, such as `subprocess` with `shell=True`. |

Tests are exempt from `D` (docstrings) and `S101` (pytest relies on `assert`). Don't use `select = ["ALL"]`: new Ruff
releases would add rules that suddenly fail CI.
To silence a rule on one line, use `# noqa: <code>` with a reason in the same comment.

## Code style beyond the linter

- **Docstrings:** every public module, class and function has one, in Google style. Private helpers only need one when
  the name doesn't say enough.
- **Naming:** PEP 8, enforced by Ruff.
- **Type hints:** on every function signature (mypy strict requires them). Avoid `Any`; if it's unavoidable, say why
  in a comment.
- **Errors:** raise specific exceptions (built-in or a small hierarchy of the package's own), never bare `Exception`.
  Never use a bare `except:` or silently swallow an exception: catch only what you can handle, and re-raise with
  `raise ... from err` to keep the cause.
