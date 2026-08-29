# Task 41 — The package is fourteen folders and the ones you'd add to are lost in it

**Status: ready, but ordered.** See "When this runs" — it must not run beside
Task 37 or Task 40.

The maintainer, 2026-08-29: *"The tools folder is getting quite large. The things
users would want to add, say models, overrides, repos should be the main folders
in the idleonwikibot project, the rest should be tucked away somewhere, in a
subfolder probably."*

Decision 102 collapsed the root from 26 entries to 12 and measured why: *"the
overwhelm is the nine Python packages"*. **The same thing has happened one level
down.** `idleonwikibot/` now holds fourteen packages, and the three a person
actually opens to add a data type are three of the fourteen, sorted alphabetically
among the machinery.

---

## Measured, 2026-08-29 at 4.40.2

| Package | Files | Lines | |
| --- | ---: | ---: | --- |
| **tools** | **30** | **9,711** | the largest thing in the project |
| **repos** | 179 | 9,205 | ← a person adds here |
| **models** | 206 | 7,818 | ← a person adds here |
| logic | 21 | 6,007 | |
| store | 18 | 5,174 | |
| diff | 11 | 4,027 | |
| extract | 21 | 3,728 | |
| cli | 17 | 2,337 | |
| app | 7 | 1,596 | |
| export | 7 | 1,458 | |
| sprites | 6 | 853 | |
| save | 4 | 836 | |
| harness | 4 | 587 | |
| **overrides** | — | TOML | ← a person adds here |

Plus `templates/`, and `paths.py`, `__init__.py`, `__main__.py` loose.

**`docs/adding-a-data-type.md` is the document this task exists to make
unnecessary.** Read it first: the folders it walks a person through are the ones
that should be obvious from an `ls`.

---

## Part A — the layout

**The three folders a person adds to stay at the top.** `models/`, `repos/`,
`overrides/`. Everything that is machinery goes down one level.

`templates/` is the open case — a person editing the app's look touches it, but
it is not part of adding a data type. **Ask.**

The name of the subfolder is the maintainer's call, and it is worth showing rather
than describing: `internal/`, `engine/`, `core/`, `lib/`, `pipeline/` all read
differently in an import line, and the import line is where it will be seen ten
thousand times. **Show the real before and after** — a handful of genuine import
statements from the tree, each way.

**Do not flatten anything into the subfolder.** `logic/`, `store/`, `diff/` and
the rest keep their names and their contents; they move as they are.

## Part B — `tools/` is thirty modules with no grouping

Thirty files, 9,711 lines, and the only thing they have in common is being
scripts. They cluster, measured by what they read:

| Cluster | Modules |
| --- | --- |
| the port | `port`, `port_coverage` |
| save slots | `save_slots`, `save_slot_report`, `index_atlas` |
| checking the rules | `value_*`, `statement*`, `statements`, `against_bare*`, `oracle`, `harness_oracle`, `rules_against_the_game`, `absurdity` |
| assets and naming | `asset_families`, `asset_family_report`, `unnamed_images`, `shipped_names`, `grid_check` |
| reports for a human | `questions`, `unnamed_columns`, `unread_sections`, `logic_inputs`, `where_used` |

**Measure the clustering before adopting it.** That table is one reading of the
filenames; group by what each module actually imports and reads, and say where the
two disagree.

### The one thing to look at closely

**Four modules share a prefix and 811 lines:** `against_bare.py` (135),
`against_bare_arithmetic.py` (179), `against_bare_numbers.py` (146),
`against_bare_values.py` (351).

That is the shape of **four generations of one tool**, each written when the last
could not answer a new question. It may not be — they may be four genuinely
different checks that share a name badly. **Establish which**, by reading what each
one asserts, and report it either way. If they are generations, say what
consolidating them would cost and what it would lose; **do not consolidate them in
this task** without asking, because the value check they belong to is Task 37's
live subject.

## Part C — the blast radius, which is not where it looks

| | Count | Risk |
| --- | ---: | --- |
| import lines under `idleonwikibot/` and `tests/` | **1,656** | **zero** — a missed one is an `ImportError`, caught by mypy and 2,092 tests |
| `idleonwikibot.tools.` in **Python** | 34 files | zero, same reason |
| `idleonwikibot.tools.` in **markdown** | **15 files, 108 references total** | **all of it** |

**Decision 102 already learned this once.** Its churn was 722 import lines and its
risk was *"96 references to `python -m cli` across 39 files, 17 of them in dispatch
prompts — nothing tests a document, and a stale prompt hands a future worker a
command that no longer exists."*

Every `python -m idleonwikibot.tools.X` in a brief, a prompt, a decision file or a
`docs/` page is a command a person or a worker will type. **A moved module makes
every one of them wrong, silently.** Fix them, and say how you found them all —
a grep pattern in the report, so the next mover has it.

**`docs/` pages are generated by the very tools being moved**, so several will
regenerate with new invocation lines. Regenerate rather than hand-edit, and say
which.

---

## When this runs

**Not beside Task 37 or Task 40.**

- **Task 37** is live in `tools/value_bundle.py`, `tools/statements.py`,
  `tools/statement_bundle.py` and `logic/` as this is written. This task moves
  those files.
- **Task 40** rewrites `cli/` and `app/`. This task moves both packages.

A rename colliding with an edit is the worst merge this repository can produce,
because git resolves it silently into a file that exists twice or not at all. The
queue guard in step 5 catches a live worker; **this note is for the case where one
finished an hour ago and the board has not caught up.** Check the board.

## Do not

- **Do not rewrite while moving.** A move that also changes behaviour cannot be
  verified by "the tests still pass", because the tests moved too. If something
  wants refactoring, say so and leave it.
- Do not flatten a package into the new subfolder.
- Do not consolidate the `against_bare*` family without asking.
- Do not leave a documented command pointing at a module that has moved.

## Verification

- `python -m idleonwikibot` and every one of its commands still runs.
- Every moved tool still runs under its new path; paste one of each cluster.
- `grep -rn "idleonwikibot\.tools\."` over `.claude/` and `docs/` returns nothing
  stale. Say what the pattern was.
- `tests/test_paths.py` and `tests/test_imports.py` still pass — the second is the
  one that matters here, being one parametrised case per module.
- `ls idleonwikibot/` shows the folders a person adds to, and little else.
- The suite, `ruff` and `mypy --strict` clean.
- `docs/adding-a-data-type.md` matches the new layout.

## If you need more

`context/decisions/foundations.md` — decisions 102 and 103 for the last move of
this shape and what it measured, 110 for reading narrowly;
`context/state/structural.md` for the current layout and the standing length
exclusions; `docs/adding-a-data-type.md` for what a person actually opens.
