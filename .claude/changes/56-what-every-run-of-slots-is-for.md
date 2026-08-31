---
task: 56
bump: minor
format: false
renderer: false
---
- **Nothing this task adds can name a run of save slots, and that is the
  result.** Of the 204 runs the bundle's loops walk on 1.20d, **3 carry a name
  and a person typed every one, 124 have evidence and nothing to call it, and
  77 have no evidence of any kind.** The save-slot ceiling did not move at all:
  **910 of 2,862 rows have no route before this and 910 after.**
- A new evidence class, `compared`: the game reads a save slot and calls one of
  its own blocks at that index, in one expression --
  `save.TowerInfo[66 + i]` against
  `_customBlock_WorkbenchStuff("TowerBuildReq", i, 0)`. **117 comparisons over
  739 sites across 35 containers.** It says what a slot is measured against,
  which is a fact about the slot and not a word for it, so it carries
  `names_alone = False` and proposes nothing.
- The route's false-positive test is arithmetic and is **counted on every run
  rather than asserted once**: the index has to be the call's own argument plus
  or minus a whole number. 869 sites reach it, 113 are refused across 20 route
  pairs, 19 of which are refused everywhere -- **13.0% of the sites, 14.3% of
  the pairs** -- and all nineteen were read: every one is indexed by something
  else, `save.StampLevel[e / 1000]` beside `StampDetails(e)`. Without the test
  the route reports 133 route pairs; without the "a call the game named" test as
  well, 535; loosened all the way, 2,667 over 35,843 sites.
- A container's runs cut it into blocks. Of the **53** containers whose loops
  walk a run, **38 tile from slot 0 with no hole and 14 of those end exactly
  where the newest real save's list ends** -- corroboration from outside the
  bundle. `save.TowerInfo` is `[0..26] [27..53] [54..61] [62..65] [66..92]`,
  93 slots against a save holding 93.
- **A gap is a result and carries its reason.** The 15 containers with a gap
  have 28 holes; `Divinity[0..11]` has all twelve slots spelled at a literal
  index elsewhere, so the loops simply do not walk it, while
  `CogOrder[109..227]`, `Printer[0..4]`, `MonsterAlive[0]` and
  `Number2Letter[25]` are reached by nothing at all.
- **The stripe does not generalise, and the measurement is the finding.** A
  block as wide as a table the container is read beside, where another block
  shares that width, is that table's rows held again. Of the 25 aligned
  containers only 7 have runs, and exactly one is striped: `TowerInfo`, three
  blocks of 27 against a 27-row table. `AchieveReg` (420 of 420) and
  `PrayersUnlocked` (25 of 25) are 1:1 rather than striped.
- `reports/save-spans.md` is new: a dossier for **all 204 runs**, ceiling first,
  every clause a quote from the bundle or a real save, and the 77 with nothing
  saying so in the same shape as the rest. No generated sentence about what a
  loop is doing.
- The developer question list gains **question 7** -- what does each stretch
  hold, one per row -- with `save.TowerInfo[27..53]` on it. It is measured
  against `WorkbenchStuff("ExtraMaxLvAtom")` once, and one call cannot separate a
  remaining cost from a stage counter, so it is a question rather than a name.
- A slot span is now storable, keyed `span = [66, 92]`, so the review view has
  an accept button for one. No code writes a span entry: every route that
  reaches a run reaches it without a name.

`renderer` measured, not judged: `logic --version 1.20d --markdown` run with
`main`'s code and with this branch's produces **60 files, byte for byte
identical, `_rules.json` included**. Nothing here touches the annotator, and a
span entry reaches a rendered header only behind `--with-proposals`, where none
was written.

`format` is false by inspection rather than by export diff: no model, repository
or exported key is touched by this branch -- the changes are two new
`core/extract/` modules, the span subject's routes, one report and the question
list.
