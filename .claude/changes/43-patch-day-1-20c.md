---
task: 43
bump: minor
format: false
---
- **1.20c captured, and named by the code rather than by hand.** `update` with no
  `--version` printed *"named 1.20c: the build states 1.20, which is already
  captured, so this is the next hotfix of it"* -- decision 174's first live
  firing. 50 captures now, 1.00 to 1.20c, every one with its bundle and its pak.
- **Decision 96's format warning fired on a pair that mattered**, for the first
  time since it was built: 1.20b at `formatVersion 3` against 1.20c at `5`. Both
  readings were run and compared block by block. **The logic diff reported 247
  changed rules; re-derived it reports 20.** Data and assets came out
  byte-identical between the two readings, so the whole contamination was Tasks
  33 and 37's rendering changes and none of it touched a model's shape.
- **What the game actually changed:** 0 new sections, 0 removed, 0 newly failing;
  6 sections resized; 16 of 150 repositories moved; 1 rule added, 2 removed, 20
  changed; 79 new assets, 30 redrawn, 0 removed. A new event -- High Low for
  Buried Treasure, Baskets for Coolers -- a new companion, **Verminous**, and
  **Ricecake** promoted out of *"not officially in the game and may never be"*.
- **Rule 4's first live test found a defect in half of it.** Bare `export`,
  `validate`, `images` and `sprites` all pick the newest capture and say so; bare
  `logic` exits 2, because `resolve.bundle_for` never asks the archive when no
  label is given. **Reported, not fixed.**
- **`sections-diff` prints a build nobody typed** -- `1.20b 1.20c` answers
  `Sections: 1.20a -> 1.20c`, off the manifest's provenance string rather than the
  label. **Reported, not fixed.**
- Counters re-measured on 1.20c: **41,354 rows** across 150 repositories, 314
  sections, 18,390 assets (5,258 named), 1,069 rules across 57 logic functions,
  32 export problems, `_customBlock_` 57 of 237 covered, 2,165 tests passing.

`format: false` is measured, not judged: no code changed in this task at all, so
the shape of the exported data cannot have. The `formatVersion 3 -> 5` gap this
report is about was stamped by Tasks 33 and 37, which already declared it.

The sprite figures on the board (*219 cut, 610 written, 0 unresolved*) were stale
rather than broken by this patch: 1.20c measures 216 cut, 590 written and 3
unresolved, **and so does 1.20b**. The state files now carry the measured pair.
