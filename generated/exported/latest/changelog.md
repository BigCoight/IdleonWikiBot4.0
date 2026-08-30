# 1.20b -> 1.20c

Written 2026-08-30 11:03:20.

Compared using **at-the-time artefacts, as each capture recorded them**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.20b | `f189f5ea7665` | 24938667 | 2026-08-28 07:54:50 | 3 | at capture |
| 1.20c | `9772dd7f002f` | 25015373 | 2026-08-30 11:03:08 | 5 | at capture |

> **These two captures were written by different shapes of exported data -- format version 3 against 5. Fields our own models gained or lost between them will be reported below as though the game changed them. Re-derive both sides to compare the game alone:**
>
> ```
> python -m idleonwikibot changelog 1.20b 1.20c --rederive
> ```

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.20a -> 1.20c

NEW sections (0)
    none

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (6)
    CompanionDB: 174 -> 175 entries (+1)
    GemPopupBundleMessages: 56 -> 57 entries (+1)
    SlabItemSort: 1925 -> 1927 entries (+2)
    _assets: 18311 -> 18390 entries (+79)
    _scenes: 160 -> 161 entries (+1)
    scripts.ItemDefinitions6: 493 -> 496 entries (+3)

```

## Data

**16** of 150 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 2 changed |
| [Enemy Table](changelog/data/EnemyTableRepo.md) | Enemies | 2 changed |
| [Map Data](changelog/data/MapDataRepo.md) | Enemies | 1 changed |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 1 changed |
| [Det Drops](changelog/data/DetDropsRepo.md) | Item | 3 added, 1 removed, 1 changed |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Item | 3 added, 1 changed |
| [Item](changelog/data/ItemRepo.md) | Item | 3 added, 1535 changed |
| [Source](changelog/data/SourceRepo.md) | Item/Sources | 2 added, 1 removed, 2 changed |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Item | 3 added, 1 changed |
| [Asset](changelog/data/AssetRepo.md) | Misc | 79 added, 27 changed |
| [Companion](changelog/data/CompanionRepo.md) | Misc | 1 added, 1 changed |
| [Map Name](changelog/data/MapNameRepo.md) | Misc | 1 changed |
| [Map Scene](changelog/data/MapSceneRepo.md) | Misc | 2 changed |
| [Slab Item Sort](changelog/data/SlabItemSortRepo.md) | Worlds/5 | 2 added, 1533 changed |
| [Royal Resource](changelog/data/RoyalResourceRepo.md) | Worlds/6 | 2 changed |
| [Armory Upgrade](changelog/data/ArmoryUpgradeRepo.md) | Worlds/7 | 29 changed |

## Logic

**46** functions changed, 805 rules unchanged. 11 of 1562 changes read as prose, 1419 in rules shown whole.

| Function | What changed |
| --- | --- |
| [AFKcode](changelog/logic/AFKcode.md) | 1 changed |
| [ActionBlock](changelog/logic/ActionBlock.md) | 1 changed |
| [AnvilProduceStats](changelog/logic/AnvilProduceStats.md) | 3 changed |
| [ArbitraryCode](changelog/logic/ArbitraryCode.md) | 11 changed |
| [Breeding](changelog/logic/Breeding.md) | 5 changed |
| [CauldronStats](changelog/logic/CauldronStats.md) | 6 changed |
| [CookingR](changelog/logic/CookingR.md) | 3 changed |
| [DamageDealed](changelog/logic/DamageDealed.md) | 2 changed |
| [Divinity](changelog/logic/Divinity.md) | 4 changed |
| [DoActionOnActor](changelog/logic/DoActionOnActor.md) | 1 changed |
| [Dreamstuff](changelog/logic/Dreamstuff.md) | 2 changed |
| [DungAction](changelog/logic/DungAction.md) | 1 changed |
| [DungeonCalc](changelog/logic/DungeonCalc.md) | 4 changed |
| [DungeonStat](changelog/logic/DungeonStat.md) | 1 changed |
| [FarmingStuffs](changelog/logic/FarmingStuffs.md) | 9 changed |
| [ForgeEtcDetails](changelog/logic/ForgeEtcDetails.md) | 1 changed |
| [Gallery](changelog/logic/Gallery.md) | 3 changed |
| [GamingStatType](changelog/logic/GamingStatType.md) | 6 changed |
| [Holes](changelog/logic/Holes.md) | 14 changed |
| [Holes2](changelog/logic/Holes2.md) | 11 changed |
| [HourlyKillRate](changelog/logic/HourlyKillRate.md) | 2 changed |
| [Labb](changelog/logic/Labb.md) | 6 changed |
| [Minehead](changelog/logic/Minehead.md) | 6 changed |
| [Ninja](changelog/logic/Ninja.md) | 16 changed |
| [PetStuff](changelog/logic/PetStuff.md) | 5 changed |
| [PostOfficeINFO](changelog/logic/PostOfficeINFO.md) | 1 changed |
| [RandomEvent](changelog/logic/RandomEvent.md) | 5 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 5 changed |
| [RiftStuff](changelog/logic/RiftStuff.md) | 4 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 16 changed |
| [RunCodeOfType](changelog/logic/RunCodeOfType.md) | 2 removed, 13 changed |
| [RunCodeOfTypeXforThingY](changelog/logic/RunCodeOfTypeXforThingY.md) | 6 changed |
| [Sailing](changelog/logic/Sailing.md) | 6 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 9 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 1 changed |
| [Summoning](changelog/logic/Summoning.md) | 17 changed |
| [Summoning2](changelog/logic/Summoning2.md) | 4 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 6 changed |
| [TaskStuff](changelog/logic/TaskStuff.md) | 1 changed |
| [Thingies](changelog/logic/Thingies.md) | 1 added, 12 changed |
| [WeeklyBoss](changelog/logic/WeeklyBoss.md) | 1 changed |
| [Windwalker](changelog/logic/Windwalker.md) | 8 changed |
| [WorkbenchStuff](changelog/logic/WorkbenchStuff.md) | 5 changed |
| [createPolygon](changelog/logic/createPolygon.md) | 1 changed |
| [performETCaction](changelog/logic/performETCaction.md) | 1 changed |
| [playerfitsinshape](changelog/logic/playerfitsinshape.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.20b -> 1.20c

NEW art (79)
    assets/data/CardPlaying0.png
    assets/data/CardPlaying1.png
    assets/data/CardPlaying10.png
    assets/data/CardPlaying11.png
    assets/data/CardPlaying12.png
    assets/data/CardPlaying13.png
    assets/data/CardPlaying14.png
    assets/data/CardPlaying15.png
    assets/data/CardPlaying16.png
    assets/data/CardPlaying17.png
    assets/data/CardPlaying18.png
    assets/data/CardPlaying19.png
    assets/data/CardPlaying2.png
    assets/data/CardPlaying20.png
    assets/data/CardPlaying21.png
    assets/data/CardPlaying22.png
    assets/data/CardPlaying23.png
    assets/data/CardPlaying24.png
    assets/data/CardPlaying25.png
    assets/data/CardPlaying26.png
    assets/data/CardPlaying27.png
    assets/data/CardPlaying28.png
    assets/data/CardPlaying29.png
    assets/data/CardPlaying3.png
    assets/data/CardPlaying30.png
    assets/data/CardPlaying31.png
    assets/data/CardPlaying32.png
    assets/data/CardPlaying33.png
    assets/data/CardPlaying34.png
    assets/data/CardPlaying35.png
    assets/data/CardPlaying36.png
    assets/data/CardPlaying37.png
    assets/data/CardPlaying38.png
    assets/data/CardPlaying39.png
    assets/data/CardPlaying4.png
    assets/data/CardPlaying40.png
    assets/data/CardPlaying41.png
    assets/data/CardPlaying42.png
    assets/data/CardPlaying43.png
    assets/data/CardPlaying44.png
    ... and 39 more

REMOVED art (0)
    none

REDRAWN (30)
    assets/data/EventShop.png  [15,074 -> 13,912 bytes]
    assets/data/EventShopBuy51.png  [106 -> 1,549 bytes]
    assets/data/EventShopBuy52.png  [106 -> 1,171 bytes]
    assets/data/EventShopBuy53.png  [106 -> 951 bytes]
    assets/data/HourlyWinBG.png  [9,806 -> 8,642 bytes]
    assets/data/NewStuffDispE.png  [17,593 -> 24,080 bytes]
    assets/data/PlatE10.png  [64,966 -> 73,342 bytes]
    assets/data/PlatE13.png  [96,654 -> 97,387 bytes]
    assets/data/WheelInfo.png  [5,962 -> 5,635 bytes]
    assets/data/WheelPrizes.png  [33,535 -> 32,730 bytes]
    assets/data/behaviors.mbs  [55,773 -> 55,794 bytes]
    assets/data/menubutE.png  [1,556 -> 1,535 bytes]
    assets/data/resources.mbs  [60,954 -> 61,001 bytes]
    assets/data/scene-3.mbs  (GrasslandaTown)
    assets/data/scene-78.mbs  (xSpaceaaTown)  [1,253 -> 1,271 bytes]
    assets/data/scenes.mbs  [1,561 -> 1,573 bytes]
    assets/graphics/1x/font-101.fnt  [1,131 -> 1,151 bytes]
    assets/graphics/1x/font-101.png  [135,492 -> 140,823 bytes]
    assets/graphics/1x/font-106.fnt  [1,624 -> 1,626 bytes]
    assets/graphics/1x/font-107.fnt  [1,410 -> 1,434 bytes]
    assets/graphics/1x/font-107.png  [6,553 -> 6,624 bytes]
    assets/graphics/1x/font-109.fnt  [2,844 -> 2,859 bytes]
    assets/graphics/1x/font-259.fnt
    assets/graphics/1x/font-726.png  [56,125 -> 56,105 bytes]
    assets/graphics/1x/font-734.fnt  [1,766 -> 1,909 bytes]
    assets/graphics/1x/font-734.png  [121,010 -> 130,243 bytes]
    assets/graphics/1x/sprite-32-0.png  (Helmet)  [29,801 -> 29,917 bytes]
    assets/graphics/1x/sprite-32-1.png  (Helmet)  [27,611 -> 27,701 bytes]
    assets/graphics/1x/sprite-673-53.png  (Scenery3)
    assets/graphics/1x/sprite-673-54.png  (Scenery3)

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (8)
    CardPlaying                  52
    font-                        10
    Grass                        8
    EventShopBuy                 7
    scene-                       4
    sprite-673-                  3
    PlatE                        2
    sprite-32-                   2

unchanged: 18281
```
