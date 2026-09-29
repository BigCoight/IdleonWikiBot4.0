---
task: W6
bump: minor
format: true
renderer: false
---
- **The wiki's hand-written tables are drawn from the game's data.** 46 articles
  and Wind Walker/Enemies Drops call a Lua module over a bot-written
  `Module:*/data.json` page instead of holding their numbers as wikitext; the
  wiki's own remarks live on each subject's notes page.
- **18 new repositories**, each from a code fact or a section:
  `AlchemyRulesRepo`, `AlchemyShopRewardRepo`, `AlchemyLevelUpGiftRepo`
  (Worlds/2); `JadeEmporiumOrderRepo`, `SneakingMasteryLootRepo`,
  `SneakingMasteryScalingRepo`, `SneakingRulesRepo`, `SummoningStoneRepo`
  (Worlds/6); `BubbaFillsRepo`, `ClamworksClassExpRepo`, `CoralRulesRepo`,
  `MegaRewardRepo`, `MineheadRulesRepo`, `OrionFillsRepo`,
  `ZenithMarketCostRepo` (Worlds/7); `TempestDropsRepo`, `TesseractRulesRepo`,
  `WindwalkerRulesRepo` (Misc).
- **Six existing repositories now read code facts**, each gaining keys:
  `FarmingLandRankUpgradeRepo` (`curveHalf`, `curveMost`), `OrionBonusRepo`
  (`amount`), `PoppyBonusRepo` (`amount`), `ResearchPostyNoteRepo`
  (`researchLevel`), `SummoningUpgradeRepo` (`discount`) and
  `VaultUpgradeRepo` (`costMultiplier`, `everyLevels`, `extraLevels`,
  `mastery`).
- **Other keys changed:** `BreedingArenaBonusRepo` gains `round`,
  `LegendTalentRepo` gains `position`, and `SailingIslandRepo`'s row
  `Island 16` is keyed `The Maw`. `CompanionRepo` keeps the later of the two
  `slimeB` rows, Glunko The Massive, where it kept the earlier.
- **A Summoning stone fields as many fights as the game gives it.** The
  `summoning_stones` code fact reads each stone's own count of fights: stone 0
  fields 9, and stone 7 fields 18 (`W7sumfightsunlocked`) of the 24 monsters
  `DeathNoteMobs[6]` lists. Stone 7's fights 16 and 17 name `w7b11` and
  `w7b12`, which `SummonEnemies` has no opponent for; those two stay reported,
  and are on the developer's question list. 1.22 exports 57 problems, against
  61 before.
- **Two repositories renamed for their game system** before any capture
  exported them, so `renamed.toml` carries neither (TypeScript interfaces
  follow):
  `ShopRewardRepo.json` -> `AlchemyShopRewardRepo.json` and
  `LevelUpGiftRepo.json` -> `AlchemyLevelUpGiftRepo.json`, under `list/` and
  `repo/` `Worlds/2`; models `ShopReward` -> `AlchemyShopReward`, `ShopStep` ->
  `AlchemyShopStep`, `LevelUpGift` -> `AlchemyLevelUpGift`, `GiftBand` ->
  `AlchemyGiftBand`.

`format` was measured: build 1.22 exported with 65325f1^1 (0a6f5b4) and with
this branch, into two empty folders over the same sections, JSON only. The new
side has 36 files the old one lacks (the 18 repositories, under `list/` and
`repo/`), no file the old one has is missing, and 17 files differ in keys, all
additions but `SailingIslandRepo`'s re-keyed row. `renderer` was measured the
same way: `logic --version 1.22 --markdown` with each code into empty folders,
`_rules.json` compared as text: identical (1,250,343 bytes), as is every page
written.

Tests ran in the wt-W6 worktree, which holds build 1.22, touched files only:
test_summoning_stones, test_alchemy_rules, test_wiki_alchemy, test_renamed and
test_export_differences, 38 passed and 1 skipped (test_export_differences.py:179,
which needs an idleon-efficiency checkout and a 1.20d TypeScript export). The
full suite was not run for this follow-up.
