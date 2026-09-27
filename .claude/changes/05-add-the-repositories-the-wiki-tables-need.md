---
task: 5
bump: minor
format: true
renderer: false
---
- **34 new repositories, from lists the wiki's hand-written tables are typed
  from.** World 3: flag requirements (96), cog boost areas (11), worship waves
  (240). Account: character slots (38), obol slots (45), random event rewards (7),
  VIP books (7), Tome bonuses (6), Bonus Ballot bonuses (35), Multi Meritocracy
  bonuses (28), event shop upgrades (56). Dungeons: rooms (42), jobs (18).
  Worlds 5-6: gaming mutations (9), gaming imports (9), palette tips (8),
  land-rank upgrades (20), stickers (7 of 12 slots), sneaking floors (12), ninja
  twins (12), summoning battles (128, the Gambit challenges included). World 7:
  Minehead opponents (32), Tome epilogue bonuses (10), Coral Reef fish (4 of 10),
  Coral Kid upgrades (6), Dancing Coral (9), Clamworks upgrades (9) and
  promotions (9), Posty Notes (14), research shapes (10), Bubba's gifts (6) and
  bonuses (7), and Orion's (6) and Poppy's (7) own bonuses. Counts are rows on
  1.22.
- **Every class's family bonus and account bonus was on the next class.**
  `GameClassRepo` read `ClassNames` one ahead of the three class tables; the game
  indexes all four alike (`ClassNames[7]` is `WARRIOR`, `ClassFamilyBonuses[7]` is
  Warrior's `+{_TOTAL_STR`). All 28 keyed classes change value, the keyed view
  loses the `MINING` row the offset had produced, and each class gains
  `familyBonusOrder` from `ClassFamilyBonusDISPorder`.
- **Orion's and Poppy's upgrades no longer carry a `bonus`.** `Owlz` column 4 is
  each shop's own side-panel bonus (rows 1-6 and 10-16), not the upgrade in the
  same row; it is published as `OrionBonusRepo` and `PoppyBonusRepo`.
- **The pet arena no longer fields an enemy the game never draws.** Wave 2's
  `Mob3` is dropped: the arena skips any id beginning `Mob`. Column 20 of each
  wave is published as `x1`.
- New fields: the Liquid Shop's cost growth on `BubbleRepo` (`costGrowth`, 18
  rows), world-map label positions on `MapPortalsRepo` (`worldMapLabelX`/`Y`, 142
  of 327 maps), vial level thresholds (14), and row models for forge upgrades,
  Pen Pals, Massive Troll's lines, Sneak Mastery and the Bog Log guesses.
- 21 new text fields are classified in `bonus_fields.toml` (19 as effects, the
  dungeon jobs and rooms as requirements), and 13 questions are added to the
  developer's list.

`format` measured: 1.22 exported with `main`'s code and with this branch's, with
`--no-typescript`, keys compared. 68 files are new (34 repositories, list and
keyed views), and 12 existing files change shape: `GameClassRepo`,
`MapPortalsRepo`, `BubbleRepo` and `InfiniteTerritoryRepo` gain fields, and
`OrionUpgradeRepo` and `PoppyUpgradeRepo` lose `bonus`.
