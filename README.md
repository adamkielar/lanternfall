# Lanternfall

A turn-based cave descent for the terminal: you go down by lantern light, one move at a time. It runs on
Python's standard library alone.

The game is built ticket by ticket by coding agents, as a demonstration of a small software factory:
each change starts as an issue, is written by an agent in its own worktree, must pass the gate, is read
by a second agent, and is merged by a person.

## Play

```sh
python3 -m lanternfall
```

Type one or more of `w` `a` `s` `d` and press Enter to move; `q` quits. Keys are read a line at a time, so
a whole session can be piped in and its output kept as evidence:

```sh
printf 'ddd\nss\nq\n' | python3 -m lanternfall
```

## The gate

```sh
uv sync --locked      # once, and after a change to the dev tools
sh scripts/check.sh   # ruff, format check, ty and the tests
```

It needs Python 3.11 or newer and [uv](https://docs.astral.sh/uv/). CI runs the same command on every
pull request.

## Tickets

Work is tracked in this repository's issues. Each carries one kind label (`kind:research`,
`kind:implementation`, `kind:spike` or `kind:decision`), and a `**Blocked by:**` line names the issues
that must close first. [AGENTS.md](AGENTS.md) has the rules a change must follow.
