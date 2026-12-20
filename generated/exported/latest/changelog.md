# 1.26 -> 1.27

Written 2026-12-19 15:15:14.

Compared using **re-derived from the archived bundles with today's code**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.26 | `f523d810d22b` | 27363209 | 2026-12-14 14:09:37 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |
| 1.27 | `1692c575e909` | 27513843 | 2026-12-19 09:56:49 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.26 -> 1.27

    (the manifests were extracted as f523d810d22b and 1692c575e909)

NEW sections (0)
    none

REMOVED sections (1)
    _customblocks.event_shop_rotation

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (16)
    CardsHideStats: 122 -> 136 entries (+14)
    GemPopupBundleMessages: 65 -> 66 entries (+1)
    GiftCodes: 5 -> 6 entries (+1)
    ImgInstCards: 69 -> 70 entries (+1)
    MonsterDrops: 383 -> 384 entries (+1)
    RG_KillReq: 32 -> 39 entries (+7)
    SlabItemSort: 1982 -> 1983 entries (+1)
    TournyRewards: 6 -> 7 entries (+1)
    TournyStuff: 43 -> 46 entries (+3)
    _assets: 19259 -> 19289 entries (+30)
    _customblocks: 340 -> 341 entries (+1)
    _grants: 452 -> 453 entries (+1)
    _server_vars: 80 -> 81 entries (+1)
    scripts.ItemDefinitions: 524 -> 525 entries (+1)
    scripts.ItemDefinitions6: 526 -> 533 entries (+7)
    scripts.MonsterDefinitions: 433 -> 434 entries (+1)

