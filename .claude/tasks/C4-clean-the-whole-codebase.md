# Task C4: the whole codebase readable and maintainable by a person

**Run by the master**, with agents in their own worktrees. Starts once T6 is merged: each piece is proven by comparing the whole output, which is only affordable once a full export takes minutes.

GOAL (the maintainer, 2026-12-22): the code's bad practices, loose typing and repeated code are gone, and everything can be read and maintained by a person.

## Where it stands (main, 2026-12-22)

270,000 lines in about 3,300 files, and 77,000 lines of tests in 530. The checks already hold each bad practice in a list that may only shrink, so the work is to empty the lists.

| Held | Count | Mostly in |
| --- | --- | --- |
| Hand code, casts, string rows, regexes in subjects | 4,392 in 86 files | subjects |
| Shortcuts round the declared machinery | 3,176 in 265 files | subjects (2,815), repositories |
| Banned patterns (`Any`, game code in a string, hand rounding, untyped reads) | 2,938 in 576 files | core, subjects, repositories |
| Strict Pylance errors | 4,035 in 674 files | tests, core/wiki, core/tools, core/extract |
| `Any` seen by mypy | 27,876 in 1,535 files | tests (10,000), core/wiki, core/tools, core/extract |
| Private names used across modules | 203 | core |
| Folders holding one module | 144 | repositories, facts |
| Functions over 60 lines | 75 | core |
| Files over 400 lines | 68 | core (45), tests |
| Formulas written by hand / hand-written fact readers | 28 / 21 | repositories, facts |
| Known failures | 81 | |

`Any` counts overlap between the lists, and one untyped source makes many errors downstream, so the counts fall in steps, not one by one.

## Order

**0. Clear the way.** T6 and C1 merged; the C1 and W115b leftovers settled; W26 merged or paused. The old branches (W121, W121-scope, W137, W94, W115) are each decided: carried over or closed. After this nobody else writes code until wave 2 is merged, because files move.

**1. Remove and move (one agent at a time).** Nothing is typed or tidied that is about to be deleted.
- Dead and finished code goes: modules nothing imports, the old article writer, finished one-off commands (C2's lists, measured again first).
- `core/wiki`, `core/tools` and `core/cli` are split by job, the layers inside `core` point one way, and one-module folders are flattened (C2, `move-places`). The commands' new surface is shown to the maintainer before it changes.

**2. Clean by area (up to six agents at once, no shared files).** Untyped sources first (`core/extract`, `repos/_core`), because typing them clears errors everywhere above.

| Agent | Area |
| --- | --- |
| A | `core/extract`, `core/logic`, `core/naming`, `core/save`, `facts/` |
| B | `core/store`, `core/export`, `core/server`, `core/coverage`, `core/bonuses` |
| C | `core/diff`, `core/app`, `core/cli` |
| D | `core/wiki` (as split) |
| E | `core/tools` (as split) |
| F | `repos/`, `models/`, `overrides/`, `views/` |
| G, H, I | `subjects/` by world, on W115's rules, with the repositories only they read |
| J, K | `tests/`: typed, long files split, copies merged, known failures fixed |

**3. Read it as a person.** An agent that wrote none of it reads each area against the test "could someone new change this?": names, docstrings, needless layers, code that passes every check and is still hard to follow. Its findings are fixed, then the emptied lists are deleted and their rules become plain bans.

## Rules for every agent

- Output is identical: `output-compare` for the area, byte for byte, before READY. A real bug found is reported, not fixed inside a cleanup.
- No list grows, nothing moves from one file to another to lower a count, no check is weakened, no `--no-verify`.
- A type is given at the source. A `cast`, an ignore or an `isinstance` ladder that only silences the checker is not a fix.
- Fewer lines is the usual result. A new abstraction must remove more than it adds.
- One area is one branch, in commits a person can read; the master reviews the diff, not the report.
- No wiki writes, no captures.

## Done when

Every row of the table is zero, or the maintainer has accepted the exception by name; the full test suite passes; the exported data for the newest build is identical to before; `docs/` describes the code as it is.
