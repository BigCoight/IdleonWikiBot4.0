---
task: W52
bump: minor
format: true
renderer: false
---
- **Weekly Battles' digits tasks give the smallest count they accept.** A new
  code fact, `weekly_digit_tasks`, reads which tasks count digits
  (`Math.ceil(getLOG(x))`, tasks 17 and 19 to 23) and `getLOG`'s divisor
  (2.30259). Each such task row publishes `least`: 10,001 for five digits of
  kills (exactly 10,000 reads as four) and 1,000,030 for seven digits of max
  damage. The wiki's tasks table and boss boxes now show these in place of
  the 100,000 they gave.
- **A monster no map fights is placed by the scene that spawns it.** A new
  code fact, `scene_spawns`, reads the monsters each map's own scene script
  spawns, and `SceneSpawnFacts` (Enemies) joins each to its map and world:
  193 rows on 1.22. 44 enemies the game placed nowhere before now have an area
  and world, Verminous (The Royal Castle, Blunder Hills) and 38 skilling
  nodes, fish and bug nests among them.
- **Gaming publishes the Mutation upgrade** (`mutate`): a sprout's chance to
  evolve each growth cycle, floored to 0.01% as the screen draws it, and the
  bits each level costs, from `GamingShopUpgradeRepo`. 13% and 36 bits at
  level 0, 13.68% and 3,529 bits at level 10. The Gaming page's Mutation
  section has the calculator.
- **Bonus rows only an inline rule reads come from the game.** A new code
  fact, `screen_formulas`, holds five stats the game computes inside a
  screen's or an event's code (Alchemy bubble slots, a shrine's EXP away from
  its map and when moved, a crafted item's stats, Worship Tower Defence's
  starting points); `StatBonusRepo` reads them beside `stat_formulas`. A new
  fact, `fractal_island`, and `FractalIslandBonusFacts` (Worlds/2) hold
  Fractal Island's eight bonuses and the hours each needs. New term sources:
  merit shop purchases (`Tasks[2][shop][item]`, both description lines),
  the Gem Shop's Richelin Kitchen (`GemItemsPurchased[120]`), Clamworks
  promotions and Fractal Island; a source's `dispatch` matches a save read's
  first index, and its `text` joins fields with `+`. Newly named stats: Cog
  Inventory Slots, Minimum Book Level, Worship Totem HP and the five screen
  stats. `Module:Bonuses/data.json` gains 58 rows (30 of them merit
  purchases), renaming none in use.
- **Equinox dreams name the talent their cloud opens** (`talent`: dream 5,
  Dreamer Damage), and **Medal seeds name the lore boss they wait on**
  (`lore`: Blushpit's Greg, from the new `medal_seeds` fact).
- **Sailing's notes are TableNote calls** (`NOTE_TEMPLATE`), as Caverns' and
  Skill Mastery's now are on the wiki.
- **Notes checked against the game's own cells**: the notes check draws
  every article reading a notes page with that page emptied and fails a note
  that repeats, or gives numbers apart from, the cell it replaces. On the
  wiki, the notes pages went from 3,005 note values to 2,868 (150 pages),
  and 27 written item sources repeating a game source were removed; every
  note the check still flags (70) is kept with its reason.
- Tests ran in a worktree against its own 1.22 extract (`extract --version
  1.22`, facts included); run `extract --version 1.22 --facts-only` on the
  main checkout after merging. The touched test files and the fact and
  export tests pass; the whole suite was not run.
  `test_ts_export.py::test_no_column_reaches_the_typescript_as_a_position`
  fails on `JusticeRule.picks` with or without this change.
