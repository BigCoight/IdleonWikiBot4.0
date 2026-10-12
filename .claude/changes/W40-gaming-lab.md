---
task: W40
bump: minor
format: true
renderer: false
---
- **Every rule that reads a game row is a stat**, not only those reading two
  or more: 687 on 1.22 instead of 468. Named stats added: Gaming Speed, Gaming
  Evolution Chance, King Rat Crown Chance, King Tokens, Glimbo Trade Cost.
- **A save slot that is an upgrade's level is a bonus source**
  (`bonus_terms.toml` `save =`): Gaming's Fertilizer upgrades (`Gaming[1..3]`)
  and the Mutate upgrade (`Gaming[7]`).
- **New repository `GamingShopUpgradeRepo`** (Worlds/5): Gaming's nine imports,
  the Autumn Squirrel's and King Rat's three upgrades each, the Mutate upgrade,
  the Bog Log's multiplier, the snail's chances and multiplier, and a Royale
  plant's crown chance. Each is a formula of its level, run from the game's own
  `GamingStatType` branch. New facts `gaming_shop_rules`, `gaming_shop_texts`
  and `gaming_crowns`; new repository `GamingCrownFacts`.
- **`repos.rule_text.level_formula`** writes a stored rule as a formula of one
  level in the calculator's language. A choice on the rule's inputs is taken,
  and one on the level becomes `ifless` or `ifequal`.
- **Every bonus–stat pair is tagged with how it stacks** (`StatBonusGrant.stacks`,
  `group`, `divides`), read from its place in the stat's formula
  (`core/bonuses/stacking.py`). The tags are added, percent, percent group,
  multiplier, multiplier group, cap, floor, power, gate, or unclassified.
  `Module:Bonuses/data.json` carries them per stat (`stacks`), and each
  levelled bonus's growth (`growth`: Linear, Stepped, Diminishing, Accelerating
  or Flat), mapped from the kind of its curve.
- **Caverns monument rewards** carry `stacks`: "Additive" or "Multiplicative"
  and the stat each feeds, read from that stat's formula. A factor kept in a
  local and summed again with other terms joins that group. A term with no
  nameable row keeps its stacking (`StatBonusTerm.stacks`).
- **Item uses**: Glimbo's 22 trades are uses of the items they take
  (`UseKind.Glimbo`).
- **Bonus lists**: companion bonuses are named Pets and drawn with the pet's
  Idle sprite; Winner Bonus texts lose the game's `<` mark; `₣` is written
  Bits; cavern buildings use their schematic picture; bubbles use their
  bubble's picture and Arcade bonuses the Arcade ball. A picture pattern can
  map a field's value to a word (`words`) and take a number plus one.
- **Gaming data page**: new tables `imports`, `acornShop`, `kingRat`,
  `crownOdds`, `crownGrid` and `crownRules`. `snails` gains each level's bits
  multiplier and base chances, and `bogLog` the bits multiplier per round.
- Tests ran in the worktree against the main checkout's 1.22 extract, with the
  three new facts read from the 1.22 bundle. Run
  `extract --version 1.22 --facts-only` on the main checkout after merging.
  The touched test files pass; the whole suite was not run.
