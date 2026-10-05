---
task: W36
bump: minor
format: true
renderer: false
---
- **Gaming's Fertilizer upgrades by level.** The `gaming_rules` code fact gains
  `FertilizerUpgCosts`, `SproutValueBase`, `SproutGrowthTime` and
  `SproutCapacity`. A new `GamingFertilizerRepo` runs them for each upgrade and
  level: the cost of the next level in bits, and the effect with every other
  bonus at none (base value in bits, seconds per growth cycle, sprouts held).
  Sprout Value's price reads the server variable `GamingFertCostExpA` (132 in
  the 1.22 reading). Sprout Capacity stops at level 21, where it reaches 24
  sprouts; Sprout Value and Sprout Speed are held to level 500.
- **`Module:Gaming/data.json`** gains `fertilizer` (each upgrade's name, text,
  effect and cost formulas in the calculator gadget's language, the fill for
  the game's `{`, its unit, its level-0 values and its max level),
  `fertilizerServer` (the server variable, its value and when it was read) and
  `shellRankFormula` (the plant evolutions any Elegant Seashell rank needs, on
  the rank the screen shows). Every formula is refused unless it equals the
  game's rule at every level or rank held; all of them agree exactly on 1.22.
- **On the wiki.** The Gaming article draws the three Fertilizer upgrades as
  cards with a level box: the effect at the level, the next level's cost,
  what was spent and, for Sprout Capacity, what is left to the cap. Sprout
  Speed carries a note from `Data:Gaming Notes`. The Elegant Seashell table
  has a box for any rank past it, from 46.
- **Bits as the game writes them.** `Module:BitDisplay` and
  `Module:BitDisplay/bits.json` (six colours, each 10^18 of the one before)
  write an amount the way the game does: in the colour it is counted in,
  rounded down on the game's ladder, with no QQ, gold past 10^18 in the game's
  e notation, and the full amount on hover. `Template:Bitsdisplay` (Gaming,
  Divinity) and the Superbit prices use it, and the calculator gadget gains a
  `bits` format that reads the same list.
- Tests: `test_formula_tables.py`, `test_wiki_dungeon_and_gaming_tables.py`
  and `test_breeding_gaming_dungeons.py` (30 passed), plus the tests that list
  every repository, in the worktree with 1.22's sections and regenerated code
  facts. The whole suite was not run.
  `test_ts_export.py::test_no_column_reaches_the_typescript_as_a_position`
  fails on `LevelCurve.x1/x2` with or without this change.
