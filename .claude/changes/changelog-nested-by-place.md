---
task: changelog-nested-by-place
bump: minor
format: false
renderer: true
---
- **The changelog page nests by place.** `Module:Changelog/<build>/data.json` holds areas → systems → subsystems → tables (one repository's rows). Each table carries its full place (`["World 6", "Sneaking", "Jade Emporium"]`) and its full name (`table`), and is named without the words its place already says (`Jade Emporium Order` under Jade Emporium is `Order`). Each row carries the key its table uses. A system or subsystem none of whose repositories had rows on the older build is marked `arrived`.
- **`Module:Changelog` draws it.** The contents are the areas in newspaper columns, each listing its systems with their counts. A level holding one thing is one fold named by its path (`Sailing › Artifacts`), and a system named as its area is the area itself. The badges are NEW SYSTEM, NEW TABLE and NEW (a subsystem or row). Each fold has its own anchor (`cl-<table name>`, `cl-<area> <system>`). The stylesheet has rules for the inner folds and the columns.
- **Rows keyed by position are aligned by content.** Where every key of both builds is a position, `core/diff/data.aligned` pairs rows by content:
  - a row inserted mid-list is one new row, and the rows after it are unchanged;
  - a run of differing rows as long on both sides is renamed in place;
  - a field holding the row's position on every row (`index`) is not a change;
  - a removed row keeps its old position as `old N`.
- **A code fact the older build lacks is new code, not a hold.** A repository is held for an older-build fact only when that build's code holds one of the fact's anchors (`facts.registry.absent_from`, `facts.shapes.anchors.anchors_in`). Where no anchor is there, the repository is compared as each build reads it.
- **Curves, growths and ranges are compared whole.** A model that is one value declares `Meta.whole` (a new `Meta` key), and its sentence is in `core/diff/subjects.SAID`. The new sentences:
  - `LevelCurve` in the per-level notation (`{2 per level}`);
  - `SneakingMasteryScaling`, `MenagerieCostGrowth`, `RollRange`, `DustRange` and `TypeRange`.
  A test holds the flag and `SAID` to each other, and fails on a model named `…Curve`, `…Scaling`, `…Range` or `…Growth` without the flag.
- Measured on the re-derived 1.22 → 1.23: 45 tables in 31 systems, 469 rows, data page 254,131 bytes. The render takes 3.7 s, at 615 KB of the 2 MB post-expand cap. Held: Clamworks Upgrade and Coral Kid Upgrade, whose facts do not read 1.22's code although it holds them. Legend Talents and Breeding Arena Bonus publish, their facts being new code in 1.23. Clamworks Promotion now reads 4 new and 1 removed (was 3 new and 1 changed); no other table moved. `format` is false: exported repository data keeps its shape; only the changelog's own data page changed.
- One `wiki-changes --rebuild` takes 15–20 minutes. The backfill of the other archived builds and the replacement of the per-repository pages are not part of this change.
- Tests ran in the worktree against the main checkout's generated sections: 9 test files, 384 passed, 3 skipped (they need 1.20d, which the checkout does not hold). Ruff and mypy are clean on the 19 changed files.
