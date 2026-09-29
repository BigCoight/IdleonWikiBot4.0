# Where a thing comes from -- 1.20d

**64 repositories name an item id, and 25 of them are not saying where it comes from.** That is what the tables below are for: a repository listed as a mention is one somebody has opened and decided about, which is the only thing that stops the next reader mining the art catalogue for drop chances.

## Coverage

| | |
| --- | ---: |
| items | 2461 |
| with a source | 1887 |
| **with no source** | **574** |
| of those, placeholders | 6 |
| **genuinely unaccounted** | **568** |
| **with no recorded use** | **1848** |

## Unclassified

**These name an item and have no verdict.** Add an entry to `overrides/names/item_routes.toml` naming the field and saying what it means. Until then nothing may mine them.

- `AnvilPointCostRepo`
- `CardPackRepo`
- `CrossoverRewardRepo`
- `DailyDigRepo`
- `DialogueLineRepo`
- `DisplayNameRepo`
- `EventBoxDropRepo`
- `EventBoxRepo`
- `EventMinigamePrizeRepo`
- `ItemUseOutcomeRepo`
- `RandomEventRewardRepo`
- `RunningEventRepo`
- `StatBonusRepo`
- `SummoningBattleRepo`

## Sources

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `EnemyRepo` | 693 | `drops.drops[].item` | the same drops, joined onto the enemy |
| `MonsterDropRepo` | 693 | `drops[].item` | a monster's own drop list -- already ItemSourceRepo's Drop route |
| `ItemCodeGrantRepo` | 294 | `<key>` | the row is an item the bundle's own code hands over, with the call that hands it |
| `DropTableRepo` | 161 | `drops[].item` | a shared drop table -- reaches DetDrops, NOT ItemSourceRepo |
| `TaskUnlockRepo` | 161 | `tiers[][].item` | a world's task tiers hand the item over |
| `VendorRepo` | 136 | `stock[].item` | the shop sells it |
| `GemShopItemRepo` | 74 | `item` | the gem shop sells it |
| `DropTableSourceRepo` | 71 | `sources[].name` | which monsters reach a shared table -- DetDrops' second route |
| `FishingPoolRepo` | 26 | `fish / cardDrop` | fishing a pool yields the fish and, at cardChance, the card |
| `AnvilProductionRepo` | 14 | `item` | the anvil produces it |
| `DungeonFlurboShopRepo` | 14 | `intId` | the Flurbo shop sells it |
| `TaskShopUpgradeRepo` | 9 | `reward` | the task shop hands it over |
| `SkullShopItemRepo` | 6 | `rewardId` | the skull shop sells it |
| `WeeklyBossShopRepo` | 6 | `internalName` | the weekly-boss shop sells it (Items section only) |

## Both a source and a use

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `AnvilRecipeRepo` | 701 | `<key> / components[].item` | the key is crafted; the components are spent |
| `NpcRepo` | 406 | `quests[].rewards[].item / itemRequirements[].item` | quest pay and quest cost |
| `PostOfficeOrderRepo` | 162 | `rewards[].item / orders[].item` | box pay and box cost |
| `RefineryCostRepo` | 38 | `<key> / cost[].item` | the salt is produced; the costs are spent |

## Uses

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `AlchemyBubbleRepo` | 146 | `requirements[].item` | brewing cost |
| `AlchemyVialRepo` | 86 | `item` | the item the vial is brewed from |
| `LabChipRepo` | 21 | `requirements[].item` | chip cost |
| `LabJewelRepo` | 21 | `requirements[].item` | jewel cost |
| `ConstructionBuildingRepo` | 6 | `levelUpReq[].item` | building level-up cost |
| `SaltLickRepo` | 6 | `item` | salt lick cost |
| `WorshipPrayerRepo` | 5 | `soul` | the soul a prayer costs |

