# 1.23b -> 1.24

Written 2026-10-22 16:09:45.

Compared using **at-the-time artefacts, as each capture recorded them**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.23b | `96da128969ea` | -- | 2026-10-22 14:19:44 | 20 | at capture |
| 1.24 | `6a2fb3bbae93` | -- | 2026-10-22 14:37:19 | 20 | at capture |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.23b -> 1.24

    (the manifests were extracted as 96da128969ea and 6a2fb3bbae93)

NEW sections (3)
    _customblocks.event_box_drop
    _customblocks.jelly_rules
    _customblocks.tiny_cog_roll

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (13)
    CompanionDB: 178 -> 179 entries (+1)
    GemPopupBundleMessages: 61 -> 62 entries (+1)
    IDforETCbonus: 107 -> 108 entries (+1)
    ImgInstCards: 68 -> 69 entries (+1)
    MonsterDrops: 367 -> 369 entries (+2)
    Research: 63 -> 64 entries (+1)
    SlabItemSort: 1931 -> 1935 entries (+4)
    TournyRewards: 5 -> 6 entries (+1)
    _assets: 18850 -> 18894 entries (+44)
    _customblocks: 265 -> 262 entries (-3)
    _grants: 432 -> 443 entries (+11)
    scripts.ItemDefinitions6: 500 -> 509 entries (+9)
    scripts.MonsterDefinitions: 415 -> 417 entries (+2)

