---
task: W49
bump: minor
format: true
renderer: false
---
- **Royal Marble's card lists each marble's base drop chance**: the Royal
  Armory data page's Royal Marble row carries `marbles` (each marble the
  kingdom's maps drop, its world and its chance) and `marbleNote` (how much
  likelier the first marbles are). Read from the game's `MarbleDrop` rule and
  the kill code: `ArmoryFills.marble_growth`, and the new published fact
  `marble_drops` (`MarbleDrops`: the maps a world spans, the early boost, the
  marble item's stem).
- Tests ran in the worktree against the main checkout's 1.22 extract, with the
  `armory_fills` and `marble_drops` facts read from the 1.22 bundle (run
  `extract --version 1.22 --facts-only` on the main checkout after merging).
  The touched test files pass; the whole suite was not run.
