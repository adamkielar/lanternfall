#!/bin/sh
# The gate: lint, format, type check and tests. Run it before every commit; CI runs the same command.
set -eu
cd "$(dirname "$0")/.."
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked ty check --error-on-warning
uv run --locked python -X utf8 -m unittest discover -s tests
