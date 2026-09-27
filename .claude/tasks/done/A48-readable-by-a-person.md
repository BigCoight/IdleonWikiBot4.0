# Task A48 — Readable by a person

**Status: ready, and it runs LAST and ALONE.** The maintainer, 2026-08-30:
*"shouldn't the code cleanup run by itself after everything else, considering it
is going to clean up everyone's code?"*

**Two reasons, and the second is the one that forces it.**

It cleans up whatever the other tasks wrote, so running it first means passing
over code that has not been written yet — Tasks A50 and A51 add a store, a review
view, a classifier and a check, and every one of those is new code this task
exists to judge.

**And its verification cannot survive company.** The check here is not the suite,
which moves with the code; it is that **the export comes out byte-identical**
against a tree kept from before. **Any other task merging mid-flight moves that
baseline**, and the one guarantee this task rests on stops meaning anything.

So: no worktree, no parallel run. **The shared tree, with nothing else in
flight**, and `git status --porcelain` and `git branch --list 'task-*'
--no-merged main` both empty before it starts *and* still empty when it
verifies.

The maintainer, 2026-08-30: *"I want the code as humanly readable as possible. I
want complex code split into many sub functions, the works."*

**Worktree: no.** Not because it writes to `archive/` -- it does not -- but because
it must be the only thing in flight. See the status note above.

---

## Measured, 2026-08-30 at 4.45.2

**546 files, 56,144 lines, 2,065 functions.**

| | recorded before | now |
| --- | ---: | ---: |
| functions over 40 lines | 43 of 1,661 — **2.6%** | **133 of 2,065 — 6.4%** |
| files over 400 lines | — | **30** |
| `core/logic/simplify.py` | 337 lines | **1,048** |

**2.6% was recorded as *"the lowest it has been, while the codebase grew by half
again"*.** It is now two and a half times worse, and `simplify.py` is past a cap
this project wrote down: `state/structural.md` says *"nothing in `logic/` exceeds
400 now; the largest is `simplify.py` at 337."*

### The longest functions

| Lines | Branches | | |
| ---: | ---: | --- | --- |
| **177** | 14 | `write_report` | `core/store/sprites.py:569` |
| 111 | 9 | `export_version_sprites` | `core/store/sprites.py:238` |
| **97** | **33** | `_call` | `core/tools/checks/value_bundle.py:398` |
| 95 | 15 | `export_images` | `core/export/images.py:323` |
| 91 | 10 | `_one` | `core/cli/sweep.py:192` |
| 86 | 8 | `_animations` | `core/extract/resources.py:202` |
| 84 | 12 | `main` | `core/tools/checks/against_bare_values.py:243` |
| 82 | 18 | `propose` | `core/tools/saves/save_slots.py:418` |
| 82 | 13 | `asset_categories` | `core/store/archive.py:152` |
| 81 | 22 | `_folders` | `core/export/images.py:420` |

**`write_report` at 177 lines is the longest function ever measured in this
codebase.** `tools/port.py:survey` held that title at 104 and was called *"the
worst function in the tree at every measurement"*.

### The longest files

`simplify.py` 1,048 · `questions.py` 863 · `diff/reading.py` 787 ·
`diff/changelog.py` 770 · `repos/overrides.py` 765 · `store/archive.py` 761 ·
`store/sprites.py` 745 · `diff/logic.py` 732 · `logic/layout.py` 630 ·
`tools/port/port.py` 624

### Hard to read for reasons length does not capture

| | |
| --- | --- |
| `core/app/server.py:128 _route` | nested **12 levels deep** |
| functions nested 4 or more deep | **59** |
| `core/store/images.py:120 export_version_images` | **10 parameters** |
| `core/store/capture.py:294 _entry` | **10 parameters** |
| `core/diff/canonical.py:232 _first_argument` | depth 8 |

**Depth is the one that matters most.** A twelve-deep function cannot be held in
a reader's head whatever its length, and `_route` is 32 lines — it would pass
every length rule this project has.

### The standard describing all this is four times stale

`standards/coding_style.md` opens:

> *"These are not aspirations. They are what the existing **14,800 lines**
> already do."*

There are **56,144**. A standard that describes a quarter of the codebase is not
being checked against it.

---

## What this task is not

**Not splitting for a number.** Decision 106 refused exactly that for
`run_update`, and the reason still holds:

> *"Extracting the middle would hide the one thing the module exists to show —
> what patch day actually does, start to finish — to move a number."*

**A function is long because it is hard to read, or it is long because it is a
list.** `write_report` at 177 lines may be six sections that each want a name, or
it may be one honest sequence. **Read it before splitting it**, and where the
length is the clearest form, say so and leave it — with the reason written down,
as 106 is.

### The standing exceptions, which are not defects

Do not "fix" these without saying why the recorded reason no longer holds:

- **`run_update`** (decision 106) — thirty of its lines are parameters and a
  documented `Args`/`Raises` block; the body is six named pipeline stages.
- **`core/logic/rewrite.py` and `core/extract/evaluate.py`** — one method per
  syntax node, *long because the grammar is*.
- **`cli/archive.py` and `cli/diff.py`** (decision 105) — each holds one argparse
  subcommand group, and splitting means two files cooperating to build one
  `add_subparsers`.

**But `simplify.py` at 1,048 is not on that list**, and neither is
`store/sprites.py`. Those are drift.

---

## The hard constraint

**Behaviour does not move.** This is a refactor, and the way a refactor lies is
that its tests move with it.

- **The export must be byte-identical.** Export the newest capture before and
  after and diff the trees. That is the check, not the suite.
- **The suite passing is necessary and not sufficient**, because the tests are
  part of what moves.
- **Nothing a function asserts, raises, or logs changes.** A `Raises:` block that
  stops being true is a silent behaviour change.

**Where a split changes a public name**, say so and count the call sites.

## What "readable" means here, concretely

- **A name per idea.** A block with a comment saying what it does is usually a
  function wanting a name — and then the comment is the name and can go.
- **Depth before length.** Prefer an early return, a guard clause, or a named
  predicate over another level of indentation. **59 functions nest four or more
  deep**; that is the number to move.
- **Ten parameters is a shape, not a signature.** Two of them take ten. Ask what
  the group is.
- **Do not invent a layer.** A helper called once, ten lines above its only
  caller, that has no name of its own, has made the file longer and the reader's
  job harder.

## Do not

- Split a function to move a metric. **If the length is the clearest form, leave
  it and write down why** — that is a result, not a failure.
- Touch the standing exceptions without arguing the recorded reason away.
- Change behaviour, a signature's meaning, or what anything raises.
- Rewrite a docstring beyond following the code it describes. Task A44 settled the
  house style; this task keeps it.
- Do it in one commit. A commit per module, reviewable on its own.

## Verification

- **The export is byte-identical**, before and after. Paste the diff result.
- Tests, `ruff`, `mypy --strict` clean, and the **test count has not fallen**.
- Re-measure and paste the same table this brief opens with: functions over 40
  lines, files over 400, the longest ten, the deepest ten, parameter counts.
- **Every function still over 40 lines has a stated reason**, in the code, next
  to it.
- `standards/coding_style.md` describes the codebase that exists — including its
  own line count.
- Say which public names moved, and how many call sites each.

## If you need more

`standards/coding_style.md` for the rules being brought up to date;
`context/decisions/foundations.md` decisions 105 and 106 for the exceptions and
the reasoning that protects them; `context/state/structural.md` for the trend
table and the caps this drifted past.
