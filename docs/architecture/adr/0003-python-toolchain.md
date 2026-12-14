# ADR-0003: Use Ruff, mypy strict and pytest on latest-minus-one Python

- **Status:** Accepted
- **Date:** 2026-12-14
- **Deciders:** htflynn0

## Context

The [Python](../../standards/python.md) and [Testing](../../standards/testing.md) standards left the toolchain open
until the first Python template repo was built. Every future Python repo will start from that template, so these
choices are copied everywhere and are expensive to change later. uv was already decided.

## Decision

- **Python versions:** support the latest stable release and the one before it (today 3.14 and 3.15;
  `requires-python = ">=3.14"`). Raise the minimum each October when a new release comes out.
- **Formatting and linting:** Ruff, with its default formatter and a curated set of lint rules (`E`, `W`, `F`, `I`,
  `B`, `UP`, `N`, `D`, `SIM`, `S`).
- **Type checking:** mypy with `strict = true`.
- **Tests:** pytest, with pytest-cov reporting coverage but no minimum percentage.
- **Layout:** `src/` layout, tests in `tests/`.

## Options considered

1. **Python version** - _latest minus one_ (chosen): new syntax is available, and libraries have caught up with the
   older of the two versions. _Latest only_ is simpler, but dependencies often lag a new release by months. _Latest
   minus two_ widens support at the cost of a bigger CI matrix, which a portfolio doesn't need.
2. **Type checker** - _mypy strict_ (chosen): pure Python, so `uv.lock` pins it like every other tool, and it's the
   most widely known. _pyright_ is faster and powers VS Code's Pylance, but its PyPI package downloads Node at run
   time, outside the lock file. _ty_ (Astral) fits with uv and Ruff, but is newer; worth revisiting once it's mature.
3. **Lint rules** - _curated set_ (chosen): strict, and every rule group can be explained. _`ALL`_ is stricter, but
   each Ruff release adds rules that can fail CI without any code change. _Defaults only_ misses common bugs.
4. **Coverage** - _report, no minimum_ (chosen): coverage stays visible, and review judges whether the behaviour is
   tested. _An 80% minimum_ is a clear bar, but encourages tests that exist to hit the number. _No coverage tool_
   hides untested code.

## Consequences

- One toolchain from one vendor family (Astral's uv and Ruff), plus mypy and pytest. All of them run from `uv.lock`, so
  local runs and CI match, and Dependabot keeps them current.
- mypy strict means every function needs type hints, which slows down quick prototypes. That cost is accepted.
- The yearly Python bump is a recurring task in the template and in active repos.
- Next: build `python-project-template` with this toolchain, then change the
  [new-repo playbook](../../playbooks/new-repo.md) to start from it.
