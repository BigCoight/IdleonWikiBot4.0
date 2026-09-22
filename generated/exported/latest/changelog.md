# 1.21 -> 1.22

Written 2026-09-22 10:00:03.

Compared using **re-derived from the archived bundles with today's code**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.21 | `47a60ba994e6` | 25144753 | 2026-09-06 10:46:46 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |
| 1.22 | `49a106e5ea60` | 25394689 | 2026-09-22 09:53:48 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.21 -> 1.22

    (the manifests were extracted as 47a60ba994e6 and 49a106e5ea60)

NEW sections (1)
    JellyUPG

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (14)
    ArcadeShopInfo: 72 -> 73 entries (+1)
    AtomInfo: 15 -> 16 entries (+1)
    CompanionDB: 175 -> 178 entries (+3)
    GemPopupBundleMessages: 57 -> 58 entries (+1)
    MainQuests: 57 -> 58 entries (+1)
    Research: 44 -> 52 entries (+8)
    Tome: 121 -> 122 entries (+1)
    TournyRewards: 4 -> 5 entries (+1)
    _assets: 18454 -> 18664 entries (+210)
    _grants: 417 -> 427 entries (+10)
    _resources: 691 -> 692 entries (+1)
    scripts.DialogueDefinitions2: 54 -> 55 entries (+1)
    scripts.ItemDefinitions6: 496 -> 499 entries (+3)
    scripts.MonsterDefinitions: 410 -> 413 entries (+3)

