---
task: dungeon-passive-columns
bump: patch
format: true
renderer: false
---
- `DungeonPassiveRepo`'s passives name their last two columns for what they
  hold: `unit` (`%` or the game's blank `_`), formerly `stat`, and `statKey`,
  the key the game totals the bonus under (`maxHp`, `critChance`, `EXP`),
  formerly `levelUpText`. Both renames are recorded in
  `overrides/names/renamed.toml`, so a comparison with an older capture reports
  them unchanged.
