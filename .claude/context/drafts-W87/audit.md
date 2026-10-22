# Repositories that describe one thing: audit on 1.24

Read-only. One-to-one pairs within one system (same place), keyed or mapped through a field, with a shared game table or a dependency as evidence. Items and Talents left out.

## Join candidates (15)

| System | Primary | Joined | Key map |
| --- | --- | --- | --- |
| Account/Guild Bonuses | GuildBonusRepo (18) | GuildBonusScreenRepo (18) | screen row's `index` = the bonus's position |
| World 1/Statues | StatueRepo (32) | StatueFlairRepo (32) | same key |
| World 2/Arcade | ArcadeRewardRepo (44) | ArcadeBucketDrawRepo (45) | same key `tier:reward`; 1 draw row has no reward row |
| World 2/Post Office | PostOfficeBoxUpgradeRepo (24) | PostOfficeBoxCapRepo (24) | same key (box name) |
| World 3/Construction | ConstructionFlagSlotRepo (120) | ConstructionFlagRequirementRepo (96) | same key (board slot) |
| World 4/Rift | RiftBonusRepo (13) | RiftBonusDetailRepo (13) | same key (bonus name) |
| World 5/Gaming Palette | GamingPaletteRepo (37) | GamingPalettePlaceRepo (37) | place's `index` = the colour's position |
| World 5/Gaming Superbits | GamingSuperbitRepo (72) | GamingSuperbitPlaceRepo (72) | place's `index` = the upgrade's position |
| World 5/Jar Collectibles | JarCollectibleRepo (40) | JarCollectiblePageRepo (40) | same key (position) |
| World 6/Compass | CompassUpgradeRepo (173) | CompassUpgradeFillRepo (173) | fill's `index` = the upgrade's row |
| World 6/Jade Emporium | JadeEmporiumUpgradeRepo (48) | JadeEmporiumOrderRepo (56) | order's `upgrade_index` = the upgrade's row; 8 places name no upgrade |
| World 7/Minehead | MineheadOpponentRepo (32) | MineheadOpponentFightRepo (32) | same key (position) |
| World 7/Orblet Market | OrbletMarketUpgradeRepo (10) | OrbletMarketPriceRepo (10) | same key (upgrade name) |
| World 7/Sushi Station | SushiRepo (64) | SushiKnowledgeBonusRepo (64) | bonus's `index` = the sushi's row |
| World 7/The Clamworks | ClamworksUpgradeRepo (9), ClamworksScurgeUpgradeRepo (9) | ClamworksFillRepo (10) | fill keyed `place:page`, split between the two upgrade tables |

## Unsure (3)

| System | Primary | Joined | Why unsure |
| --- | --- | --- | --- |
| World 5/Monuments | MonumentRewardRepo (58) | MonumentUnlockRepo (46) | both keyed `monument:position`; reward and unlock may be different things at one position |
| World 7/Orion | OrionUpgradeRepo (9) | OrionBonusRepo (6) | bonus rows 1-6 of `Owlz` keyed from 0: the key map is an offset |
| World 3/Construction | BoostCogTierRepo (4) | BasicCogTierRepo (4) | same tiers of two different cog rolls |

## Left apart

- EnemyRepo, MapRepo, NpcRepo, WorshipTrialRepo, DropTableRepo: already parents joined by an earlier pass (like ItemRepo)
- Menagerie boosts/unlocks/missions, Sneaking floors/twins, Bubba bonus/charisma/gift/megaflesh, Spelunking tools/hauls/tunnels, Summoning rounds/win bonuses, Research shapes/notes: one game table's positions shared by different things
- Jelly obstructions/upgrades: settled apart by an earlier decision
- Tournament server tables: server data
- 108 further pairs: small position lists (4 to 20 rows) matching by count alone, no shared table or dependency

## One-row rules and fill tables: 68 in 52 systems; 12 systems hold two or more

| System | One-row tables |
| --- | --- |
| Enemies | EnemyRulesFacts, TempestDropsFacts |
| World 2/Alchemy | AlchemyLevelUpGiftFacts, AlchemyRulesFacts |
| World 2/Weekly Battles | WeeklyDigitTasksFacts, WeeklyTrophiesFacts |
| World 3/Construction | ConstructionRulesRepo, RefineryRulesRepo |
| World 3/Worship | WorshipRulesRepo, WorshipScreenFacts |
| World 4/Laboratory | JewelRulesFacts, LabBoardFacts, LabBubbleLevelsRecordFacts, LabRotationFacts |
| World 5/The Caverns/Monuments | BraveryOverflowNameFacts, JusticeRuleFacts |
| World 6/Compass | CompassRulesRepo, WindwalkerRulesFacts |
| World 7/Luminous Menagerie | MenagerieCostGrowthFacts, MenagerieLadlesFacts, MenagerieMaxLevelsFacts |
| World 7/Research | ResearchGridFillsFacts, ResearchLensFillRepo |
| World 7/Royal Armory | ArmoryFillsFacts, MarbleDropsFacts, RoyalParchmentDropsFacts |
| World 7/Spelunking | SpelunkingAutoModeRepo, SpelunkingRulesRepo |
