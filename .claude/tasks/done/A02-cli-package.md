# Task A02 — Split `cli.py` into a package

**Status: DONE inside Task A08, 2026-08-26.** Absorbed by decision 94, executed
as Task A08's first phase. What changed is that it stopped needing
its own spawn.

Task A08 was already blocked on this one and already owns 'everything not owned
by another task'. Two spawns over the same codebase, the second waiting on the
first, is the split decision 94 exists to prevent. Task A08 does the cli split
first, then sweeps.

The rest of this brief is the specification, and Task A08 executes it verbatim.


## Problem

`cli.py` is 538 lines. `build_parser` alone is 226 of them: ten commands' worth of
`add_argument` calls in one flat function, with the handlers scattered above it.
Adding a command means editing three distant places in one file, and Task A01 adds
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
  archive.py         `update`, `archive`, `changelog`   (from Task A01)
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
  `cli/__init__.py` and gains the Task A01 commands.

## Acceptance

- Every existing command runs with identical output.
- `python -m idleonwikibot --help` lists the same commands in the same order.
- No module in `cli/` exceeds 120 lines.
- Tests, ruff, mypy clean.


## What it came out as, 2026-08-26

Twelve modules, not the brief's nine, because Tasks A01, A07 and A16 added six more
commands after this was written: `cli/` now holds `common.py` and one module each
for `extract`, `export` (+`validate`), `logic`, `sections`, `diff` (all four),
`game`, `app`, `update`, `archive` (all four subcommands), `changelog`, `images`
and `release`.

**The two-function contract became one.** Five modules carry more than one
command, so a single `run` could never have been their entry point; every parser
already declares its own handler through `set_defaults`, so `add_parser` is all
`cli/__init__.py` ever calls. Decision 104.

**Two modules exceed the 120-line cap**: `cli/archive.py` at 191 and `cli/diff.py`
at 155. Each holds one argparse subcommand group, and splitting one across two
modules would mean two files cooperating to build a single `add_subparsers`.
Decision 105. Every other module is under 120.

**`--exported-root` is the only visible change**, which is what this brief asked
for: it carried one wording on `export` and was missing entirely from `validate`,
`update`, `archive capture` and `images`, all of which read the directory. Every
other command's `--help` is byte-identical to the old file's, argument order
included, and ten real invocations across five commands and two error paths --
845 lines of output -- compare identical.

**One bug fixed.** `logic --markdown` was detected by looking for the string in
`sys.argv`, because a bare flag and an absent one both leave the value `None`.
That argv belongs to the process, so `main(["logic", ..., "--markdown"])` wrote
nothing and returned success. `argparse.SUPPRESS` carries the distinction
instead. Command-line behaviour is unchanged, and `tests/test_cli.py` pins it.
