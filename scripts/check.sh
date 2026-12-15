#!/usr/bin/env bash
# Run the same checks as CI (.github/workflows/ci.yml) before opening a pull request.
# Usage: scripts/check.sh   (from anywhere in the repo)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

step() { printf '\n== %s ==\n' "$1"; }

step "Build (strict)"
NO_MKDOCS_2_WARNING=1 uv run --locked mkdocs build --strict

step "Lint and types (ruff, mypy - the hook and its tests)"
uv run --locked ruff format --check
uv run --locked ruff check
uv run --locked mypy

step "Guardrail tests"
uv run --locked pytest

step "Workflow audit (zizmor)"
uv run --locked zizmor --offline --persona auditor .github/workflows

step "Markdown lint (markdownlint-cli2, same version as CI)"
uvx --from nodejs-wheel npx --yes markdownlint-cli2@0.24.2 "**/*.md"

step "Link check (lychee, offline - same as CI)"
if command -v lychee >/dev/null 2>&1; then
  lychee --offline --no-progress \
    --exclude '^https://htflynn0.github.io/engineering-handbook' \
    --exclude '^https://github.com/htflynn0/engineering-handbook/actions/' \
    --remap "^https://github.com/htflynn0/engineering-handbook/(blob|tree)/main/ file://$PWD/" \
    './*.md' './docs/**/*.md' './reviews/*.md'
else
  echo "SKIPPED: lychee isn't installed. Install it from https://github.com/lycheeverse/lychee/releases"
  echo "         (CI runs this check anyway; the PR title check also runs only in CI.)"
fi

printf '\nAll local checks passed.\n'
