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

## What each layer looks like when it is done (the maintainer, 2026-12-26)

**Go given 2026-12-26: starts when W30 is merged, with as many agents as the areas allow.**

| Layer | Done when |
| --- | --- |
| A model | Fields, their types and a line on each that needs one. No reading, joining or wiki words; a property only for what follows from the row's own fields. |
| A repository | Declared: its section or its parts, its key, its columns, its joins and rules (`Combined`, `Join`, `Rule`). No `build` body where a declaration can say it. |
| A subject | A list of `Table`s over repositories, with `Shown` columns for display alone. No loops, casts, regexes or rows made of strings. |
| A fact | A shape with named holes, a model and a place: added from `new-fact`, and one more value is one more line. A hand reader only where no shape can read it. |

Where several files need the same thing and no declaration says it, the declaration is built once in the machinery with a test, and then used by all of them.

**One example first.** Before the areas start, one system is taken through all four layers and shown to the maintainer; every agent is given it as the pattern. The hardest page (Construction) is tried next, so that what the machinery lacks is found before the agents need it.

**Subjects and repositories go by area, one agent each** (hand code and shortcuts in subjects, 2026-12-26): World 7 (888, 542; two agents), World 6 (539, 364), World 5 (462, 256), World 4 (418, 277), World 2 (391, 257), World 3 (387, 275), World 1 (350, 235), Talents (299, 165), and the rest together (Events, General, NPCs, Items, Account). Repositories left with shortcuts: 113 files, most of them untyped reads (84) and joins or rules by hand (76); each goes with its area's agent. A change to the machinery goes to one agent that owns it, never made in an area's branch.

**Caverns** also needs a wiki module for its page data's new shape (`.claude/handoff/W115b.md`): its page changes, so it is its own piece, with a sandbox pass and a go.

**The last test:** someone who has not seen the code adds a new system from the guides alone. Where they stop is fixed.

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