```

## Data

**56** of 485 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Friend Bonus History](changelog/data/FriendBonusHistoryRepo.md) | Account/Friends | 1 changed |
| [Gem Shop Item](changelog/data/GemShopItemRepo.md) | Account/Gem Shop | 8 changed |
| [Limited Specials History](changelog/data/LimitedSpecialsHistoryRepo.md) | Account/Gem Shop | 1 added, 1 changed |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Account/Pets | 2 changed |
| [Companion](changelog/data/CompanionRepo.md) | Account/Pets | 1 added, 7 changed |
| [Tournament Raid Names Record Facts](changelog/data/TournamentRaidNamesRecordFacts.md) | Account/Tournament | 1 changed |
| [Card](changelog/data/CardRepo.md) | Cards | 1 added, 1 changed |
| [Drop Table Source](changelog/data/DropTableSourceRepo.md) | Enemies | 2 changed |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 2 added, 1 changed |
| [Monster Drop](changelog/data/MonsterDropRepo.md) | Enemies | 2 added, 1 changed |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 2 added, 1 changed |
| [Scene Spawn Facts](changelog/data/SceneSpawnFacts.md) | Enemies | 1 removed |
| [Event Shop Upgrade](changelog/data/EventShopUpgradeRepo.md) | Events/Event Shop | 12 added, 1 changed |
| [Event Box Drop](changelog/data/EventBoxDropRepo.md) | Events | removed whole, 1 rows |
| [Event Box Facts](changelog/data/EventBoxFacts.md) | Events | 12 added, 44 changed |
| [Event Box Table](changelog/data/EventBoxTableRepo.md) | Events | 1 changed |
| [Event Minigame Prize Facts](changelog/data/EventMinigamePrizeFacts.md) | Events | 12 changed |
| [Event Pet History](changelog/data/EventPetHistoryRepo.md) | Events | 1 added, 2 changed |
| [Event Shop History](changelog/data/EventShopHistoryRepo.md) | Events | 11 added, 1 changed |
| [Event Shop Lineup](changelog/data/EventShopLineupRepo.md) | Events | 12 changed |
| [Running Event Facts](changelog/data/RunningEventFacts.md) | Events | 1 changed |
| [Map Layout](changelog/data/MapLayoutRepo.md) | General/Maps | 1 changed |
| [Scene Monster](changelog/data/SceneMonsterRepo.md) | General/Maps | 1 removed |
| [Scene Picture](changelog/data/ScenePictureRepo.md) | General/Maps | 1 added, 2 removed |
| [Det Drops](changelog/data/DetDropsRepo.md) | Items | 3 added, 20 changed |
| [Etc Bonus](changelog/data/EtcBonusRepo.md) | Items | 1 added |
| [Item Code Grant](changelog/data/ItemCodeGrantRepo.md) | Items | 5 added, 2 removed, 2 changed |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Items | 9 added, 2 changed |
| [Item](changelog/data/ItemRepo.md) | Items | 9 added, 3 changed |
| [Item Source](changelog/data/ItemSourceRepo.md) | Items | 8 added, 1 removed, 55 changed |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Items | 9 added, 2 changed |
| [Timely Source](changelog/data/TimelySourceRepo.md) | Items | 7 added, 22 changed |
| [Dialogue Line](changelog/data/DialogueLineRepo.md) | NPCs | 2 added, 1 changed |
| [Asset](changelog/data/AssetRepo.md) | Plumbing/Assets | 44 added, 36 changed |
| [Stat Bonus](changelog/data/StatBonusRepo.md) | Plumbing/Bonus Index | removed whole, 742 rows |
| [Behaviour](changelog/data/BehaviourRepo.md) | Plumbing/Game Lists | 1 changed |
| [Rando List](changelog/data/RandoListRepo.md) | Plumbing/Game Lists | 1 changed |
| [Cost Rule](changelog/data/CostRuleRepo.md) | Plumbing/Rules | 2 changed |
| [Display Name](changelog/data/DisplayNameRepo.md) | Plumbing/Text | 12 added, 5 changed |
| [Font Glyph](changelog/data/FontGlyphRepo.md) | Plumbing/Text | 4 added, 7 changed |
| [Anvil Recipe Source](changelog/data/AnvilRecipeSourceRepo.md) | World 1/Anvil | 1 changed |
| [Killroy Skull Shop](changelog/data/KillroySkullShopRepo.md) | World 2/Killroy/Skull Shop | 1 changed |
| [Tiny Cog Bonus Facts](changelog/data/TinyCogBonusFacts.md) | World 3/Construction | removed whole, 33 rows |
| [Tiny Cog Roll Facts](changelog/data/TinyCogRollFacts.md) | World 3/Construction | removed whole, 1 rows |
| [Slab Item Order](changelog/data/SlabItemOrderRepo.md) | World 5/The Slab | 4 added, 1538 changed |
| [Jelly Cell](changelog/data/JellyCellRepo.md) | World 7/Jelly Operation | removed whole, 9 rows |
| [Jelly Fever Facts](changelog/data/JellyFeverFacts.md) | World 7/Jelly Operation | 1 changed |
| [Jelly Rules Facts](changelog/data/JellyRulesFacts.md) | World 7/Jelly Operation | removed whole, 1 rows |
| [Jelly Upgrade Fill](changelog/data/JellyUpgradeFillRepo.md) | World 7/Jelly Operation | removed whole, 10 rows |
| [Menagerie Unlock](changelog/data/MenagerieUnlockRepo.md) | World 7/Luminous Menagerie | 1 changed |
| [Minehead Opponent](changelog/data/MineheadOpponentRepo.md) | World 7/Minehead | 1 changed |
| [Minehead Upgrade Fill](changelog/data/MineheadUpgradeFillRepo.md) | World 7/Minehead | removed whole, 9 rows |
| [Minehead Upgrade](changelog/data/MineheadUpgradeRepo.md) | World 7/Minehead | removed whole, 30 rows |
| [Sushi Station Upgrade](changelog/data/SushiStationUpgradeRepo.md) | World 7/Sushi Station | removed whole, 46 rows |
| [Sushi Upgrade Fills](changelog/data/SushiUpgradeFillsRepo.md) | World 7/Sushi Station | removed whole, 22 rows |
| [Tesseract Rules](changelog/data/TesseractRulesRepo.md) | World 7/Tesseract | 1 changed |

## Logic

**14** functions changed, 1765 rules unchanged. 21 of 43 changes read as prose, 12 in rules shown whole.

| Function | What changed |
| --- | --- |
| [ArcaneType](changelog/logic/ArcaneType.md) | 1 changed |
| [Bubbastuff](changelog/logic/Bubbastuff.md) | 2 changed |
| [DamageDealed](changelog/logic/DamageDealed.md) | 1 changed |
| [ExpMulti](changelog/logic/ExpMulti.md) | 1 changed |
| [JellyOperation](changelog/logic/JellyOperation.md) | 4 changed |
| [MenagerieStuff](changelog/logic/MenagerieStuff.md) | 1 added, 8 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 2 changed |
| [RunCodeOfType](changelog/logic/RunCodeOfType.md) | 2 added, 7 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 1 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 1 changed |
| [Summoning](changelog/logic/Summoning.md) | 1 added, 1 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 1 changed |
| [Thingies](changelog/logic/Thingies.md) | 2 changed |
| [eventStatus](changelog/logic/eventStatus.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.23b -> 1.24

NEW art (44)
    assets/data/2CardsY25.png  (Halloween Grave Card)
    assets/data/CardsY25.png  (Halloween Grave Card)
    assets/data/EquipmentHats145.png  (Witch Hat)
    assets/data/EquipmentHats145_x1.png
    assets/data/EquipmentHats146.png  (Stiltmole Mask)
    assets/data/EquipmentHats146_x1.png
    assets/data/EquipmentHats147.png  (Warlock Hat)
    assets/data/EquipmentHats147_x1.png
    assets/data/EquipmentHats148.png  (Bronze Tournament Conehead)
    assets/data/EquipmentHats148_x1.png
    assets/data/EquipmentHats149.png  (Silver Tournament Conehead)
    assets/data/EquipmentHats149_x1.png
    assets/data/EquipmentHats150.png  (Gold Tournament Conehead)
    assets/data/EquipmentHats150_x1.png
    assets/data/EquipmentNametag44.png  (Spooky Scary Nametag)
    assets/data/EquipmentNametag44_x1.png
    assets/data/EquipmentNametagReplica44.png  (Spooky Scary Nametag)
    assets/data/EquipmentNametagReplica44_x1.png
    assets/data/EventShopBuy58.png
    assets/data/EventShopBuy59.png
    assets/data/EventShopBuy60.png
    assets/data/EventShopBuy61.png
    assets/data/EventShopBuy62.png
    assets/data/EventShopBuy63.png
    assets/data/EventShopBuy64.png
    assets/data/EventShopBuy65.png
    assets/data/EventShopBuy66.png
    assets/data/EventShopBuy67.png
    assets/data/EventShopBuy68.png
    assets/data/EventShopBuy69.png
    assets/data/EventShopBuy70.png
    assets/data/EventShopBuy71.png
    assets/data/NametagLeft_44.png
    assets/data/NametagMiddle_44.png
    assets/data/NametagRight_44.png
    assets/data/Plat144_2.png
    assets/data/TournyMatchBG3_0.png
    assets/data/TournyMatchBG3_1.png
    assets/data/TournyMatchBG4_0.png
    assets/data/TournyMatchBG4_1.png
    ... and 4 more

REMOVED art (0)
    none

REDRAWN (33)
    assets/data/EventShop.png  [13,912 -> 16,835 bytes]
    assets/data/EventShopBuy56.png  [106 -> 1,070 bytes]
    assets/data/EventShopBuy57.png  [106 -> 973 bytes]
    assets/data/EventWheel_0.png  [18,170 -> 21,064 bytes]
    assets/data/EventWheel_1.png  [18,520 -> 13,518 bytes]
    assets/data/HourlyWinBG.png  [8,642 -> 8,633 bytes]
    assets/data/HourlyWinBGb.png  [1,570 -> 1,543 bytes]
    assets/data/MTXshopPica5.png  [20,181 -> 18,516 bytes]
    assets/data/NewStuffDispE.png  [24,080 -> 23,307 bytes]
    assets/data/PlatE10.png  [73,342 -> 74,062 bytes]
    assets/data/PlatE13.png  [97,387 -> 120,824 bytes]
    assets/data/Quest79_x1.png  [1,011 -> 1,000 bytes]
    assets/data/TournyMatchBG2_0.png  [21,759 -> 38,676 bytes]
    assets/data/TournyMatchBG2_1.png  [17,764 -> 34,204 bytes]
    assets/data/WheelInfo.png  [5,635 -> 8,386 bytes]
    assets/data/WheelPrizes.png  [32,730 -> 33,727 bytes]
    assets/data/behaviors.mbs  [56,328 -> 56,329 bytes]
    assets/data/menubutE.png  [1,535 -> 1,517 bytes]
    assets/data/resources.mbs  [61,879 -> 61,932 bytes]
    assets/data/scene-3.mbs  (GrasslandaTown)
    assets/graphics/1x/font-106.fnt
    assets/graphics/1x/font-106.png  [78,639 -> 84,113 bytes]
    assets/graphics/1x/font-591.fnt  [1,706 -> 1,704 bytes]
    assets/graphics/1x/font-591.png  [35,696 -> 37,719 bytes]
    assets/graphics/1x/font-628.fnt  [2,704 -> 2,767 bytes]
    assets/graphics/1x/font-628.png  [116,650 -> 117,218 bytes]
    assets/graphics/1x/font-726.png  [59,841 -> 59,931 bytes]
    assets/graphics/1x/font-750.fnt  [5,538 -> 5,560 bytes]
    assets/graphics/1x/font-750.png  [311,811 -> 316,747 bytes]
    assets/graphics/1x/sprite-32-0.png  (Helmet)  [30,440 -> 31,479 bytes]
    assets/graphics/1x/sprite-32-1.png  (Helmet)  [28,280 -> 29,221 bytes]
    assets/graphics/1x/sprite-673-53.png  (Scenery3)  [325 -> 377 bytes]
    assets/graphics/1x/sprite-673-54.png  (Scenery3)  [371 -> 443 bytes]

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (11)
    EventShopBuy                 16
    font-                        9
    EquipmentHats                6
    TournyMatchBG3_              2
    TournyMatchBG4_              2
    sprite-2-                    2
    EventWheel_                  2
    PlatE                        2
    TournyMatchBG2_              2
    sprite-32-                   2
    sprite-673-                  2

unchanged: 18817
```

## 5. MAPS -- which places changed, and what they look like now

1 of 162 maps changed.

### GrasslandaTown

- 2 actor(s) changed:
  - NPCs 18: x 254 -> 258; y 273 -> 269
  - Scenery3 20 (Event_cardo -> Wheelz): y 191 -> 203
- actors the code makes 6 -> 5

457,049 pixels differ.

![GrasslandaTown before](changelog/maps/GrasslandaTown.before.png)

![GrasslandaTown after](changelog/maps/GrasslandaTown.after.png)

![GrasslandaTown what moved](changelog/maps/GrasslandaTown.moved.png)

