# Parent repositories -- measurements

Task 9. Build 1.22 (bundle `49a106e5ea60`), `main` at `b6eb0d9`. 2026-09-29;
re-measured after merging `main` at `f45bc4cd` (W3, W5, W14), 2026-09-30.
The maintainer approved the whole proposal, with one change: a parent is added
beside the repositories it joins and none is removed. What was built is listed
under *Built*; the entry-by-entry verdicts are as built.

## Counts

| | Count |
| --- | ---: |
| Our repositories (registered, concrete) | 271 |
| The fork's repository files (`IdleonWikiBot3.0-work-20260904/repositories/`, `__init__` excluded) | 189 |
| The fork's repositories that join two or more sources, or two or more entries of one section | 56 |
| Of those, joined the same way in ours already | 39 |
| Of those, split or missing in ours, where the code proves the join (proposed below) | 6 |
| Of those, whose pairing the game's code contradicts | 5 |
| Of those, reading data ours does not read at all (new extraction, not a merge) | 4 |
| Of those, joining interface data only, or tables with no shared index | 2 |

## Re-taken reports, 1.22

Both reports were last measured on 1.20c.

| Report | 1.20c | 1.22 |
| --- | ---: | ---: |
| `unread-sections.md`: tables read / shipped | 174 / 310 | 189 / 311 |
| `unread-sections.md`: tables nothing reads | 136 | 122 |
| `unknown-indexes.md`: section indexes referenced anywhere | -- | 510 (124 by a rule, 386 by function only) |
| `unknown-indexes.md`: indexes a 3.0 repository reads, still unidentified | -- | 55 of 83 |

The index-atlas run merged five rule-named entries into
`overrides/names/section_indexes/`. Two are kept: `NinjaInfo[38]`
(`VotingBonusz`) and `RiftStuff[2]` (`WormholeMob`). Three name a world group
after a rule reading one of its rows -- `TaskShopDesc[0]`, `TaskShopDesc[2]`,
`DeathNoteMobs[3]` -- and were reverted by path; brief
`index-atlas-names-world-groups-after-a-rule.md`.

## The export, `main` against this branch (1.22)