```

## Data

**84** of 794 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Daily Gift Code](changelog/data/DailyGiftCodeRepo.md) | Account/Daily Gifts | 1 added |
| [Friend Bonus History](changelog/data/FriendBonusHistoryRepo.md) | Account/Friends | 1 changed |
| [Friend Curve Run](changelog/data/FriendCurveRunRepo.md) | Account/Friends | 1 changed |
| [Limited Specials History](changelog/data/LimitedSpecialsHistoryRepo.md) | Account/Gem Shop | 1 changed |
| [Limited Specials Listing](changelog/data/LimitedSpecialsListingRepo.md) | Account/Gem Shop | 4 changed |
| [Companion](changelog/data/CompanionRepo.md) | Account/Pets | 2 changed |
| [Card Pack Entry](changelog/data/CardPackEntryRepo.md) | Cards/Card Packs | 4 changed |
| [Card Pack Facts](changelog/data/CardPackFacts.md) | Cards/Card Packs | 520 changed |
| [Card Chance](changelog/data/CardChanceRepo.md) | Cards | 1 added, 1 changed |
| [Card](changelog/data/CardRepo.md) | Cards | 1 added |
| [Class Drop](changelog/data/ClassDropRepo.md) | Enemies | 4 added |
| [Class Roll Drops](changelog/data/ClassRollDropsRepo.md) | Enemies | 2 changed |
| [Enemy Entry](changelog/data/EnemyEntryRepo.md) | Enemies | 1 added, 6 changed |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 1 added, 7 changed |
| [Monster Drop](changelog/data/MonsterDropRepo.md) | Enemies | 1 added |
| [Monster Map](changelog/data/MonsterMapRepo.md) | Enemies | 1 changed |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 1 added, 6 changed |
| [Event Shop Upgrade](changelog/data/EventShopUpgradeRepo.md) | Events/Event Shop | 5 added, 2 changed |
| [Event Box Drop](changelog/data/EventBoxDropRepo.md) | Events | 1 changed |
| [Event Box Facts](changelog/data/EventBoxFacts.md) | Events | 6 added, 61 changed |
| [Event Box Idle Table](changelog/data/EventBoxIdleTableRepo.md) | Events | 1 changed |
| [Event Box Table](changelog/data/EventBoxTableRepo.md) | Events | 1 changed |
| [Event Minigame Prize Facts](changelog/data/EventMinigamePrizeFacts.md) | Events | 17 changed |
| [Event Pet History](changelog/data/EventPetHistoryRepo.md) | Events | 2 changed |
| [Event Shop History](changelog/data/EventShopHistoryRepo.md) | Events | 5 added, 7 changed |
| [Event Shop Lineup](changelog/data/EventShopLineupRepo.md) | Events | 12 changed |
| [Running Event Facts](changelog/data/RunningEventFacts.md) | Events | 1 changed |
| [Map Exit](changelog/data/MapExitRepo.md) | General/Maps | 1 changed |
| [Map Layout](changelog/data/MapLayoutRepo.md) | General/Maps | 1 changed |
| [Map Portal](changelog/data/MapPortalRepo.md) | General/Maps | 1 changed |
| [Map](changelog/data/MapRepo.md) | General/Maps | 1 changed |
| [Scene Picture](changelog/data/ScenePictureRepo.md) | General/Maps | 1 removed |
| [Card Entry](changelog/data/CardEntryRepo.md) | Items | 1 added |
| [Det Drops](changelog/data/DetDropsRepo.md) | Items | 2 added |
| [Item Code Grant](changelog/data/ItemCodeGrantRepo.md) | Items | 3 added, 4 removed, 1 changed |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Items | 8 added, 5 changed |
| [Item Entry](changelog/data/ItemEntryRepo.md) | Items | 8 added |
| [Item](changelog/data/ItemRepo.md) | Items | 8 added, 6 changed |
| [Item Source Entry](changelog/data/ItemSourceEntryRepo.md) | Items | 21 added, 1 removed |
| [Item Source](changelog/data/ItemSourceRepo.md) | Items | 4 added, 1 changed |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Items | 8 added, 1 changed |
| [Timely Source](changelog/data/TimelySourceRepo.md) | Items | 10 added, 18 changed |
| [Worn Item](changelog/data/WornItemRepo.md) | Items | 4 added, 6 changed |
| [Dialogue Line](changelog/data/DialogueLineRepo.md) | NPCs | 2 changed |
| [Asset](changelog/data/AssetRepo.md) | Plumbing/Assets | 30 added, 66 changed |
| [Bonus Entry](changelog/data/BonusEntryRepo.md) | Plumbing/Bonus Index | 22 added, 2 removed, 8 changed |
| [Stat Bonus](changelog/data/StatBonusRepo.md) | Plumbing/Bonus Index | 2 added, 30 changed |
| [Stat List](changelog/data/StatListRepo.md) | Plumbing/Bonus Index | 21 changed |
| [Rando List](changelog/data/RandoListRepo.md) | Plumbing/Game Lists | 1 changed |
| [Cost Rule](changelog/data/CostRuleRepo.md) | Plumbing/Rules | 5 changed |
| [Upgrade Caps Facts](changelog/data/UpgradeCapsFacts.md) | Plumbing/Rules | 1 changed |
| [Server Var](changelog/data/ServerVarRepo.md) | Plumbing/Server | 1 added, 80 changed |
| [Tournament Division Points](changelog/data/TournamentDivisionPointsRepo.md) | Plumbing/Server | 3 changed |
| [Tournament Level Up](changelog/data/TournamentLevelUpRepo.md) | Plumbing/Server | 5 changed |
| [Tournament Raid Lineup](changelog/data/TournamentRaidLineupRepo.md) | Plumbing/Server | 10 changed |
| [Tournament Raid Loot](changelog/data/TournamentRaidLootRepo.md) | Plumbing/Server | 6 changed |
| [Tournament Shop Item](changelog/data/TournamentShopItemRepo.md) | Plumbing/Server | 5 changed |
| [Display Name](changelog/data/DisplayNameRepo.md) | Plumbing/Text | 10 added, 5 changed |
| [Font Glyph](changelog/data/FontGlyphRepo.md) | Plumbing/Text | 13 added, 8 changed |
| [Anvil Recipe](changelog/data/AnvilRecipeRepo.md) | World 1/Anvil | 1 changed |
| [Arcade Bonus](changelog/data/ArcadeBonus.md) | World 2/Arcade | 1 changed |
| [Arcade Bonus](changelog/data/ArcadeBonusRepo.md) | World 2/Arcade | 1 changed |
| [Arcade Shop](changelog/data/ArcadeShop.md) | World 2/Arcade | 1 changed |
| [Arcade Shop Bonus](changelog/data/ArcadeShopBonusRepo.md) | World 2/Arcade | 1 changed |
| [Arcade Shop Max Bonus](changelog/data/ArcadeShopMaxBonus.md) | World 2/Arcade | 1 changed |
| [Arcade Shop Max Bonus Owned](changelog/data/ArcadeShopMaxBonusOwned.md) | World 2/Arcade | 1 changed |
| [Arcade Shop Step](changelog/data/ArcadeShopStepRepo.md) | World 2/Arcade | 2 changed |
| [Arcade Shop Step Value](changelog/data/ArcadeShopStepValue.md) | World 2/Arcade | 2 changed |
| [Arcade Shop Step With Companion](changelog/data/ArcadeShopStepWithCompanion.md) | World 2/Arcade | 2 changed |
| [Arcade Shop Steps](changelog/data/ArcadeShopStepsRepo.md) | World 2/Arcade | 1 changed |
| [Arcade Shop Top Bonus](changelog/data/ArcadeShopTopBonus.md) | World 2/Arcade | 1 changed |
| [Hat Rack Hat](changelog/data/HatRackHatRepo.md) | World 3/Hat Rack | 1 added |
| [Cape Vine Rules Facts](changelog/data/CapeVineRulesFacts.md) | World 4/Cape Vine | 1 changed |
| [Minor Link](changelog/data/MinorLinkRepo.md) | World 5/Divinity | 1 changed |
| [Sailing Artifact](changelog/data/SailingArtifactRepo.md) | World 5/Sailing/Artifacts | 1 changed |
| [Slab Item Order](changelog/data/SlabItemOrderRepo.md) | World 5/The Slab | 1 added, 6 changed |
| [Outpost Listing](changelog/data/OutpostListingRepo.md) | World 6/Royal Armory | 7 changed |
| [Royal Outpost](changelog/data/RoyalOutpostRepo.md) | World 6/Royal Armory | 7 changed |
| [Royal Resource](changelog/data/RoyalResourceRepo.md) | World 6/Royal Armory | 2 changed |
| [Nametag Deposit Facts](changelog/data/NametagDepositFacts.md) | World 7/Gallery | 5 changed |
| [Menagerie Mission](changelog/data/MenagerieMissionRepo.md) | World 7/Luminous Menagerie | 1 changed |
| [Research Grid Bonus](changelog/data/ResearchGridBonusRepo.md) | World 7/Research | 1 added, 1 removed |
| [Sushi](changelog/data/Sushi.md) | World 7/Sushi Station | 1 changed |
| [Sushi](changelog/data/SushiRepo.md) | World 7/Sushi Station | 1 changed |

## Logic

**18** functions changed, 1818 rules unchanged. 34 of 98 changes read as prose, 9 in rules shown whole.

| Function | What changed |
| --- | --- |
| [ActionBlock](changelog/logic/ActionBlock.md) | 1 changed |
| [ArbitraryCode](changelog/logic/ArbitraryCode.md) | 2 changed |
| [ArcadeBonus](changelog/logic/ArcadeBonus.md) | 1 changed |
| [Dreamstuff](changelog/logic/Dreamstuff.md) | 1 changed |
| [ExpMulti](changelog/logic/ExpMulti.md) | 1 changed |
| [Gallery](changelog/logic/Gallery.md) | 1 changed |
| [GamingStatType](changelog/logic/GamingStatType.md) | 1 changed |
| [OreMunch](changelog/logic/OreMunch.md) | 2 changed |
| [RandomEvent](changelog/logic/RandomEvent.md) | 1 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 2 changed |
| [RunCodeOfType](changelog/logic/RunCodeOfType.md) | 2 added, 8 changed |
| [Sailing](changelog/logic/Sailing.md) | 1 changed |
| [SkillStats](changelog/logic/SkillStats.md) | 1 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 2 changed |
| [TalentCalc](changelog/logic/TalentCalc.md) | 1 changed |
| [Thingies](changelog/logic/Thingies.md) | 2 changed |
| [eventStatus](changelog/logic/eventStatus.md) | 1 changed |
| [performETCaction](changelog/logic/performETCaction.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.26 -> 1.27

NEW art (30)
    assets/data/2CardsY26.png  (Giftmas Snowman Friend Card)
    assets/data/CardsY26.png  (Giftmas Snowman Friend Card)
    assets/data/EquipmentHats153.png  (Comfy Fur Hat)
    assets/data/EquipmentHats153_x1.png
    assets/data/EquipmentHats154.png  (Bronze Tournament Honker)
    assets/data/EquipmentHats154_x1.png
    assets/data/EquipmentHats155.png  (Silver Tournament Honker)
    assets/data/EquipmentHats155_x1.png
    assets/data/EquipmentHats156.png  (Gold Tournament Honker)
    assets/data/EquipmentHats156_x1.png
    assets/data/EquipmentNametag46.png  (Wreath Nametag)
    assets/data/EquipmentNametag46_x1.png
    assets/data/EquipmentNametagReplica46.png  (Wreath Nametag)
    assets/data/EquipmentNametagReplica46_x1.png
    assets/data/EventShopBuy72.png
    assets/data/EventShopBuy73.png
    assets/data/EventShopBuy74.png
    assets/data/EventShopBuy75.png
    assets/data/EventShopBuy76.png
    assets/data/NametagLeft_46.png
    assets/data/NametagMiddle_46.png
    assets/data/NametagRight_46.png
    assets/data/ban_r.png
    assets/data/playerselect15.png
    assets/data/playerselect16.png
    assets/data/playerselect17.png
    assets/data/playerselect18.png
    assets/data/playerselect19.png
    assets/data/playerselect20.png
    assets/data/xmasEvent5.png  (Giftmas Snowman Friend)

REMOVED art (0)
    none

REDRAWN (62)
    assets/data/CardBanner10.png  [3,325 -> 4,345 bytes]
    assets/data/CardBanner12.png  [2,267 -> 2,725 bytes]
    assets/data/CardBanner13.png  [2,259 -> 2,405 bytes]
    assets/data/EventShop.png  [16,835 -> 16,115 bytes]
    assets/data/EventShopBuy68.png  [106 -> 1,006 bytes]
    assets/data/EventShopBuy69.png  [106 -> 1,046 bytes]
    assets/data/EventShopBuy70.png  [106 -> 1,431 bytes]
    assets/data/EventShopBuy71.png  [106 -> 926 bytes]
    assets/data/HourlyWinBG.png  [8,633 -> 10,513 bytes]
    assets/data/HourlyWinBGb.png  [1,543 -> 1,541 bytes]
    assets/data/MenaIconO24.png  [107 -> 1,196 bytes]
    assets/data/MenaIconY33.png  [107 -> 1,324 bytes]
    assets/data/MenaIconY34.png  [1,324 -> 107 bytes]
    assets/data/NewStuffDispE.png  [23,307 -> 22,986 bytes]
    assets/data/PlatE10.png  [74,062 -> 71,645 bytes]
    assets/data/PlatE13.png  [120,824 -> 124,299 bytes]
    assets/data/PrizeCard0.png  [33,055 -> 52,706 bytes]
    assets/data/PrizeCard1.png  [2,271 -> 2,751 bytes]
    assets/data/PrizeCardWin0.png  [362 -> 985 bytes]
    assets/data/PrizeCardWin1.png  [453 -> 613 bytes]
    assets/data/PrizeCardWin2.png  [548 -> 787 bytes]
    assets/data/PrizeCardWin3.png  [544 -> 722 bytes]
    assets/data/PrizeCardWin4.png  [741 -> 700 bytes]
    assets/data/PrizeCardWin5.png  [516 -> 827 bytes]
    assets/data/PrizeCardWin6.png  [918 -> 772 bytes]
    assets/data/PrizeCardWin7.png  [901 -> 786 bytes]
    assets/data/PrizeCardWin8.png  [679 -> 677 bytes]
    assets/data/PrizeCardWin9.png  [870 -> 106 bytes]
    assets/data/WheelInfo.png  [8,386 -> 5,488 bytes]
    assets/data/WheelPrizes.png  [33,727 -> 32,293 bytes]
    assets/data/menubutE.png  [1,517 -> 1,645 bytes]
    assets/data/resources.mbs  [63,217 -> 63,264 bytes]
    assets/data/scene-11.mbs  (MininggE)  [719 -> 739 bytes]
    assets/data/scene-13.mbs  (GrasslandsB)  [930 -> 934 bytes]
    assets/data/scene-29.mbs  (zDesertaTown)  [1,413 -> 1,419 bytes]
    assets/data/scene-3.mbs  (GrasslandaTown)  [1,326 -> 1,324 bytes]
    assets/data/scene-9.mbs  (MininggD)  [719 -> 745 bytes]
    assets/graphics/1x/font-101.png  [140,823 -> 140,907 bytes]
    assets/graphics/1x/font-106.fnt  [1,624 -> 1,623 bytes]
    assets/graphics/1x/font-109.fnt  [3,046 -> 3,113 bytes]
    ... and 22 more

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (12)
    font-                        19
    PrizeCardWin                 10
    EventShopBuy                 9
    playerselect                 6
    scene-                       5
    EquipmentHats                4
    CardBanner                   3
    sprite-673-                  3
    MenaIconY                    2
    PlatE                        2
    PrizeCard                    2
    sprite-32-                   2

unchanged: 19197
```

## 5. MAPS -- which places changed, and what they look like now

3 of 169 maps changed.

### GrasslandaTown

- 2 actor(s) changed:
  - NPCs 18: x 293 -> 275; y 269 -> 282
  - Scenery3 20: the code sizes it 2, 2 -> -; x 386 -> 398; y 203 -> 188

### Miningz1

- actors the code makes 1 -> 2

### Miningz3

- nothing that is drawn: createdFromCode differ

