---
task: 10
bump: minor
format: true
renderer: false
---
- **A derived table runs the game's own rule.** The facts pass stores the
  expression each rule returns (`_customblocks`), and `core/logic/run_rule.py`
  runs it with the table's step and every other term bound by a name the
  minifier cannot change (`Companions(162)`, `Dream[11]`,
  `server.DivCostAfter3`). A patch that changes a rule changes the stored
  text, and the table follows. A term nobody binds is refused, not read as 0.
- **21 formula repositories**: `AlchemyLiquidShopCostRepo`,
  `ArcadeBonusCostRepo`, `ArcaneCrystalStepRepo`, `BreedingShinyLevelRepo`,
  `BreedingHeartRepo`, `BreedingEggRarityRepo`, `CookingKitchenRepo`,
  `CookingMealLevelCostRepo`, `DivinityOfferingCostRepo` (the server's
  `DivCostAfter3` through `ServerVarRepo`), `DropCountRepo`,
  `DungeonPartyDropRepo`, `EquinoxBarRepo`, `FamilyBonusBreakpointRepo`,
  `GamingSeashellRankRepo`, `GiantMonsterChanceRepo`, `KillroyPrimeRepo`,
  `PostOfficeStreakRepo`, `RefinerySaltRankRepo`, `SailingChestTierRepo`,
  `SailingShipFrameRepo`, `SailingSlotCostRepo`.
- **13 repositories of values the game writes in its code**:
  `GamingSnailRankRepo` (56 names, `_GenINFO[132]` proved by counting the
  screen's pushes), `IslandExpeditionRepo`, `ShimmerChallengeRepo`,
  `MinigameUpgradeRepo`, `FrogPartRepo`, `FrogCauldronStageRepo`,
  `FrogChopSummonRepo`, `CompanionFoodRepo`, `GallerySlotGradeRepo`,
  `NametagDepositRepo`, `MsaBonusRepo`, `MasterClassTaskRepo`,
  `ObolRuleRepo`. `BreedingInfiniteTerritoryRepo` gains `hpByCycle`, the
  arena's own health rule summed per wave.
- **The event shop's editions are kept with each capture**
  (`archive/<hash>/event_shop.json`): `archive capture` and `update` write the
  record for a new build, and `archive event-shop` wrote it once for the 53
  captures before. `EventShopHistoryRepo` has one row per upgrade index with
  every edition that sold it, at that build's name and price: 8 editions to
  1.22, 88 sales, 56 upgrades.
- Blocked, reported in `context/state/hand-written-tables-plan.md`: cog names
  and roll odds, and obol rerolling. Four questions are added to the developer
  list.
- 1.22 export: 298 -> 333 repositories; 57 -> 57 problems, the same lines. The
  facts pass holds 72 facts and runs in 199.7 s on 1.22, against 209.7 s for
  `main`'s 44: `read_facts` finds the bundle's definitions once per pass.

`format` measured by exporting 1.22 with `main`'s code (at `4f8a8ace`) and the
branch's, each on its own code's facts: 70 files added (35 repositories, each
in `repo/` and `list/`), none removed, and `BreedingInfiniteTerritoryRepo`
changed in both, `hpByCycle` added to every row. `renderer` measured by
deciphering 1.22 with both: `_rules.json` and every page byte-identical.
