---
task: W45
bump: minor
format: true
renderer: false
---
- **Sections with a picker in GameTable.** `T.sections` draws groups as a
  picker of cards and one collapsible section each, the section's head its
  toggle; the `sections` layout option takes `picker`, `title`, `image`,
  `count` (`{n}` the rows), `anchor`, `collapsed` and `stack`, from Python
  (`Sections`) as from a module. `{{Section Box}}`, `{{Section Box/End}}` and
  `{{Section Picker}}` give editors the same block. The Justice monument's
  cases, Vendors, Quests/dialogue, Cards and Spelunking's tunnels draw with it.
- **Vendors from the game's code.** New fact `vendor_buy_price` (a shop asks
  4 × an item's sell price, before the price bribe) and `VendorPriceFacts`;
  `Module:Vendors/data.json` publishes the nine shops' 149 items with base
  price and daily stock. `Module:Vendors` keeps Cargo's `VendorItems` filled.
- **Research shapes.** New fact `research_shape_text`; `ResearchShape` gains
  `screen_text`, the line the screen writes under a shape ("Multiplies Grid
  Bonuses by 1.25x").
- **The Tome's nametag claim interval.** New fact `tome_nametag_reset`
  (2,628,000 s); `TomeRules` gains `nametag_reset_seconds`, and
  `Module:Tome/data.json` a `nametagReset` table.
- **Minau's measurement multipliers.** New fact `measurement_rules` (each of
  the eleven quantity types and the multiplier's numbers) and
  `MeasurementRulesFacts`; each measurement row publishes `multiFormula`.
- **Breeding.** `BreedingTerritoryFight` gains `placeholder`, true for the
  game's placeholder battle `BRuh`, which the territory tables leave out.
- **Item bonus texts keep XP in capitals**, as the game writes it.

Tests ran in the task worktree against 1.22 (its facts re-extracted there),
on the files the change touches and the tests importing them; builds other
than 1.22 are not in that worktree and their tests skip.