| | Count |
| --- | ---: |
| Export files, `main` / branch | 1,191 / 1,284 |
| Identical | 1,108 |
| Only on the branch (JSON of the 23 new repositories, their lists and TypeScript) | 93 |
| Only on `main` | 0 |
| Changed | 83 (22 repositories' JSON, with their lists and TypeScript) |

Every changed repository file only gains: new keys on existing rows (21
files), ten newly named `RandoListRepo` entries, and 16 grants on seven
`StatBonusRepo` bonuses from the 13 newly classified text fields. No value on
`main` changes and no key disappears.

Rendered logic, 1.22: 191 files either side; `ActionBlock.md`,
`Summoning2.md` and `_rules.json` differ, only by the two kept index names.

## How an entry's reader was measured

Every repository was built for 1.22 with each grab-bag section wrapped so that
each top-level index read was recorded against the repository being built.
Reads made through `RandoListRepo` / `RandoListo2Repo` (`elements`, `require`,
`at`) were traced to the repository that asked. Three readers are excluded as
evidence of a home, because they read every entry without giving any a meaning:
`RandoListRepo`, `RandoListo2Repo` (the named dumps) and `TextMarkReadoutRepo`
(scans every section for text marks). `LabBonusRepo` scans `NinjaInfo` by shape
and is counted only on the eight rows it keeps.

Where no repository reads an entry, the game's code was read at every literal
index (`\.<Section>\[<n>\]`) and at the computed ones (`HolesInfo[2+n]`,
`RANDOlist[68+s]`, `HolesInfo[56+t]`).

## The fork's parents, joins and metadata, mapped to ours

Every fork repository that reads two or more sources, or two or more entries of
one ragged section. Status: **same** -- ours joins the same data the same way;
**split** -- ours holds part, or holds it in several repositories, and a join
is proposed below; **absent** -- ours reads none of it, so it is new extraction
rather than a merge; **contradicted** -- the game's code pairs the entries
differently from the fork.

| Fork repository | Pattern | What it joins | Why, from the code | Ours | Status |
| --- | --- | --- | --- | --- | --- |
| `WorshipRepo` | parent over sections | `WorshipInfo` waves, `WorshipBASEinfos`, `WorshipNODESnETC`, per trial | all three indexed by `WorshipStuff("TrialType", CurrentMap)`, itself read from `WorshipMapType` | `WorshipTotemRepo` (`WorshipBASEinfos`, `WorshipMapType`), `WorshipWaveRepo` (`WorshipInfo`); `WorshipNODESnETC` unread | split |
| `JellyObstructionRepo` (built on `main` by W14, kept at the merge) | parent over one section's entries | `Research[45]`, `[46]`, `[47]` | `JellyOperation("RoG_BonusQTY", t)` returns `Research[47][t]` and fills the `{` of `Research[46][t]`; `Research[45][t]` is drawn as obstruction `t`'s name | none | split (proposed new) |
| `AchievementMetadataRepo` | metadata | `AchieveOrderingz`, `AchSteam2Reg`, `AchBallzBonuses` | each is keyed by achievement: display order per world tab, the Steam achievement's in-game index, the arcade-ball bonus an achievement grants (`AchieveStatus(AchBallzBonuses[i][0])` adds `[i][1]`) | `SteamAchievementRepo` (`AchSteam2Reg`); the other two unread | split |
| `DungItemRepo` | parent over sections | `DungItems`, `UnlockinRNGitems` | `UnlockinRNGitems[item]` is the achievement that unlocks dungeon item `item` ("Unlock this item by completing the '...' Achievement") | `DungeonItemRepo` (`DungItems` only) | split |
| `FountainUpgradeRepo` | parent over sections | `HoleFountUPG`, `HolesInfo[76]` | `Holes2("CanWeBUY_Marbleize", t, i)` is 0 when `t_i` is in `HolesInfo[76]` | `FountainUpgradeRepo` (`HoleFountUPG` only) | split |
| `FountainCurrencyRepo` | parent over sections | `HoleFountUPG`, `HolesInfo[29]` | `HolesInfo[29]` is a glyph string drawn with a font; the currency icons are characters | `FountainUpgradeRepo` | interface; not proposed |
| `MonumentRepo` | parent over one section's entries | `HolesInfo[30]`, `[31]`, `[32]`, `[37]` per monument | unlock hours, unlock texts, bonus texts and bonus values, all per monument | `MonumentUnlockRepo` (`[30]`, `[31]`, `[41]`), `MonumentRewardRepo` (`[32]`, `[37]`, `[41]`) | split |
| `QuestMetadataRepo` | metadata | `MainQuests`, `AccountWideQuests` | two quest tables; no shared row index | `MainQuestRepo`, `AccountWideQuestRepo`, both read by `NpcRepo` | same in effect; no merge proposed |
| `BubbaCharismaBonusRepo` | parent over one section's entries | `Spelunky[34]`, `[35]`, `[36]` | `Bubbastuff("CharismaBonus", n)` reads `Spelunky[37][n]` and fills `[35][n]`; `[36]` names the attribute. `[34]` (five entries) is `SmokeMeat_Multi`, not charisma | none | contradicted |
| `BubbaGiftRepo` | parent over one section's entries | `Spelunky[38]`, `[39]`, `[40]` | `GiftPassiveBonus` reads `[41]`; `[38]` is drawn with `[42]` by the selected megaflesh | `BubbaGiftRepo` (`[39]`, `[40]`, `[41]`) | contradicted; ours is right |
| `BubbaMegafleshRepo` | parent over one section's entries | `Spelunky[37]`, `[41]` | `[37]` is the charisma bonus and `[41]` the gift bonus; the megaflesh name and description are `[42]` and `[38]` | none | contradicted |
| `HoleJarRepo`, `HoleJarBonusRepo` | one section's entries | `HolesInfo[52]`, `[54]` | on 1.22 `[52]` is `MeasurementBonusTOTAL` and `[54]` the measurement descriptions; the jars are `[65]`-`[67]` | `JarTypeRepo` (`[65]`, `[66]`), `JarCollectibleRepo` (`[67]`) | contradicted on 1.22; ours reads the jar entries |
| `FriendBonusRepo` | pairs from code | friend-bonus labels and values in code | code literals | none | absent |
| `ShimmerBonusRepo`, `ShimmerChallengeRepo` | pairs from code | shimmer labels, divisors, challenges, thresholds in code | code literals | none | absent |
| `TournamentRaidRepo` | parent over sections | `TournyStuff`, `TournyRewards` | -- | both sections unread; `TournamentLevelUpRepo` and `TournamentShopItemRepo` read the server's tournament data | absent |
| `OrionMegafeatherRepo`, `PoppyMegafishRepo` | pairs from code | names and descriptions held as literals in the fork | -- | `MegaRewardRepo`, one repository over both, from the game's code | same (ours already one parent) |
| `DungPassivesRepo` | sections | `DungPassiveStats`, `DungPassiveStats2` | -- | `DungeonPassiveRepo` | same |
| `SubTableRepo` | sections | `DropTables`, `MonsterDrops` | -- | `DropTableSourceRepo` (through `DropTableRepo`, `MonsterDropRepo`) | same |
| `CardDropChanceRepo` | sections | monster drops, fishing pools, dungeon monsters | -- | `CardDropChanceRepo` | same |
| `RecipeRepo` | sections | three anvil tables | -- | `AnvilRecipeRepo` | same |
| `VendorRepo` | sections | three shop tables | -- | `VendorRepo` | same |
| `ColosseumRepo` | sections | colosseum info and waves | -- | `ColosseumRepo` | same |
| `MapNameRepo` | sections | internal and display map names | -- | `MapNameRepo` | same |
| `StarSignsRepo` | sections | `StarSigns`, `SSignInfoUI` | -- | `StarSignRepo` | same |
| `TomeRepo` | sections | `Tome`, `NinjaInfo[32]` | -- | `TomeLineRepo` | same |
| `AlchemyVialRepo` | sections | three vial tables | -- | `AlchemyVialRepo` (four) | same |
| `LabBonusRepo` | sections | `LabMainBonus`, `NinjaInfo` lab rows | -- | `LabBonusRepo` | same |
| `IslandInfoRepo` | sections | `IslandInfo`, `IslandInfobox` | -- | `SailingIslandRepo` (plus `SailingMapPaths`) | same |
| `CosmoUpgradeRepo` | sections | `CosmoUpgrades`, `HolesInfo[56..58]` | -- | `CosmoUpgradeRepo` | same |
| `HoleBuildingRepo` | sections | `HolesBuildings`, `HolesInfo[40]` | -- | `HoleBuildingRepo` | same |
| `ButtonTaskRepo`, `JellyOperatorUpgradeRepo`, `RoyalArmoryUpgradeRepo`, `SushiStationUpgradeRepo` | sections | an upgrade table and its buying order in `Research` | -- | `ButtonTaskRepo`, `JellyUpgradeRepo`, `ArmoryUpgradeRepo`, `SushiStationUpgradeRepo` | same |
| `SushiRepo` | one section's entries | `Research[30]`, `[33]`-`[37]` | -- | `SushiRepo` | same |
| `MineheadOpponentRepo` | one section's entries | `Research[10]`, `[11]`, `[15]`, `[16]`, `[19]`, `[20]` | -- | `MineheadOpponentRepo` | same |
| `BigFishBonusRepo`, `ClamworksBonusRepo`, `DancingCoralBonusRepo`, `TomeEpilogueBonusRepo`, `TunnelRepo` | one section's entries | `Spelunky` entries | -- | `BigFishBonusRepo`, `ClamworksUpgradeRepo`, `DancingCoralUpgradeRepo`, `TomeEpilogueBonusRepo`, `SpelunkingTunnelRepo` | same |
| `AmplifierStoneRepo`, `BellImprovementRepo`, `CourtCaseRepo`, `HarpStringsRepo`, `MeasurementRepo`, `StudyRepo`, `SedimentRepo`, `GambitBonusRepo` | one section's entries | `HolesInfo` entries | -- | `DenAmplifierRepo`, `BellMethodRepo`, `JusticeCaseRepo`, `HarpStringRepo`, `HoleMeasurementRepo`, `BolaiaStudyRepo`, `WellSedimentRepo`, `GambitBonusRepo` | same |
| `NpcRepo`, `NpcHeadRepo`, `NPCNoteRepo` | sections | `Quests`, `Quests2` (one table in two modules) | -- | `NpcRepo` (`scripts.DialogueDefinitions`, `...2`) | same |
| `TalentTreeRepo` | sections | four talent tables | -- | `TalentTreeRepo` over `TalentRepo` | same |
| `JellyOperator.py`, `Minehead.py`, `Spelunking.py` | registration lists | -- | groups repositories for the fork's hand-kept list; no export effect | ours discovers repositories; `repos/world7/spelunking/` is already a package | no counterpart needed |

## Our own audit

### Joins the data proves, not in the fork

| Ours | What joins | Why, from the code |
| --- | --- | --- |
| `CoralKidUpgradeRepo` (6 rows: index, description) + `CoralRulesRepo.kidBonuses`, `kidLevelGrowth`, `kidUnlockLevels` (6 each) | each kid upgrade's bonus curve, level growth and unlock level onto its row | the code fact is per kid upgrade, in the same order |
| `OrionUpgradeRepo` (9 rows) + `OrionFillsRepo.perLevel` (9) | each upgrade's `}` per level onto its row | `perLevel[t]` fills upgrade `t`'s text |
| `BubbaUpgradeRepo` (28 rows) + `BubbaFillsRepo.discounts` (`[4, 18, 26]`) | a `discount` flag on those three rows | the screen shows those upgrades' `$` as a discount |

### W6's one-row code-fact repositories

`AlchemyRulesRepo`, `CoralRulesRepo`, `MineheadRulesRepo`, `SneakingRulesRepo`,
`TesseractRulesRepo`, `WindwalkerRulesRepo`, `ZenithMarketCostRepo`,
`BubbaFillsRepo`, `OrionFillsRepo`: one row each, a system's constants. They are
where a system's loose section entries would also go (a metadata row), and
`BubbaFillsRepo` / `OrionFillsRepo` are partly per-upgrade (above).

## Built

| Kind | What | Count |
| --- | --- | ---: |
| Parent beside its children | `WorshipTrialRepo` (totem, 30 waves, path, name), `MonumentRepo` (unlocks, rewards) | 2 |
| Table keyed by an entity, onto its rows | `AchievementRepo` (`steamIndex`, `arcadeBallBonus`, `displayOrder`), `DungeonItemRepo.unlockAchievement`, `FountainUpgradeRepo.canMarbleize` | 3 repositories |
| Code fact onto the rows it describes | `OrionUpgradeRepo.fillPerLevel`, `CoralKidUpgradeRepo` (`costGrowth`, `bonus`, `unlockLevel`), `BubbaUpgradeRepo.discount` | 3 repositories |
| New repository over entries read in step | `RoyalStatueRepo`, `ResearchMagnifierRepo`, `MineheadGlimboTradeRepo`, `BubbaCharismaRepo`, `BubbaMegafleshRepo`, `SpelunkingToolRepo`, `SummoningWinBonusRepo`, `SummoningEndlessRoundRepo`, `FarmingCropScientistRepo`, `ItemCouponRepo` (`JellyObstructionRepo` was built here too, and replaced at the merge by W14's, which reads the same entries) | 10 |
| Loose entry onto an existing repository's rows | keychain tier, boss health bar, talent library book and dungeon use, building requirement base and unbuilt text, breed-chance divisor, gemstone bonus text, World 4 task targets, respawn-merit monsters, GemP19's obol pool | 10 repositories |
| New one-row metadata repository | `WorshipRulesRepo`, `ConstructionRulesRepo`, `RefineryRulesRepo`, `CookingRulesRepo`, `DungeonRulesRepo`, `RandomEventRulesRepo`, `CompassRulesRepo`, `HoleRulesRepo`, `JadeEmporiumRulesRepo`, `SlabRulesRepo`, `SpelunkingRulesRepo` | 11 |
| Existing metadata row gains entries | `MineheadRulesRepo.boardSizes`, `BubbaFillsRepo.smokeMeatMultipliers`, `TesseractRulesRepo.mapsWithoutArcaneEnergy` | 3 |

Repositories: `main` 275, this branch 298 (+23: 2 parents, 10 repositories over
entries read in step, 11 metadata rows); none removed or renamed.

**Reclassified while building, because the code said otherwise than the
proposal:** `RANDOlist[2]`, `[3]` are a one-time save migration, not retired
recipes (engine); `[66]`, `[67]` list classes and skills a screen skips, released
classes included, not unreleased classes (interface); `[48]` is picture ids
(interface); `[76]` and `Research[50]` have columns the code does not settle,
and `RandoListo2[8..10]` a system the bundle does not name (developer list);
`Research[26]`, `[29]` belong to Glimbo's trades, not to the vault
(`VaultUpgMaxLV` raises the vault upgrade by the trades made).

**Not built:** `RANDOlist[98]`, the premium hats listed on World 6 maps' drops;
brief `sneaking-hats-dropped-by-world-6-monsters.md`.

## The grab-bag sections, entry by entry (1.22)

Verdicts: **read** -- a repository read the entry before this task;
**home** -- the entry is joined onto the system named, where the table says;
**ui** -- interface layout (positions, sprite frames, glyph strings, screen
lists), system named where the code shows it; **engine** -- engine plumbing, a
save migration or test data; **core** -- read by code outside `repos/`;
**dev** -- the code never reads the entry, or reads it without settling what it
is: on the developer list (`overrides/tables/written_questions.toml`).

| section | entries | read before | given a home | interface | engine | core | developer list |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `RANDOlist` | 115 | 31 | 38 | 23 | 14 | 1 | 8 |
| `HolesInfo` | 77 | 35 | 6 | 19 | 0 | 0 | 17 |
| `Research` | 52 | 26 | 13 | 11 | 0 | 0 | 2 |

After the merge of `main`, W14's `JellyCellRepo` reads `Research[49]` (counted
interface above) and W14's text answers `Research[50]` (counted on the
developer list above): a slot region's start, width and height on the grid 18
wide. Its question is withdrawn; nothing exports `[50]` yet.
| `NinjaInfo` | 42 | 35 | 3 | 2 | 0 | 0 | 2 |
| `Spelunky` | 43 | 27 | 12 | 3 | 0 | 0 | 1 |
| `RandoListo2` | 15 | 12 | 0 | 0 | 0 | 0 | 3 |
| `SummonEnemies` | 15 | 9 | 5 | 0 | 1 | 0 | 0 |
| `CogMatrices` | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| `SkillDescriptions` | 24 | 24 | 0 | 0 | 0 | 0 | 0 |
| `PetStats` | 9 | 9 | 0 | 0 | 0 | 0 | 0 |

