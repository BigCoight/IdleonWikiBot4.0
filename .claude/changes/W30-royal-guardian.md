---
task: W30
bump: minor
format: true
renderer: false
---
- **Royal Statues.** `RoyalStatueRepo` gains each statue's name, read off the
  picture the statue screen draws it as (`overrides/names/royal_statue_names.toml`),
  whether the game has written it (`placeholder`), the item and chance of a
  restore and of an enchant, and the enchant chance's rule by level.
- **Statue Flairs.** `StatueRepo` gains `flairMarble`, the marble a statue's
  flair costs (builds 1.20 on). `StatueFlairRepo` gives each statue's flair: its
  marble, the cost and statue EXP multiplier of each tier, the Royal Armory
  upgrade that unlocks flairs, and whether the marble can be got.
- **Orblet Shop.** `OrbletMarketPriceRepo` gives every level's price from the
  game's rule; `OrbletGlorificationRepo` says what buying Glorification takes
  (32 Orblets every time, though the shop shows 25 before the first), its chance
  to glorify an outpost and the three texts the shop shows in its place.
- **Outposts and Command Rank.** `RoyalOutpostRepo` lists every map the game
  lets an outpost be built on, the kills that clear it, its world, and whether
  the kingdom reaches that world (only through Kingdom Expansions the Royal
  Armory sells: Worlds 1 to 4 on 1.22). `OutpostCommandRankRepo` gives the unit
  each Command Rank adds, in the order the Armory's panel names.
- **Birthday Card.** `BirthdayCardRepo`: a 1 in 75 Birthday Hat recipe, else a
  Spore Cap.
- **Throwy Darts.** `DartsWindRepo` (the wind's speeds and directions by scoring
  hits), `DartsRingRepo` (each ring's points and when it stops scoring: the
  second ring after the 26th hit) and `DartsStreakRepo` (bullseye streak
  rewards).
- **Wiki data pages.** New `Module:RoyalGuardian/data.json` and
  `Module:BirthdayCard/data.json`; `Module:Minigames/data.json` gains `dartsPlay`;
  `Module:RoyalArmory/data.json` gains `commandRanks` on the Command Rank
  upgrade; the Royal Statues screen's x glyph is added to the glyph rules.
- **Rules.** The rule runner reads JavaScript's `hasOwnProperty` key test on a
  bound map, and `Math.cos` and `Math.sin`. `fillername` is a listed placeholder
  name.
- **Report.** `reports/killroy-multiplier.md`: Killroy's Skull Shop offers 16 and
  17 show a multiplier that the game applies as a percentage, with the values at
  10, 100 and 500 purchases and every reader's place in the code.

Tests ran in the worktree against its own 1.22 sections (facts regenerated with
this change): the test files for the touched modules and every file importing
them. Skipped: the builds not extracted in the worktree (1.20a, 1.20d, 1.21)
and the real-corpus checks.
