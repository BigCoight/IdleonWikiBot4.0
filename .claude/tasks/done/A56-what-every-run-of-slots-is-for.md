# Task A56 — What every run of slots is for

Task A55 named `save.TowerInfo[9..17]` and then read its loops, and the reading
worked because two separate things lined up: the container is **aligned** to a
shipped table, and its runs **tile it exactly**. Neither was built for that
purpose and neither is used for it yet.

The maintainer, 2026-08-31: *"I want all save slots labelled and all spans
inferred. I want loops that use these spans to give a rough comment on what they
could be doing."*

**One of those three is not reachable and the shortfall is most of it.** Measured
on 1.20d: of **2,862** save-slot rows, **844 carry a name**, **1,108 have a weak
route and nothing to call it**, and **910 have no route at all**. Naming the
other 2,018 means inventing 2,018 names. So this task builds the routes that are
actually available, labels what they reach, and **states the ceiling as a
number** rather than filling it.

## The measurement this task turns on

**The blocks are real.** Of the **53** containers whose loops walk a run:

| | |
| --- | --- |
| runs tile the container with no gap | **38** |
| tile it *and* end exactly where a real save's list ends | **14** |
| have a gap | 15 |

`TowerInfo` was not a coincidence. `AchieveReg` is one run of 420 against
`RegAchieves`' **420 rows**; `PrayersUnlocked` is one run of 25 against
`PrayerInfo`' **25**; `ForgeItemOrder` and `ForgeItemQuantity` are three runs
each covering 0..47 against a save holding 48.

**Two shapes, and the second is the prize.**

- **1:1** — one run, the whole container, as wide as the aligned table.
  `AchieveReg`, `PrayersUnlocked`.
- **striped** — *k* blocks of *n*, where *n* is the aligned table's row count.
  `save.TowerInfo` is `[0..26] [27..53] [54..61] [62..65] [66..92]`: three blocks
  of 27 and two small ones, 93 in total, and a real save holds 93. Each block of
  27 is a **different property of the same 27 rows**.

## Phase 1 — The comparison route

What made `TowerInfo` legible was not the alignment. It was that the slot is
**compared against a named function**: `TowerInfo[66 + i]` against
`WorkbenchStuff("TowerBuildReq", i, 0)`, at the same index, in the same
expression. That is the paired-index route with a *function* on the other side
instead of a table, and nothing looks for it.

- Find every save read compared against a named call taking the same index.
- The route **names nothing on its own**: it says the slot is measured against
  `TowerBuildReq`, which is a fact about the slot and not a word for it. Same
  shape as the write inference -- `names_alone = False`.
- Measure the false-positive rate before building on it, the way 55 did: the
  loose form and the tight form, and what the difference costs.

## Phase 2 — Blocks, and what a block is

- **Derive the partition per container** from the runs Task A55 already finds:
  the blocks, the gaps, and whether the total matches a real save's length.
- Where a container is **striped by an aligned table's row count**, that is a
  finding worth recording: block *j* is the *j*-th property of that table's rows,
  and slot `j*n + i` belongs to row *i*.
- **Do not name the striped slots after the row.** `save.TowerInfo[27]` is not
  "3D Printer"; it is something *about* the 3D Printer, and the block's role is
  the unknown. Name the **block** and leave its members alone -- that is the
  span/member distinction the atlas already makes, and this is the case it was
  written for.

## Phase 3 — A dossier per run, made only of quotes

Every run gets a note, and **every clause in it is something the bundle says**:

- the enclosing function's own name (`_event_3`, `_customBlock_WhenUPressPlayButton`);
- what the slots are compared against (`WorkbenchStuff("CogBuildReq", i, …)`);
- the constants written into them (`-1`, `0`, `GenINFO[17]`);
- the shipped table the container is aligned to, and the block's place in the
  partition;
- what a real save holds there, as a shape.

Measured, of the 204 runs: **12 have both a named enclosing function and an
aligned table, 158 have one of the two, and 34 have neither** -- and the 34 say
so. **No generated English sentence.** A reader draws the conclusion; the report
supplies the quotes. The project's first principle is that a plausible-looking
value in place of a real one is worse than an error, and a written guess about
what a loop is doing is exactly that.

## Where it goes

- The dossier -> a generated report, `reports/save-spans.md`. Regenerable, binds
  nothing.
- The span names -> `overrides/names/save_indexes/` as `span = [...]` entries,
  `verdict = "proposed"`, through the writer Task A55 built.
- **Nothing reaches a rendered rule** unless somebody confirms it. No generated
  prose in the deciphered output.

## Scope of the first pass

**The 25 aligned containers**, and prove the block partition generalises past
`TowerInfo` before widening. The other 28 with runs get the dossier and whatever
the routes reach.

## Already decided

Decisions 22, 24, 76 and 233-237 stand. **Decision 22 is not weakened**: this is
supply and evidence, not binding. **A striped block does not give its members the
row's name** -- that is decision 22's failure by the wrong-depth route, which
this project has already made once with `Holes[11]`.

## Acceptance

- **The block partition per container, with the gaps.** Paste the table: how many
  tile, how many match a real save, how many do not.
- **The comparison route, with its false-positive rate measured both ways.**
- **A dossier for all 204 runs**, and the 34 with no evidence saying so.
- **`save.TowerInfo`'s five blocks recorded as spans**, `27..53` written as an
  open question rather than a name -- one tutorial string is not enough to
  separate "remaining cost" from "stage counter".
- **The ceiling stated as a number**: how many slots still have no route, after
  every route this task adds.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/extract/indexes.py` for the runs and the loop bounds;
`core/extract/paired.py` for the alignment and what makes one evidence;
`core/naming/subjects/spans.py` for the span subject and why its blind spot
exists; `core/naming/persist.py` for the writer; decisions 227-237.
