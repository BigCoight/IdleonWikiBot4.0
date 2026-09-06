---
task: 92
bump: patch
format: false
renderer: false
---
- **A comparison empties its output directory before it writes.** The changes
  tree is named for the newer build alone, so every comparison ending at 1.21
  writes into `1.21/wikitext/changes` whatever it compared or how — and
  `run_wiki_changes` only ever wrote. A page the previous run produced and this
  one does not survived indefinitely.
- **Eleven stale pages were one command from being published as 1.21's news.**
  An at-the-time run of 1.20d → 1.21 left 24 pages; the re-derived run of the
  same pair produced 13 and overwrote those, leaving 11. They were `Bubble` (all
  232 rows), `Card` (all 273), `Item` (400), `Talent Tree`, `Arcade Bonus`,
  `Guild Bonus`, `Post Office Upgrades`, `Chapter`, `Bonus`, `Gem Shop` and
  `Dungeon Passive` — **precisely the repositories tasks 79 and 83 converted.**
  This project's own model work, wearing the game's clothes.
- `changes.empty(root)` takes every page and the directories they sat in before
  the run writes, and **returns what it took so the run says so**. `_pair.json`
  the caller rewrites immediately; `_uploaded.json` is what was last published
  and nothing regenerates it, so both are kept.
- **An at-the-time tree is refused at upload**, from the mode `_pair.json`
  already records. Refused rather than warned: the mode is knowable here and
  invisible to a reader of the published page. **A tree recording no mode is
  still published**, because not knowing is not the same as knowing it is wrong.

Reproduced before fixing: an at-the-time run writes exactly those 24 pages, and
23 of the 24 files found on disk were byte-identical to it.

Written by the architect at merge from the branch's own finding, which declared
`bump: patch`, `format: false`, `renderer: false` — no model and no exported
shape moved.
