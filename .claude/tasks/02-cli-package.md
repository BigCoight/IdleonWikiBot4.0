# Task 02 — Split `cli.py` into a package

**Status: ABSORBED INTO TASK 08, 2026-08-26 (decision 94).** Not cancelled --
the work is real and still has to happen. What changed is that it stopped needing
its own spawn.

Task 08 was already blocked on this one and already owns 'everything not owned
by another task'. Two spawns over the same codebase, the second waiting on the
first, is the split decision 94 exists to prevent. Task 08 does the cli split
first, then sweeps.

The rest of this brief is the specification, and Task 08 executes it verbatim.


## Problem

`cli.py` is 538 lines. `build_parser` alone is 226 of them: ten commands' worth of
`add_argument` calls in one flat function, with the handlers scattered above it.
Adding a command means editing three distant places in one file, and Task 01 adds
three more commands.

Measured: `build_parser` has 0 branch nodes. It is not complex, it is *long* — the
fix is location, not logic.

## Design

```
cli/
  __init__.py        main(), build_parser(), the shared roots
  common.py          _add_common, shared arguments, error printing
  extract.py         command + parser for `extract`
  export.py          `export`, `validate`
  logic.py           `logic`
  sections.py        `sections`
  diff.py            `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`
  archive.py         `update`, `archive`, `changelog`   (from Task 01)
  game.py            `game`
```

Each command module exports two things and nothing else:

```python
def add_parser(subcommands: argparse._SubParsersAction) -> None: ...
def run(args: argparse.Namespace) -> int: ...
```

`cli/__init__.py` imports the modules and calls each `add_parser`. Registration
stays explicit — a list of imports — rather than another auto-discovery walk. The
repositories are discovered because there are 61 of them and they are data; there
are ten commands and they are code.

## Constraints

- `python -m idleonwikibot <command>` must keep working exactly as now. The entry point moves
  from `cli.py` to `cli/__init__.py`; check `python -m idleonwikibot` still resolves and that
  `cli.py` is deleted rather than left shadowing the package.
- `--exported-root` is currently declared on some parsers and not others; three
  diff commands needed it added by hand. Put it in `common.py` and apply it
  uniformly.
- Update `pyproject.toml`'s mypy `files` list: `cli.py` becomes `cli`.
- The module docstring at the top of `cli.py` holds the usage examples. It moves to
  `cli/__init__.py` and gains the Task 01 commands.

## Acceptance

- Every existing command runs with identical output.
- `python -m idleonwikibot --help` lists the same commands in the same order.
- No module in `cli/` exceeds 120 lines.
- Tests, ruff, mypy clean.
