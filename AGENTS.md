# Working in this repository

Rules for coding agents and people alike.

## The gate

Run `sh scripts/check.sh` before every commit; it must exit 0. It runs `ruff check`,
`ruff format --check`, `ty check` and the tests (`unittest`). When a check fails, fix the code, not the
check: do not silence a lint rule, skip a test or loosen an assertion to get past it.

## Shape of a change

- One issue per change, small enough to read in a few minutes.
- Put the tests in their own commit, before the change they cover. A bug fix starts with a test that
  reproduces the bug.
- Functions stay under ruff's complexity limit of 10; split a function rather than silence the rule.
- Do only what the issue asks. Write anything else you notice in your report, not in the code.

## The game

- Standard library only: no dependency is added without an issue that says so.
- The game reads keys a line at a time and prints the whole screen after each line, so every feature can be
  shown by piping keys in. A change the player can see comes with such a session in its report: the
  command and what it printed.
- Anything random takes a seed, so a session and a test give the same result each time.
- Pass `encoding=` to every `open()`, `read_text()` and `write_text()` of text.

## Not without a person

Changes to `.github/`, `pyproject.toml`'s dependencies, `uv.lock` and `scripts/check.sh` are made only
by an issue labelled `guarded`.

## Comments

Comments say why the code is the way it is, in plain words. They do not tell the history of a change.
