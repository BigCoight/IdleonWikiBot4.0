---
task: architect
bump: patch
format: false
---
- Task 50 gains the overrides reorganisation: **30 flat TOML files into five
  folders** — `names/` (8 files, 3,128 entries), `tables/` (15, 1,780),
  `sprites/` (3, 702), `layout/` (3, 74), `archive/` (1, 262). All 30 placed,
  nothing left over.
- The axis carries information rather than tidying: **`names/` claims something
  about the game and can be wrong about it; `layout/` claims only that you would
  rather look in one place.** Decision 124 already records that distinction for
  `asset_groups.toml`; the tree now shows it.
- **`versions.toml`'s header is false.** It says it is the only file in the
  directory that code writes; `section_indexes.toml` is written too, and that
  file already lost five hand-worked entries once when a run replaced it.