## Mentions -- a reference, and not a route

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `AssetRepo` | 2415 | `name` | the item has a picture; artwork is not a route |
| `SlabItemOrderRepo` | 1928 | `<key>` | the item has a place in the slab; existing is not being obtainable |
| `RandoListRepo` | 268 | `elements[]` | exactly one granting call reads a rando list, and it picks its row at run time |
| `CardDropChanceRepo` | 228 | `<key>` | the card's drop rate; the rate is not where the card comes from |
| `EquipmentSetMemberRepo` | 196 | `<key>` | the item belongs to a set; a set is a property, not a route |
| `EquipmentSetRepo` | 189 | `armour[]/tools[]/weapons[]` | which slot a piece fits |
| `StorageOrderRepo` | 81 | `<key>` | the bag's place in the storage order |
| `MonsterRepo` | 74 | `<key>` | a resource node whose id collides with an item id (Copper, OakTree) |
| `CardRepo` | 58 | `monster` | what the card is of, not where the card comes from |
| `MapRepo` | 46 | `afkTargetSide / enemy` | the map's AFK target, a monster id colliding with an item id |
| `MapSceneRepo` | 39 | `afkTargetSide` | as MapRepo |
| `FishingToolkitRepo` | 28 | `<key>` | which line/lure the item is |
| `DungeonKeychainBonusRepo` | 25 | `<key>` | the keychain's bonuses; nothing here says where a keychain comes from |
| `TrappingCritterRepo` | 11 | `<key>` | which critter the item is |
| `DungeonEnemyRepo` | 7 | `<key>` | a dungeon resource node colliding with an item id |
| `ItemEquipNoteRepo` | 7 | `<key>` | a note shown on the item |
| `MonsterMapRepo` | 7 | `enemy` | as MapRepo |
| `TrappingTrapBoxRepo` | 7 | `<key>` | which trap box the item is |
| `CompanionRepo` | 6 | `id` | companion ids colliding with item ids |
| `EnemyNavRepo` | 6 | `crystalName/next/prev` | crystal monster ids colliding with item ids |
| `ObolRarityRepo` | 2 | `<key>` | the rarity words Gold and Void collide with item ids |
| `BreedingInfiniteTerritoryRepo` | 1 | `enemies[].id` | a monster id colliding with an item id |
| `CookingMealRepo` | 1 | `bonusKey` | the bonus key `Cash` collides with an item id |
| `DungeonPassiveRepo` | 1 | `passives[].levelUpText` | the stat key `EXP` collides with an item id |
| `GuildIconRepo` | 1 | `colour` | the colour word `Gold` collides with an item id |

## The code search

| Call | Entries | Items |
| --- | ---: | ---: |
| `_customBlock_GiveItem` | 234 | 142 |
| `_customBlock_DropSomething` | 337 | 172 |

**Looked at and rejected.** Each of these reads like giving something and does not, and they are listed so the next reader does not repeat the search that found them:

- `addNewItem` -- registers that an item exists, beside addNewEquip and addNewConsumable
- `_customBlock_givReward` -- gives, but every item it names another route already has
- `_customBlock_giveEXP` -- pays experience; its first argument is a number
- `_customBlock_GenerateMonsterDrops` -- rolls the drop tables, which are exported already
- `_customBlock_DropOdds` -- computes a rate and hands nothing over
- `_customBlock_UnlockHint` -- takes a numbered hint id, not an item
- `_customBlock_AddChest` -- places the chest actor and does not say what is in it
- `requestLoot` -- its only argument is the string `yes`
- `addNewQuest` -- names items as what a quest *asks for*, which is a use
- `addNewMonster` -- names resource nodes whose ids spell item ids -- Copper, OakTree

## The residue

**568 items have no source and are not placeholders.** They are published rather than filled: a source nobody can trace to a route is worse than none. The first 25, alphabetically:

- `AlienTreetutorial`
- `Bits`
- `Bug11`
- `Bug14`
- `Bug15`
- `Bug2`
- `CardsC13`
- `CardsC14`
- `CardsC15`
- `CardsC16`
- `CardsD12`
- `CardsD13`
- `CardsD16`
- `CardsD17`
- `CardsD18`
- `CardsD19`
- `CardsD20`
- `CardsD21`
- `CardsF1`
- `CardsF10`
- `CardsF11`
- `CardsF17`
- `CardsF18`
- `CardsF19`
- `CardsF28`