### `RANDOlist` -- 115 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | home | Tasks (merit shop) | TaskShopUpgradeRepo.monsters (rows 0:1, 1:1, 2:1) | code: MonsterRespawnTimeReset divides RespawnTime of listed monsters by the merit's bonus |
| 1 | home | Tasks (merit shop) | TaskShopUpgradeRepo.monsters (rows 0:1, 1:1, 2:1) | code: MonsterRespawnTimeReset divides RespawnTime of listed monsters by the merit's bonus |
| 2 | engine | Smithing (anvil) | -- | code: a one-time save migration (DoOnceREAL 4.1) sets those recipes' craft status to -1 |
| 3 | engine | Smithing (anvil) | -- | code: a one-time save migration (DoOnceREAL 4.1) sets those recipes' craft status to -1 |
| 4 | engine | Items | -- | code: the stat keys an equipment ItemMap is built with |
| 5 | engine | -- | -- | code: ArbitraryCode chat test |
| 6 | ui | Trapping | -- | code: sprite frame of a placed trap |
| 7 | ui | Trapping | -- | code: a trap screen heading, indexed by the screen's tab |
| 8 | ui | not shown | -- | code: 25 mouse-hit positions |
| 9 | home | Worship | WorshipRulesRepo.prayerSlotLevels (999/9999 read as none) | code: 'Reach Lv X on a Wizard to activate more' |
| 10 | home | Worship | WorshipTrialRepo.name | code: 'Reach Wave N at the <name> Worship Totem' |
| 11 | home | Construction (cogs) | ConstructionRulesRepo.cogShelfLevels | code: cog Lv0[8] compared per shelf of three slots from 96 |
| 12 | home | Construction (cogs) | ConstructionRulesRepo.cogBuildBases | rule WorkbenchStuff.CogBuildReq |
| 13 | home | Construction | ConstructionBuildingRepo.buildRequirementBase | rule WorkbenchStuff.TowerBuildReq |
| 14 | home | Construction | ConstructionBuildingRepo.unbuiltDescription | code: drawn while the building's level is 0 |
| 15 | home | Tasks (merit shop) | TaskShopUpgradeRepo.monsters (rows 0:1, 1:1, 2:1) | code: MonsterRespawnTimeReset divides RespawnTime of listed monsters by the merit's bonus |
| 16 | home | Talent library | TalentRepo.libraryBook | code: 'This Book is not Available' for listed ids |
| 17 | home | The Slab | SlabRulesRepo.ignoredItems | code: Cards[1] loop skips them |
| 18 | home | Refinery | RefineryRulesRepo.powerCaps | rule Refinery.PowerCAP |
| 19 | read | NpcHeadRepo | | |
| 20 | read | NpcHeadRepo | | |
| 21 | read | NpcHeadRepo | | |
| 22 | dev | Obols | -- | code: an obol roll table (obol, threshold pairs); the source that rolls it is not shown |
| 23 | dev | Obols | -- | code: an obol roll table (obol, threshold pairs); the source that rolls it is not shown |
| 24 | engine | -- | -- | code: numbers 0-60 tested against another player's info |
| 25 | ui | Storage | -- | code: key and NPC-token icons of the currency tab |
| 26 | ui | Storage | -- | code: key and NPC-token icons of the currency tab |
| 27 | ui | Dungeons | -- | code: screen positions |
| 28 | engine | Dungeons | -- | code: items used whole on click |
| 29 | home | Dungeons | DungeonRulesRepo.creditsPerRank | code: rank progress drawn against it |
| 30 | ui | Dungeons | -- | code: screen positions |
| 31 | engine | -- | -- | code: letters a-z for MiscText keys |
| 32 | engine | Dungeons | -- | code: boss movement, gap order, spawn counting |
| 33 | engine | Dungeons | -- | code: boss movement, gap order, spawn counting |
| 34 | ui | Arcade | -- | code: light and spinner positions |
| 35 | ui | Arcade | -- | code: light and spinner positions |
| 36 | engine | Dungeons | -- | code: boss movement, gap order, spawn counting |
| 37 | home | Dungeons | DungeonRulesRepo.equipmentFamilies | code: the weapon family chosen by class type, then the armour families |
| 38 | engine | -- | -- | code: attacks other players see |
| 39 | dev | Dungeons | -- | never read by the code |
| 40 | home | Items (coupons) | ItemCouponRepo | code: ItemsCoupon1 / ItemsCoupon2 give a random pair of [40] / [41] |
| 41 | home | Items (coupons) | ItemCouponRepo | code: ItemsCoupon1 / ItemsCoupon2 give a random pair of [40] / [41] |
| 42 | read | ForgeUpgradeRepo | | |
| 43 | home | Dungeons | TalentRepo.usableInDungeons | code: attacks outside the list greyed out in a dungeon |
| 44 | home | Dungeons (Flurbo) | DungeonRulesRepo.bookTalents | code: Flurbo book n gated on talent [44][n-5] at level 60+10(n-4) |
| 45 | home | Dungeons (keychains) | DungeonKeychainBonusRepo.tier | code: keychainn draws tier N's bonuses from list N |
| 46 | home | Dungeons (keychains) | DungeonKeychainBonusRepo.tier | code: keychainn draws tier N's bonuses from list N |
| 47 | home | Dungeons (keychains) | DungeonKeychainBonusRepo.tier | code: keychainn draws tier N's bonuses from list N |
| 48 | ui | Arcade | -- | code: reward picture ids, PaRew<id>.png |
| 49 | home | Cooking | CookingRulesRepo.spiceRecipeNumbers | rule CookingR.PossibleRecipes2 |
| 50 | home | Cooking | CookingRulesRepo.newRecipeOdds | rule CookingR.CookingNewRecipeOdds |
| 51 | ui | -- | -- | code: exp bar image per exp type |
| 52 | dev | not shown | -- | never read by the code |
| 53 | read | BreedingArenaBonusRepo | | |
| 54 | home | Breeding | BreedingPetStatRepo.breedChanceDivisor | rule Breeding.BaseBreedChance at PetStats column 5 |
| 55 | read | BreedingPetRepo | | |
| 56 | dev | not shown | -- | never read by the code |
| 57 | read | TalentLibraryVipRepo | | |
| 58 | read | NpcHeadRepo | | |
| 59 | read | PenPalsBonusRepo | | |
| 60 | ui | -- | -- | code: popup animation ids |
| 61 | core | release banner | core.store.stated_version | volatile; names the build's version |
| 62 | home | Tasks | TaskRepo.targets (Cracking Eggs; Dishin' Out Some Meals) | code: TaskProgress(3,2) and (3,1) compare against the list at the task's level |
| 63 | home | Tasks | TaskRepo.targets (Cracking Eggs; Dishin' Out Some Meals) | code: TaskProgress(3,2) and (3,1) compare against the list at the task's level |
| 64 | engine | -- | -- | code: ArbitraryCode test objects |
| 65 | home | Monsters | MonsterRepo.bossHpBar | code: monster type tested against the list |
| 66 | ui | Classes | -- | code: classes and skills a class screen skips; 67 overwrites 66 when the screen opens (released classes are in it) |
| 67 | ui | Classes | -- | code: classes and skills a class screen skips; 67 overwrites 66 when the screen opens (released classes are in it) |
| 68 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 69 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 70 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 71 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 72 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 73 | read | DialogueLineRepo | | |
| 74 | read | DialogueLineRepo | | |
| 75 | read | DialogueLineRepo | | |
| 76 | dev | Breeding | -- | code: a stored pet's gene tested against the list under the friendly effect; what the genes share is not settled |
| 77 | home | Items | ItemUseOutcomeRepo.itemPool (GemP19) | code: GemP19 gives a random entry of the list |
| 78 | ui | -- | -- | code: positions, icon order, glyph strings |
| 79 | read | NpcHeadRepo | | |
| 80 | read | NpcHeadRepo | | |
| 81 | read | RandomEventRewardRepo | | |
| 82 | read | RandomEventRewardRepo | | |
| 83 | read | RandomEventRewardRepo | | |
| 84 | read | RandomEventRewardRepo | | |
| 85 | read | RandomEventRewardRepo | | |
| 86 | read | RandomEventRewardRepo | | |
| 87 | engine | -- | -- | code: animation and layer names |
| 88 | ui | -- | -- | code: positions, icon order, glyph strings |
| 89 | ui | -- | -- | code: positions, icon order, glyph strings |
| 90 | read | BreedingPetRepo | | |
| 91 | read | BreedingPetRepo | | |
| 92 | read | BreedingPetRepo | | |
| 93 | engine | -- | -- | code: animation and layer names |
| 94 | ui | -- | -- | code: positions, icon order, glyph strings |
| 95 | ui | -- | -- | code: positions, icon order, glyph strings |
| 96 | ui | -- | -- | code: positions, icon order, glyph strings |
| 97 | dev | not shown | -- | never read by the code |
| 98 | home, not built | Monster drops | brief: sneaking-hats-dropped-by-world-6-monsters.md | code: AddLewtz lists EquipmentHats(90+e) on MonsterDrops of RANDOlist[98][e] |
| 99 | home | Random events | RandomEventRulesRepo.world<N>Maps | rule RandomEvent.MapOfEvent; RANDOlist[68+s] by world |
| 100 | ui | -- | -- | code: positions, icon order, glyph strings |
| 101 | read | SneakingMasteryRepo | | |
| 102 | home | Sneaking | SneakingItemRepo.bonus (NjGem<n>) | code: drawn with Ninja('GemstoneBonus', n), which reads NjGem<n> |
| 103 | home | The Slab | SlabRulesRepo.removedItems | code: removed from Cards[1] once on load |
| 104 | dev | not shown | -- | code: a kill sequence tracked in OptionsListAccount[336] beside achievement 239 |
| 105 | read | CompassUpgradeRepo | | |
| 106 | read | CompassUpgradeRepo | | |
| 107 | read | CompassUpgradeRepo | | |
| 108 | read | CompassUpgradeRepo | | |
| 109 | read | CompassUpgradeRepo | | |
| 110 | ui | -- | -- | code: positions, icon order, glyph strings |
| 111 | ui | -- | -- | code: positions, icon order, glyph strings |
| 112 | home | Compass | CompassRulesRepo.coinMonsters | code: CompassBonus(5) and monster type in the list |
| 113 | read | EquipmentSetRepo | | |
| 114 | read | NpcHeadRepo | | |

### `HolesInfo` -- 77 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | ui | Caverns | -- | code: positions and widths |
| 1 | ui | Caverns | -- | code: positions and widths |
| 2 | ui | Caverns | -- | code: positions and widths |
| 3 | ui | Caverns | -- | code: positions and widths |
| 4 | ui | Caverns | -- | code: positions and widths |
| 5 | dev | not shown | -- | never read by the code |
| 6 | dev | not shown | -- | never read by the code |
| 7 | dev | not shown | -- | never read by the code |
| 8 | dev | not shown | -- | never read by the code |
| 9 | dev | not shown | -- | never read by the code |
| 10 | dev | not shown | -- | never read by the code |
| 11 | dev | not shown | -- | never read by the code |
| 12 | dev | not shown | -- | never read by the code |
| 13 | dev | not shown | -- | never read by the code |
| 14 | dev | not shown | -- | never read by the code |
| 15 | dev | not shown | -- | never read by the code |
| 16 | dev | not shown | -- | never read by the code |
| 17 | dev | not shown | -- | never read by the code |
| 18 | dev | not shown | -- | never read by the code |
| 19 | dev | not shown | -- | never read by the code |
| 20 | home | Caverns (villagers) | HoleRulesRepo.villagerDescriptions | code: drawn per villager |
| 21 | read | WellSedimentRepo | | |
| 22 | ui | Caverns | -- | code: glyph strings |
| 23 | ui | Caverns | -- | code: positions and widths |
| 24 | home | Caverns | HoleRulesRepo.cavernTitles | code: cavern heading |
| 25 | home | Caverns (Motherlode) | HoleRulesRepo.motherlodeEfficiencies / Drops / Layers | code: indexed by the variant (rule MotherlodeEffBase) |
| 26 | home | Caverns (Motherlode) | HoleRulesRepo.motherlodeEfficiencies / Drops / Layers | code: indexed by the variant (rule MotherlodeEffBase) |
| 27 | home | Caverns (Motherlode) | HoleRulesRepo.motherlodeEfficiencies / Drops / Layers | code: indexed by the variant (rule MotherlodeEffBase) |
| 28 | read | DenAmplifierRepo | | |
| 29 | ui | Caverns | -- | code: glyph strings |
| 30 | read | MonumentUnlockRepo | | |
| 31 | read | MonumentUnlockRepo | | |
| 32 | read | MonumentRewardRepo | | |
| 33 | read | BraveryEnemyRepo | | |
| 34 | read | BraveryEnemyRepo | | |
| 35 | read | BraveryLineRepo | | |
| 36 | read | BraveryLineRepo | | |
| 37 | read | MonumentRewardRepo | | |
| 38 | ui | Caverns | -- | code: sprite frames, animation thresholds |
| 39 | ui | Caverns | -- | code: sprite frames, animation thresholds |
| 40 | read | HoleBuildingRepo | | |
| 41 | read | MonumentRewardRepo, MonumentUnlockRepo | | |
| 42 | read | BellMethodRepo | | |
| 43 | dev | not shown | -- | never read by the code |
| 44 | ui | Caverns | -- | code: glyph strings |
| 45 | read | HarpStringRepo | | |
| 46 | ui | Caverns | -- | code: glyph strings |
| 47 | read | HarpStringRepo | | |
| 48 | ui | Caverns | -- | code: positions and widths |
| 49 | ui | Caverns | -- | code: glyph strings |
| 50 | read | HoleMeasurementRepo | | |
| 51 | ui | Caverns | -- | code: glyph strings |
| 52 | read | HoleMeasurementRepo | | |
| 53 | read | HoleMeasurementRepo | | |
| 54 | read | HoleMeasurementRepo | | |
| 55 | read | HoleMeasurementRepo | | |
| 56 | read | CosmoUpgradeRepo | | |
| 57 | read | CosmoUpgradeRepo | | |
| 58 | read | CosmoUpgradeRepo | | |
| 59 | read | BellBonusRepo | | |
| 60 | read | BellMethodRepo | | |
| 61 | read | BellMethodRepo | | |
| 62 | read | JusticeCaseRepo | | |
| 63 | read | JusticeCaseRepo | | |
| 64 | ui | Caverns | -- | code: sprite frames, animation thresholds |
| 65 | read | JarTypeRepo | | |
| 66 | read | JarTypeRepo | | |
| 67 | read | JarCollectibleRepo | | |
| 68 | read | BolaiaStudyRepo | | |
| 69 | read | BolaiaStudyRepo | | |
| 70 | read | BolaiaStudyRepo | | |
| 71 | read | GambitBonusRepo | | |
| 72 | ui | Caverns | -- | code: a shuffled deck of 44 for a minigame screen |
| 73 | ui | Caverns | -- | code: a shuffled deck of 44 for a minigame screen |
| 74 | dev | not shown | -- | never read by the code |
| 75 | ui | Caverns | -- | code: glyph strings |
| 76 | home | Caverns (fountain) | FountainUpgradeRepo.canMarbleize | rule Holes2.CanWeBUY_Marbleize |

### `Research` -- 52 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | ResearchShapeRepo | | |
| 1 | read | ResearchShapeRepo | | |
| 2 | read | ResearchPostyNoteRepo | | |
| 3 | read | ResearchShapeRepo | | |
| 4 | read | ResearchShapeRepo | | |
| 5 | read | ResearchShapeRepo | | |
| 6 | read | ResearchPostyNoteRepo | | |
| 7 | home | Research | ResearchMagnifierRepo | code: both indexed by the placed tool's type |
| 8 | home | Research | ResearchMagnifierRepo | code: both indexed by the placed tool's type |
| 9 | home | Minehead | MineheadRulesRepo.boardSizes | rule Minehead.Tiles_RowCol, Minehead.TotalTiles |
| 10 | read | MineheadOpponentRepo | | |
| 11 | read | MineheadOpponentRepo | | |
| 12 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 13 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 14 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 15 | read | MineheadOpponentRepo | | |
| 16 | read | MineheadOpponentRepo | | |
| 17 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 18 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 19 | read | MineheadOpponentRepo | | |
| 20 | read | MineheadOpponentRepo | | |
| 21 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 22 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 23 | read | FarmingStickerRepo | | |
| 24 | read | FarmingStickerRepo | | |
| 25 | read | FarmingStickerRepo | | |
| 26 | home | Minehead (Glimbo) | MineheadGlimboTradeRepo.vaultUpgrade / vaultRaiseBoosted | rule Summoning.VaultUpgMaxLV raises vault upgrade [26][t] by Glimbo trades made of t |
| 27 | home | Minehead (Glimbo) | MineheadGlimboTradeRepo | rules Minehead.Glimbo_CanAfford, Minehead.Glimbo_Cost |
| 28 | home | Minehead (Glimbo) | MineheadGlimboTradeRepo | rules Minehead.Glimbo_CanAfford, Minehead.Glimbo_Cost |
| 29 | home | Minehead (Glimbo) | MineheadGlimboTradeRepo.vaultUpgrade / vaultRaiseBoosted | rule Summoning.VaultUpgMaxLV raises vault upgrade [26][t] by Glimbo trades made of t |
| 30 | read | SushiRepo | | |
| 31 | dev | not shown | -- | 'lol'; never read by the code |
| 32 | read | SushiStationUpgradeRepo | | |
| 33 | read | SushiRepo | | |
| 34 | read | SushiRepo | | |
| 35 | read | SushiRepo | | |
| 36 | read | SushiRepo | | |
| 37 | read | SushiRepo | | |
| 38 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 39 | read | ButtonTaskRepo | | |
| 40 | home | Royal Statues (Armory) | RoyalStatueRepo | rule RoyalG.StatueBon = [41][t] + [42][t] x (level-1), filling [40][t] |
| 41 | home | Royal Statues (Armory) | RoyalStatueRepo | rule RoyalG.StatueBon = [41][t] + [42][t] x (level-1), filling [40][t] |
| 42 | home | Royal Statues (Armory) | RoyalStatueRepo | rule RoyalG.StatueBon = [41][t] + [42][t] x (level-1), filling [40][t] |
| 43 | read | ArmoryUpgradeRepo | | |
| 44 | read | JellyUpgradeRepo | | |
| 45 | home | Jelly operation | JellyObstructionRepo (W14's, from the merge) | rule JellyOperation.RoG_BonusQTY(t) = [47][t] fills [46][t] |
| 46 | home | Jelly operation | JellyObstructionRepo (W14's, from the merge) | rule JellyOperation.RoG_BonusQTY(t) = [47][t] fills [46][t] |
| 47 | home | Jelly operation | JellyObstructionRepo (W14's, from the merge) | rule JellyOperation.RoG_BonusQTY(t) = [47][t] fills [46][t] |
| 48 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |
| 49 | read | JellyCellRepo (W14's, from the merge) | | |
| 50 | answered | Jelly operation | -- | W14: each slot region's start, width and height on the grid 18 wide (`SlotUnlocked`); not exported |
| 51 | ui | Minehead / Jelly | -- | code: portrait offsets, scales, colours, glyphs, slot positions |

### `NinjaInfo` -- 42 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | dev | not shown | -- | never read by the code |
| 1 | read | SneakingFloorRepo | | |
| 2 | read | SneakingFloorRepo | | |
| 3 | read | SneakingFloorRepo | | |
| 4 | ui | Sneaking | -- | code: sprite offsets per frame |
| 5 | ui | Sneaking | -- | code: sprite offsets per frame |
| 6 | read | SneakingTwinRepo | | |
| 7 | read | SneakingTwinRepo | | |
| 8 | read | SneakingTwinRepo | | |
| 9 | read | SneakingFloorRepo | | |
| 10 | read | SneakingFloorRepo | | |
| 11 | read | SneakingFloorRepo | | |
| 12 | read | SneakingFloorRepo | | |
| 13 | read | SneakingFloorRepo | | |
| 14 | read | SneakingFloorRepo | | |
| 15 | read | SneakingFloorRepo | | |
| 16 | read | SneakingFloorRepo | | |
| 17 | read | LabBonusRepo, SneakingFloorRepo | | |
| 18 | read | LabBonusRepo, SneakingFloorRepo | | |
| 19 | read | SneakingFloorRepo | | |
| 20 | read | LabBonusRepo, SneakingFloorRepo | | |
| 21 | read | LabBonusRepo, SneakingFloorRepo | | |
| 22 | read | SneakingFloorRepo | | |
| 23 | read | SneakingFloorRepo | | |
| 24 | read | JadeEmporiumOrderRepo | | |
| 25 | read | LabBonusRepo | | |
| 26 | read | LabBonusRepo | | |
| 27 | read | LabBonusRepo | | |
| 28 | read | LabBonusRepo | | |
| 29 | home | Jade Emporium | JadeEmporiumRulesRepo.goldenFoods (the two numbers per three asked) | code: Ninja('EmporiumBonus', 1) reads every third value |
| 30 | dev | not shown | -- | rule WorkbenchStuff.OverkillQTY tests a monster list; what it grants is not shown |
| 31 | home | Farming (crop scientist) | FarmingCropScientistRepo | code: filled with FarmingStuffs('CropSCbonus', s) |
| 32 | read | TomeLineRepo | | |
| 33 | read | TomeBonusRepo | | |
| 34 | read | FarmingLandRankUpgradeRepo | | |
| 35 | read | FarmingLandRankUpgradeRepo | | |
| 36 | read | FarmingLandRankUpgradeRepo | | |
| 37 | read | FarmingLandRankUpgradeRepo | | |
| 38 | read | BallotBonusRepo | | |
| 39 | read | EventShopUpgradeRepo | | |
| 40 | home | Tesseract (arcane energy) | TesseractRulesRepo.mapsWithoutArcaneEnergy | code: scene in the list shows 'no_arcane_energy_here' |
| 41 | read | MeritocracyBonusRepo | | |

### `Spelunky` -- 43 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | home | Spelunking | SpelunkingRulesRepo.characterSlots | rule Spelunk.PlayerSelectSlots |
| 1 | dev | not shown | -- | never read by the code |
| 2 | home | Spelunking | SpelunkingRulesRepo.runBonusTexts | code: drawn per owned bonus |
| 3 | read | SpelunkingHaulRepo | | |
| 4 | read | SpelunkingHaulRepo | | |
| 5 | read | SpelunkingHaulRepo | | |
| 6 | read | SpelunkingTunnelRepo | | |
| 7 | read | SpelunkingTunnelRepo | | |
| 8 | ui | Spelunking | -- | code: offsets, tutorial lines |
| 9 | ui | Spelunking | -- | code: offsets, tutorial lines |
| 10 | home | Spelunking (tools) | SpelunkingToolRepo (strength asked) | code: all four read at the selected tool |
| 11 | home | Spelunking (tools) | SpelunkingToolRepo (strength asked) | code: all four read at the selected tool |
| 12 | home | Spelunking (tools) | SpelunkingToolRepo (strength asked) | code: all four read at the selected tool |
| 13 | home | Spelunking (tools) | SpelunkingToolRepo (strength asked) | code: all four read at the selected tool |
| 14 | read | SpelunkingTunnelRepo | | |
| 15 | read | GamingPaletteTipRepo | | |
| 16 | read | SpelunkingElixirRepo | | |
| 17 | read | SpelunkingElixirRepo | | |
| 18 | read | BigFishBonusRepo | | |
| 19 | read | CoralReefFishRepo | | |
| 20 | read | TomeEpilogueBonusRepo | | |
| 21 | read | TomeEpilogueBonusRepo | | |
| 22 | read | DancingCoralUpgradeRepo | | |
| 23 | read | DancingCoralUpgradeRepo | | |
| 24 | read | DancingCoralUpgradeRepo | | |
| 25 | read | CoralKidUpgradeRepo | | |
| 26 | read | LegendTalentRepo | | |
| 27 | read | ClamworksUpgradeRepo | | |
| 28 | read | ClamworksUpgradeRepo | | |
| 29 | read | ClamworksUpgradeRepo | | |
| 30 | read | ClamworksPromotionRepo | | |
| 31 | ui | Spelunking | -- | code: offsets, tutorial lines |
| 32 | read | BubbaBonusRepo | | |
| 33 | read | BubbaBonusRepo | | |
| 34 | home | Bubba | BubbaFillsRepo.smokeMeatMultipliers | rule Bubbastuff.SmokeMeat_Multi |
| 35 | home | Bubba (charisma) | BubbaCharismaRepo | rule Bubbastuff.CharismaBonus(n) = [37][n] fills [35][n] |
| 36 | home | Bubba (charisma) | BubbaCharismaRepo | rule Bubbastuff.CharismaBonus(n) = [37][n] fills [35][n] |
| 37 | home | Bubba (charisma) | BubbaCharismaRepo | rule Bubbastuff.CharismaBonus(n) = [37][n] fills [35][n] |
| 38 | home | Bubba (megaflesh) | BubbaMegafleshRepo | code: both indexed by the selected megaflesh |
| 39 | read | BubbaGiftRepo | | |
| 40 | read | BubbaGiftRepo | | |
| 41 | read | BubbaGiftRepo | | |
| 42 | home | Bubba (megaflesh) | BubbaMegafleshRepo | code: both indexed by the selected megaflesh |

### `RandoListo2` -- 15 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | GamingMutationRepo | | |
| 1 | read | GamingImportRepo | | |
| 2 | read | GamingImportRepo | | |
| 3 | read | GamingMutationRepo | | |
| 4 | read | GamingImportRepo | | |
| 5 | read | GamingImportRepo | | |
| 6 | read | BogLogGuessRepo | | |
| 7 | read | BogLogGuessRepo | | |
| 8 | dev | CookMaster (player name not in the bundle) | -- | rule Summoning2.BonusAmountcook = [8][t] x CookMaster[2][t]; [9] names six flavours |
| 9 | dev | CookMaster (player name not in the bundle) | -- | rule Summoning2.BonusAmountcook = [8][t] x CookMaster[2][t]; [9] names six flavours |
| 10 | dev | CookMaster (player name not in the bundle) | -- | rule Summoning2.BonusAmountcook = [8][t] x CookMaster[2][t]; [9] names six flavours |
| 11 | read | CoveUpgradeRepo | | |
| 12 | read | CoveUpgradeRepo | | |
| 13 | read | CoveUpgradeRepo | | |
| 14 | read | CoveUpgradeRepo | | |

### `SummonEnemies` -- 15 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | SummoningBattleRepo, SummoningStoneRepo | | |
| 1 | read | SummoningBattleRepo | | |
| 2 | read | SummoningBattleRepo | | |
| 3 | engine | Summoning | -- | code: pushed onto a spawned unit |
| 4 | read | SummoningBattleRepo, SummoningStoneRepo | | |
| 5 | read | SummoningBattleRepo | | |
| 6 | home | Summoning | SummoningWinBonusRepo | code: filled with Summoning('WinBonus', s) |
| 7 | read | SummoningBattleRepo | | |
| 8 | read | SummoningBattleRepo | | |
| 9 | home | Summoning (endless) | SummoningEndlessRoundRepo | rules Summoning.WinBonus, Summoning.EndlessModifierID, by round mod 40 |
| 10 | home | Summoning (endless) | SummoningEndlessRoundRepo | rules Summoning.WinBonus, Summoning.EndlessModifierID, by round mod 40 |
| 11 | home | Summoning (endless) | SummoningEndlessRoundRepo | rules Summoning.WinBonus, Summoning.EndlessModifierID, by round mod 40 |
| 12 | home | Summoning (endless) | SummoningEndlessRoundRepo | rules Summoning.WinBonus, Summoning.EndlessModifierID, by round mod 40 |
| 13 | read | SummoningStoneRepo | | |
| 14 | read | SummoningStoneRepo | | |

### `CogMatrices` -- 11 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | ConstructionCogBoostAreaRepo | | |
| 1 | read | ConstructionCogBoostAreaRepo | | |
| 2 | read | ConstructionCogBoostAreaRepo | | |
| 3 | read | ConstructionCogBoostAreaRepo | | |
| 4 | read | ConstructionCogBoostAreaRepo | | |
| 5 | read | ConstructionCogBoostAreaRepo | | |
| 6 | read | ConstructionCogBoostAreaRepo | | |
| 7 | read | ConstructionCogBoostAreaRepo | | |
| 8 | read | ConstructionCogBoostAreaRepo | | |
| 9 | read | ConstructionCogBoostAreaRepo | | |
| 10 | read | ConstructionCogBoostAreaRepo | | |

### `SkillDescriptions` -- 24 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | SkillRepo | | |
| 1 | read | SkillRepo | | |
| 2 | read | SkillRepo | | |
| 3 | read | SkillRepo | | |
| 4 | read | SkillRepo | | |
| 5 | read | SkillRepo | | |
| 6 | read | SkillRepo | | |
| 7 | read | SkillRepo | | |
| 8 | read | SkillRepo | | |
| 9 | read | SkillRepo | | |
| 10 | read | SkillRepo | | |
| 11 | read | SkillRepo | | |
| 12 | read | SkillRepo | | |
| 13 | read | SkillRepo | | |
| 14 | read | SkillRepo | | |
| 15 | read | SkillRepo | | |
| 16 | read | SkillRepo | | |
| 17 | read | SkillRepo | | |
| 18 | read | SkillRepo | | |
| 19 | read | SkillRepo | | |
| 20 | read | SkillRepo | | |
| 21 | read | SkillRepo | | |
| 22 | read | SkillRepo | | |
| 23 | read | SkillRepo | | |

### `PetStats` -- 9 entries

| # | verdict | reader / system | home | evidence |
| ---: | --- | --- | --- | --- |
| 0 | read | BreedingPetStatRepo | | |
| 1 | read | BreedingPetStatRepo | | |
| 2 | read | BreedingPetStatRepo | | |
| 3 | read | BreedingPetStatRepo | | |
| 4 | read | BreedingPetStatRepo | | |
| 5 | read | BreedingPetStatRepo | | |
| 6 | read | BreedingPetStatRepo | | |
| 7 | read | BreedingPetStatRepo | | |
| 8 | read | BreedingPetStatRepo | | |
