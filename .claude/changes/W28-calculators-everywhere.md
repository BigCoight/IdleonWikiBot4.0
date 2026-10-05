---
task: W28
bump: minor
format: true
renderer: false
---
- **Cost formulas in the data.** Every upgrade, purchase and per-level table whose
  price or value the game computes now publishes it as a formula on `L` in the
  calculator gadget's language. The fields are `costFormula`, plus
  `dnaCostFormula`/`mealCostFormula`, `pointsFormula`, `levelUpFormula`,
  `bonusFormula`, `healthFormula`/`rewardFormula`, `arcaneCrystalFormula`,
  `primeFormula`/`primeDamageFormula` and `streakFormula`. The subjects are
  Upgrade Vault, Arcade, the Emperor's showdowns, Grimoire, Tesseract,
  Summoning, Orion, Poppy, Bubba, Atom Collider, Salt Lick, the Royal Armory,
  Spelunking's shop, the Zenith Market, Clamworks, Dungeon items, Sneaking,
  Breeding, Arcane Crystal, Killroy Prime, Post Office streaks, the Gaming
  Palette, the Gem Shop, Limited Specials, the Tome, the minigames, Coral Reef
  and Coral Kid, the Caverns' measurements, Fountain and Cove, the Day and Night
  Markets, the Compass (at the least dust price), Sushi Station, Jelly
  Operator (and its cell levels), Mr Minehead's upgrades (at the server's mine
  cost, published as `mineCost`) and the meal levels (`mealLevelFormula`).
  `core/wiki/cost_formula.py` evaluates a formula exactly as the gadget does.
- **Each formula is held to the game's own rule.** New rules facts read the
  game's cost branches: `summoning_cost_rules`, `bubba_cost_rule`,
  `atom_cost_rule`, `armory_cost_rule`, `spelunking_cost_rule`,
  `clamworks_cost_rules`, `dungeon_item_cost_rule`, `sneaking_cost_rule`,
  `breeding_cost_rule`, `minigame_cost_rules`, `arcane_cost_rule`,
  `palette_level_up_rule`, `gem_cost_rule`, `tome_points_rules`,
  `coral_cost_rules`, `measurement_cost_rule`, `caverns_shop_cost_rules`,
  `market_cost_rule`, `compass_cost_rule`, `sushi_cost_rule`,
  `jelly_cost_rule` and `minehead_cost_rule`.
  `tests/test_cost_formula.py` runs each rule against its formula at three
  inputs, for every row.
- **New data page `Module:Minigames/data.json`**: the Hoops and Darts upgrades,
  each with its text and cost formula. The wiki's names for them live on
  `Data:Minigames Notes`.
- **New data fields.** Arcade's bonuses gain their `curve`. Bubba's upgrades
  gain `maxLevel`. Breeding's upgrades gain `effectText` and a `curve` (or a
  `bonusFormula` for the power bonus). The Palette's colours gain `effect` and
  a `curve`. The Emperor's showdowns gain `rewards`.
- **On the wiki:**
  - Typing a level into a row's box shows the next level's cost, what was spent
    to reach it and what is left to the max, before discounts.
  - A box over a per-level table (Emperor showdowns, Arcane Crystal, Killroy
    Prime, Post Office streaks) gives the value at any level, past the listed rows.
  - The Palette's colours give their bonus and level-up chance at a level.
  - The Tome's lines give their points at a quantity.
  - The Gem Shop's and Limited Specials' purchases whose price climbs give their
    next price, gems spent and gems to max.
  - Boxes over the meal levels (cost and total at any level) and the Jelly cell
    levels (EXP to next, EXP from level 0 and damage bonus at any level).
  - A one-level purchase keeps its listed price, and a max past 998 draws no
    To Max line.
  - Clamworks reads one Promotion box per page.
- **Module:GameTable**: `costs`, `atLevel`, `pageInput`, `levelGroup` (with
  `digits` and `placeholder`), and a row's `minLevel`. A row holding a cost line
  gets its level box, and a card board's phone key keeps its own box names.
- **The GameCalculator gadget** reads `atlevel` and `sumlevels`, cost lines,
  the `pick` format, 2,000 fields a scope, the `intervalAdd` curve and every
  curve's offset. It reads its coins from `Module:CoinDisplay/coins.json`.

The suite ran in the branch's worktree against the main checkout's extracted
1.22 sections (a pytest plugin points `paths.SECTIONS_ROOT` there): the test
files this change touches and every test importing a changed module (48
files): 391 passed, 23 skipped, 1 failed. The failure is
`test_the_documented_pages_are_every_page_the_bot_builds`: main builds
`Module:Worlds/data.json` and its docs do not list it, so it fails on main too.
The 23 skips are the rules tests whose facts main has not extracted yet; they
pass when the facts are read from the archived 1.22 bundle. After merging,
`extract --facts-only --version 1.22` on main makes them run in the suite.
`format: true` was measured by building the 32 touched data pages with main's
code and with this branch's and comparing their keys: every page gains keys,
none loses one, and `Module:Minigames/data.json` is new. `renderer: false`:
nothing reaches the deciphered rules' text.