```

## Data

**26** of 182 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Arcade Bonus](changelog/data/ArcadeBonusRepo.md) | Arcade | 1 added |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 3 added |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 3 added |
| [Code Grant](changelog/data/CodeGrantRepo.md) | Item | 5 added |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Item | 3 added |
| [Item](changelog/data/ItemRepo.md) | Item | 3 added |
| [Source](changelog/data/SourceRepo.md) | Item/Sources | 11 added, 5 removed, 1 changed |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Item | 3 added |
| [Asset](changelog/data/AssetRepo.md) | Misc | 210 added, 43 changed |
| [Behaviour](changelog/data/BehaviourRepo.md) | Misc | 4 changed |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Misc | 2 changed |
| [Companion](changelog/data/CompanionRepo.md) | Misc | 3 added, 1 changed |
| [Display Name](changelog/data/DisplayNameRepo.md) | Misc | 7 added |
| [Gem Shop](changelog/data/GemShopRepo.md) | Misc | 6 added, 7 removed, 1 changed |
| [Map Layout](changelog/data/MapLayoutRepo.md) | Misc | 1 changed |
| [Map](changelog/data/MapRepo.md) | Misc | 1 changed |
| [Map Scene](changelog/data/MapSceneRepo.md) | Misc | 1 changed |
| [Rando List](changelog/data/RandoListRepo.md) | Misc | 1 changed |
| [Readout](changelog/data/ReadoutRepo.md) | Misc | 1 changed |
| [Tome](changelog/data/TomeRepo.md) | Misc | 1 added, 1 changed |
| [Main Quest](changelog/data/MainQuestRepo.md) | Npc | 1 added |
| [Npc](changelog/data/NpcRepo.md) | Npc | 1 added |
| [Atom Collider](changelog/data/AtomColliderRepo.md) | Worlds/3 | 1 added |
| [Gaming Palette](changelog/data/GamingPaletteRepo.md) | Worlds/5 | 1 changed |
| [Research Grid Bonus](changelog/data/ResearchGridBonusRepo.md) | Worlds/7 | 3 changed |
| [Sushi](changelog/data/SushiRepo.md) | Worlds/7 | 1 added, 2 changed |

## Logic

**26** functions changed, 1628 rules unchanged. 45 of 61 changes read as prose, 12 in rules shown whole.

| Function | What changed |
| --- | --- |
| [JellyOperation](changelog/logic/JellyOperation.md) | added whole, 40 rules |
| [ArbitraryCode](changelog/logic/ArbitraryCode.md) | 1 changed |
| [ArcaneType](changelog/logic/ArcaneType.md) | 1 changed |
| [AtomCollider](changelog/logic/AtomCollider.md) | 1 changed |
| [Bubbastuff](changelog/logic/Bubbastuff.md) | 1 changed |
| [DamageDealed](changelog/logic/DamageDealed.md) | 1 changed |
| [Divinity](changelog/logic/Divinity.md) | 1 changed |
| [ExpMulti](changelog/logic/ExpMulti.md) | 1 changed |
| [FarmingStuffs](changelog/logic/FarmingStuffs.md) | 2 changed |
| [GamingStatType](changelog/logic/GamingStatType.md) | 1 changed |
| [GrowImgInstREAL](changelog/logic/GrowImgInstREAL.md) | 1 added |
| [Minehead](changelog/logic/Minehead.md) | 3 changed |
| [Ninja](changelog/logic/Ninja.md) | 1 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 5 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 9 changed |
| [RunCodeOfType](changelog/logic/RunCodeOfType.md) | 1 changed |
| [Sailing](changelog/logic/Sailing.md) | 1 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 4 changed |
| [Summoning](changelog/logic/Summoning.md) | 4 changed |
| [Summoning2](changelog/logic/Summoning2.md) | 3 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 3 changed |
| [Thingies](changelog/logic/Thingies.md) | 1 added, 2 changed |
| [TotalStats](changelog/logic/TotalStats.md) | 1 changed |
| [TotalTalentPoints](changelog/logic/TotalTalentPoints.md) | 1 changed |
| [Windwalker](changelog/logic/Windwalker.md) | 2 changed |
| [fontorealz](changelog/logic/fontorealz.md) | 2 added |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.21 -> 1.22

NEW art (210)
    assets/data/Atom15.png
    assets/data/EquipmentHats142.png  (Bronze Tournament Wrapped Hat)
    assets/data/EquipmentHats142_x1.png
    assets/data/EquipmentHats143.png  (Silver Tournament Wrapped Hat)
    assets/data/EquipmentHats143_x1.png
    assets/data/EquipmentHats144.png  (Gold Tournament Wrapped Hat)
    assets/data/EquipmentHats144_x1.png
    assets/data/GemQ20.png
    assets/data/GemQ20_x1.png
    assets/data/JellyBG_1.png
    assets/data/JellyBG_2.png
    assets/data/JellyBG_3.png
    assets/data/JellyBG_4.png
    assets/data/JellyBG_5.png
    assets/data/JellyBullet0.png
    assets/data/JellyBullet1.png
    assets/data/JellyBullet2.png
    assets/data/JellyBullet3.png
    assets/data/JellyBullet4.png
    assets/data/JellyBullet5.png
    assets/data/JellyBullet6.png
    assets/data/JellyBullet7.png
    assets/data/JellyBut0_0.png
    assets/data/JellyBut0_1.png
    assets/data/JellyBut0_2.png
    assets/data/JellyBut0_3.png
    assets/data/JellyBut0_4.png
    assets/data/JellyBut0_5.png
    assets/data/JellyBut1.png
    assets/data/JellyBut2.png
    assets/data/JellyBut3.png
    assets/data/JellyInfo_0.png
    assets/data/JellyInfo_1.png
    assets/data/JellyInfo_2.png
    assets/data/JellyInfo_3.png
    assets/data/JellyInfo_4.png
    assets/data/JellyInfo_5.png
    assets/data/JellyLV_0.png
    assets/data/JellyLV_1.png
    assets/data/JellyLV_2.png
    ... and 170 more

REMOVED art (0)
    none

REDRAWN (43)
    assets/data/JellyBG_0.png  [23,460 -> 14,818 bytes]
    assets/data/JellyCellBG.png  [826 -> 2,083 bytes]
    assets/data/MTXshopPica5.png  [22,886 -> 19,929 bytes]
    assets/data/MfaceT175.png  [107 -> 1,198 bytes]
    assets/data/MfaceT176.png  [107 -> 1,151 bytes]
    assets/data/MfaceT177.png  [107 -> 1,344 bytes]
    assets/data/PachiShopICON72.png  [144 -> 1,179 bytes]
    assets/data/ban_g.png  [43,563 -> 43,825 bytes]
    assets/data/behaviors.mbs  [55,816 -> 55,907 bytes]
    assets/data/resources.mbs  [61,063 -> 61,405 bytes]
    assets/data/scene-151.mbs  (uAquaB2)  [621 -> 638 bytes]
    assets/data/scene-152.mbs  (uAquaB3)  [671 -> 687 bytes]
    assets/data/scene-153.mbs  (uAquaB4)  [661 -> 679 bytes]
    assets/data/scene-154.mbs  (uAquaB5)  [633 -> 701 bytes]
    assets/graphics/1x/font-107.fnt  [1,434 -> 1,460 bytes]
    assets/graphics/1x/font-107.png  [6,624 -> 6,765 bytes]
    assets/graphics/1x/font-151.fnt  [1,514 -> 1,541 bytes]
    assets/graphics/1x/font-151.png  [9,726 -> 9,772 bytes]
    assets/graphics/1x/font-244.fnt  [1,468 -> 1,495 bytes]
    assets/graphics/1x/font-244.png  [14,821 -> 15,187 bytes]
    assets/graphics/1x/font-319.fnt  [1,848 -> 1,867 bytes]
    assets/graphics/1x/font-319.png  [7,187 -> 7,309 bytes]
    assets/graphics/1x/font-33.fnt  [2,134 -> 2,155 bytes]
    assets/graphics/1x/font-33.png  [14,863 -> 14,971 bytes]
    assets/graphics/1x/font-336.fnt  [2,202 -> 2,217 bytes]
    assets/graphics/1x/font-336.png  [41,101 -> 41,509 bytes]
    assets/graphics/1x/font-472.fnt  [2,865 -> 2,918 bytes]
    assets/graphics/1x/font-472.png  [36,705 -> 37,390 bytes]
    assets/graphics/1x/font-496.fnt  [2,000 -> 2,034 bytes]
    assets/graphics/1x/font-496.png  [114,270 -> 115,884 bytes]
    assets/graphics/1x/font-628.fnt  [2,565 -> 2,704 bytes]
    assets/graphics/1x/font-746.fnt  [2,339 -> 2,624 bytes]
    assets/graphics/1x/font-746.png  [105,229 -> 118,874 bytes]
    assets/graphics/1x/font-749.fnt  [616 -> 634 bytes]
    assets/graphics/1x/font-749.png  [2,252 -> 2,270 bytes]
    assets/graphics/1x/font-784.fnt  [913 -> 1,479 bytes]
    assets/graphics/1x/font-784.png  [38,486 -> 61,995 bytes]
    assets/graphics/1x/font-80.fnt  [1,423 -> 1,446 bytes]
    assets/graphics/1x/font-80.png  [9,743 -> 9,844 bytes]
    assets/graphics/1x/font-95.fnt  [2,143 -> 2,219 bytes]
    ... and 3 more

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (19)
    JellyOp                      72
    JellyUpg                     50
    font-                        27
    JellyLV_                     9
    JellyUnit                    9
    JellyBullet                  8
    SummSt                       8
    JellyBG_                     6
    JellyBut0_                   6
    JellyInfo_                   6
    JellySq0_                    6
    JellySq1_                    6
    JellyUpgBG_                  6
    scene-                       4
    EquipmentHats                3
    JellyBut                     3
    sprite-2-                    3
    MfaceT                       3
    sprite-32-                   2

unchanged: 18411
```

## 5. MAPS -- which places changed, and what they look like now

1 of 161 maps changed.

### uAquaB5

- 1 actor(s) added: Scenery3 3
- regions 3 -> 4

