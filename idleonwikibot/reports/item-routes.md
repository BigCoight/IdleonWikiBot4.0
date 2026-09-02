# Where a thing comes from -- 1.20d

**50 repositories name an item id, and 25 of them are not saying where it comes from.** That is what the tables below are for: a repository listed as a mention is one somebody has opened and decided about, which is the only thing that stops the next reader mining the art catalogue for drop chances.

## Coverage

| | |
| --- | ---: |
| items | 2461 |
| with a source | 1887 |
| **with no source** | **574** |
| of those, placeholders | 47 |
| **genuinely unaccounted** | **527** |
| **with no recorded use** | **1848** |

## Sources

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `EnemyRepo` | 693 | `drops.drops[].item` | the same drops, joined onto the enemy |
| `EnemyTableRepo` | 693 | `drops[].item` | a monster's own drop list -- already SourceRepo's Drop route |
| `CodeGrantRepo` | 294 | `<key>` | the row is an item the bundle's own code hands over, with the call that hands it |
| `DropTableRepo` | 161 | `drops[].item` | a shared drop table -- reaches DetDrops, NOT SourceRepo |
| `TaskUnlocksRepo` | 161 | `tiers[][].item` | a world's task tiers hand the item over |
| `VendorRepo` | 136 | `stock[].item` | the shop sells it |
| `GemShopRepo` | 74 | `item` | the gem shop sells it |
| `SubTableRepo` | 71 | `sources[].name` | which monsters reach a shared table -- DetDrops' second route |
| `FishPoolRepo` | 26 | `fish / cardDrop` | fishing a pool yields the fish and, at cardChance, the card |
| `AnvilRepo` | 14 | `item` | the anvil produces it |
| `FlurboShopRepo` | 14 | `intId` | the Flurbo shop sells it |
| `TaskShopDescRepo` | 9 | `reward` | the task shop hands it over |
| `SkullShopRepo` | 6 | `rewardId` | the skull shop sells it |
| `WeeklyShopRepo` | 6 | `internalName` | the weekly-boss shop sells it (Items section only) |

## Both a source and a use

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `RecipeRepo` | 701 | `<key> / components[].item` | the key is crafted; the components are spent |
| `NpcRepo` | 406 | `quests[].rewards[].item / itemRequirements[].item` | quest pay and quest cost |
| `PostOfficeRepo` | 162 | `rewards[].item / orders[].item` | box pay and box cost |
| `RefineryCostRepo` | 38 | `<key> / cost[].item` | the salt is produced; the costs are spent |

## Uses

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `BubbleRepo` | 146 | `requirements[].item` | brewing cost |
| `VialRepo` | 86 | `item` | the item the vial is brewed from |
| `ChipRepo` | 21 | `requirements[].item` | chip cost |
| `JewelRepo` | 21 | `requirements[].item` | jewel cost |
| `BuildingRepo` | 6 | `levelUpReq[].item` | building level-up cost |
| `SaltLickRepo` | 6 | `item` | salt lick cost |
| `PrayerRepo` | 5 | `soul` | the soul a prayer costs |

## Mentions -- a reference, and not a route

| Repository | Items | Field | Why |
| --- | ---: | --- | --- |
| `AssetRepo` | 2415 | `name` | the item has a picture; artwork is not a route |
| `SlabItemSortRepo` | 1928 | `<key>` | the item has a place in the slab; existing is not being obtainable |
| `ItemSetRepo` | 429 | `<key>` | the item belongs to a set; a set is a property, not a route |
| `RandoListRepo` | 268 | `elements[]` | exactly one granting call reads a rando list, and it picks its row at run time |
| `CardDropChanceRepo` | 228 | `<key>` | the card's drop rate; the rate is not where the card comes from |
| `EquipmentSetRepo` | 189 | `armour[]/tools[]/weapons[]` | which slot a piece fits |
| `StorageOrderRepo` | 81 | `<key>` | the bag's place in the storage order |
| `MonsterRepo` | 74 | `<key>` | a resource node whose id collides with an item id (Copper, OakTree) |
| `CardRepo` | 58 | `monster` | what the card is of, not where the card comes from |
| `MapRepo` | 46 | `afkTargetSide / enemy` | the map's AFK target, a monster id colliding with an item id |
| `MapSceneRepo` | 39 | `afkTargetSide` | as MapRepo |
| `FishingToolkitRepo` | 28 | `<key>` | which line/lure the item is |
| `KeychainBonusRepo` | 25 | `<key>` | the keychain's bonuses; nothing here says where a keychain comes from |
| `CritterRepo` | 11 | `<key>` | which critter the item is |
| `DungeonEnemyRepo` | 7 | `<key>` | a dungeon resource node colliding with an item id |
| `ItemEquipNoteRepo` | 7 | `<key>` | a note shown on the item |
| `MapDataRepo` | 7 | `enemy` | as MapRepo |
| `TrapBoxRepo` | 7 | `<key>` | which trap box the item is |
| `CompanionRepo` | 6 | `id` | companion ids colliding with item ids |
| `EnemyNavRepo` | 6 | `crystalName/next/prev` | crystal monster ids colliding with item ids |
| `ObolRarityRepo` | 2 | `<key>` | the rarity words Gold and Void collide with item ids |
| `DungeonPassiveRepo` | 1 | `passives[].levelUpText` | the stat key `EXP` collides with an item id |
| `GuildIconRepo` | 1 | `colour` | the colour word `Gold` collides with an item id |
| `InfiniteTerritoryRepo` | 1 | `enemies[].id` | a monster id colliding with an item id |
| `MealRepo` | 1 | `bonusKey` | the bonus key `Cash` collides with an item id |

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

**527 items have no source and are not placeholders.** They are published rather than filled: a source nobody can trace to a route is worse than none. The first 25, alphabetically:

- `AlienTreetutorial`
- `Bits`
- `Bug11`
- `Bug14`
- `Bug15`
- `Bug2`
- `CatchingNet1`
- `ClamPearl1`
- `ClassSwapB`
- `Coral6`
- `Coral7`
- `Coral8`
- `Critter10A`
- `Critter11A`
- `Critter1A`
- `Critter2A`
- `Critter3A`
- `Critter4A`
- `Critter5A`
- `Critter6A`
- `Critter7A`
- `Critter8A`
- `Critter9A`
- `Crystal3`
- `Crystal4`

