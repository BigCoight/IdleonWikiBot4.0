# 1.25 -> 1.26

Written 2026-12-14 14:47:58.

Compared using **re-derived from the archived bundles with today's code**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.25 | `0e47e87bbe36` | 26365625 | 2026-11-02 14:10:53 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |
| 1.26 | `f523d810d22b` | 27363209 | 2026-12-14 14:09:37 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.25 -> 1.26

    (the manifests were extracted as 0e47e87bbe36 and f523d810d22b)

NEW sections (7)
    GiftCodes
    GiftsPlushies
    GiftsSets
    OreMunch
    ResourceFund
    ResourceFundInfo
    _customblocks.tiny_cog_bonus

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (22)
    CardStuff: 13 -> 14 entries (+1)
    CompanionDB: 179 -> 180 entries (+1)
    GemPopupBundleMessages: 63 -> 65 entries (+2)
    IDforCardSETbonus: 13 -> 14 entries (+1)
    IDforETCbonus: 108 -> 112 entries (+4)
    MonsterDrops: 369 -> 383 entries (+14)
    Research: 64 -> 65 entries (+1)
    SlabItemSort: 1938 -> 1982 entries (+44)
    _assets: 18910 -> 19259 entries (+349)
    _behaviours: 250 -> 257 entries (+7)
    _customblocks: 311 -> 310 entries (-1)
    _fonts: 94 -> 95 entries (+1)
    _gameattributes: 255 -> 258 entries (+3)
    _grants: 445 -> 452 entries (+7)
    _maps: 162 -> 169 entries (+7)
    _resources: 697 -> 700 entries (+3)
    _savekeys: 176 -> 179 entries (+3)
    _scenes: 162 -> 169 entries (+7)
    scripts.ItemDefinitions: 488 -> 524 entries (+36)
    scripts.ItemDefinitions4: 428 -> 436 entries (+8)
    scripts.ItemDefinitions6: 509 -> 526 entries (+17)
    scripts.MonsterDefinitions: 418 -> 433 entries (+15)

```

## Data

**73** of 570 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Friend Bonus History](changelog/data/FriendBonusHistoryRepo.md) | Account/Friends | 1 changed |
| [Limited Specials History](changelog/data/LimitedSpecialsHistoryRepo.md) | Account/Gem Shop | 1 changed |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Account/Pets | 1 changed |
| [Companion](changelog/data/CompanionRepo.md) | Account/Pets | 1 added |
| [Vault Upgrade](changelog/data/VaultUpgradeRepo.md) | Account/Upgrade Vault | 75 changed |
| [Card Set Bonus](changelog/data/CardSetBonusRepo.md) | Cards/Card Sets | 1 added |
| [Card Set](changelog/data/CardSetRepo.md) | Cards/Card Sets | 3 changed |
| [Card Drop Chance](changelog/data/CardDropChanceRepo.md) | Cards | 14 added |
| [Card](changelog/data/CardRepo.md) | Cards | 14 added, 78 changed |
| [Enemy Nav](changelog/data/EnemyNavRepo.md) | Enemies | 23 added, 29 removed |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 15 added, 5 changed |
| [Map Scene](changelog/data/MapSceneRepo.md) | Enemies | 8 changed |
| [Monster Drop](changelog/data/MonsterDropRepo.md) | Enemies | 14 added |
| [Monster Map](changelog/data/MonsterMapRepo.md) | Enemies | 7 added, 1 removed, 1 changed |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 15 added, 4 changed |
| [Scene Spawn Facts](changelog/data/SceneSpawnFacts.md) | Enemies | 15 added, 2 changed |
| [Tempest Gear](changelog/data/TempestGearRepo.md) | Enemies | 1 changed |
| [Event Box Drop](changelog/data/EventBoxDropRepo.md) | Events | 1 changed |
| [Event Box Facts](changelog/data/EventBoxFacts.md) | Events | 33 changed |
| [Event Pet History](changelog/data/EventPetHistoryRepo.md) | Events | 2 changed |
| [Area Enemy](changelog/data/AreaEnemyRepo.md) | General/Maps | 1 changed |
| [Area Feature](changelog/data/AreaFeatureRepo.md) | General/Maps | 23 added, 1 removed, 2 changed |
| [Area Node](changelog/data/AreaNodeRepo.md) | General/Maps | 15 added, 1 changed |
| [Map Exit](changelog/data/MapExitRepo.md) | General/Maps | 15 added, 2 changed |
| [Map Layout](changelog/data/MapLayoutRepo.md) | General/Maps | 7 added, 3 changed |
| [Map Name](changelog/data/MapNameRepo.md) | General/Maps | 7 added, 5 removed, 1 changed |
| [Map Portal](changelog/data/MapPortalRepo.md) | General/Maps | 7 changed |
| [Map](changelog/data/MapRepo.md) | General/Maps | 7 added, 5 removed, 2 changed |
| [Named Area](changelog/data/NamedAreaRepo.md) | General/Maps | 8 added, 1 removed |
| [Portal Animation](changelog/data/PortalAnimationRepo.md) | General/Maps | 15 added |
| [Scene Monster](changelog/data/SceneMonsterRepo.md) | General/Maps | 15 added |
| [Scene Picture](changelog/data/ScenePictureRepo.md) | General/Maps | 7 added |
| [Skill](changelog/data/SkillRepo.md) | General/Skills | 4 changed |
| [Skilling Node](changelog/data/SkillingNodeRepo.md) | General/Skills | 14 added, 1 changed |
| [Det Drops](changelog/data/DetDropsRepo.md) | Items | 14 added |
| [Etc Bonus](changelog/data/EtcBonusRepo.md) | Items | 4 added |
| [Item Code Grant](changelog/data/ItemCodeGrantRepo.md) | Items | 4 added |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Items | 61 added |
| [Item](changelog/data/ItemRepo.md) | Items | 61 added, 1 changed |
| [Item Source](changelog/data/ItemSourceRepo.md) | Items | 46 added |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Items | 61 added, 1 changed |
| [Timely Source](changelog/data/TimelySourceRepo.md) | Items | 12 changed |
| [Asset](changelog/data/AssetRepo.md) | Plumbing/Assets | 349 added, 131 changed |
| [Stat Bonus](changelog/data/StatBonusRepo.md) | Plumbing/Bonus Index | 56 changed |
| [Behaviour](changelog/data/BehaviourRepo.md) | Plumbing/Game Lists | 7 added, 4 changed |
| [Game Attribute](changelog/data/GameAttributeRepo.md) | Plumbing/Game Lists | 3 added |
| [Rando List](changelog/data/RandoListRepo.md) | Plumbing/Game Lists | 4 changed |
| [Cost Rule](changelog/data/CostRuleRepo.md) | Plumbing/Rules | 9 changed |
| [Upgrade Caps Facts](changelog/data/UpgradeCapsFacts.md) | Plumbing/Rules | 1 changed |
| [Server Var](changelog/data/ServerVarRepo.md) | Plumbing/Server | 80 changed |
| [Tournament Division Points](changelog/data/TournamentDivisionPointsRepo.md) | Plumbing/Server | 3 changed |
| [Tournament Level Up](changelog/data/TournamentLevelUpRepo.md) | Plumbing/Server | 5 changed |
| [Tournament Raid Lineup](changelog/data/TournamentRaidLineupRepo.md) | Plumbing/Server | 10 changed |
| [Tournament Raid Loot](changelog/data/TournamentRaidLootRepo.md) | Plumbing/Server | 6 changed |
| [Tournament Shop Item](changelog/data/TournamentShopItemRepo.md) | Plumbing/Server | 5 changed |
| [Display Name](changelog/data/DisplayNameRepo.md) | Plumbing/Text | 90 added |
| [Font Glyph](changelog/data/FontGlyphRepo.md) | Plumbing/Text | 104 added, 11 changed |
| [Forge Ore](changelog/data/ForgeOreRepo.md) | World 1/Forge | 14 added |
| [Arcade Bonus](changelog/data/ArcadeBonus.md) | World 2/Arcade | 3 added |
| [Arcade Bonus Cost](changelog/data/ArcadeBonusCostRepo.md) | World 2/Arcade | 3 added |
| [Arcade Bonus](changelog/data/ArcadeBonusRepo.md) | World 2/Arcade | 3 added |
| [Tiny Cog Bonus Facts](changelog/data/TinyCogBonusFacts.md) | World 3/Construction | removed whole, 33 rows |
| [Hat Rack Hat](changelog/data/HatRackHatRepo.md) | World 3/Hat Rack | 1 added |
| [Cape Vine Cape](changelog/data/CapeVineCapeRepo.md) | World 4/Cape Vine | 1 added |
| [Cape Vine Rules Facts](changelog/data/CapeVineRulesFacts.md) | World 4/Cape Vine | 1 changed |
| [Rift Bonus](changelog/data/RiftBonus.md) | World 4/Rift | 1 added, 5 changed |
| [Rift Bonus Detail](changelog/data/RiftBonusDetailRepo.md) | World 4/Rift | 1 added, 1 changed |
| [Rift Bonus](changelog/data/RiftBonusRepo.md) | World 4/Rift | 1 added, 5 changed |
| [Rift Level](changelog/data/RiftLevelRepo.md) | World 4/Rift | 6 added, 1 removed |
| [Rift Task](changelog/data/RiftTaskRepo.md) | World 4/Rift | 6 changed |
| [Slab Item Order](changelog/data/SlabItemOrderRepo.md) | World 5/The Slab | 44 added |
| [Slab Rules](changelog/data/SlabRulesRepo.md) | World 5/The Slab | 1 changed |
| [Royal Outpost](changelog/data/RoyalOutpostRepo.md) | World 6/Royal Armory | 7 added |

## Logic

**33** functions changed, 1770 rules unchanged. 65 of 84 changes read as prose, 9 in rules shown whole.

| Function | What changed |
| --- | --- |
| [DailyGifts](changelog/logic/DailyGifts.md) | added whole, 17 rules |
| [OreMunch](changelog/logic/OreMunch.md) | added whole, 9 rules |
| [AFKgainrates](changelog/logic/AFKgainrates.md) | 1 changed |
| [ActionBlock](changelog/logic/ActionBlock.md) | 1 added |
| [ArbitraryCode](changelog/logic/ArbitraryCode.md) | 1 changed |
| [Bubbastuff](changelog/logic/Bubbastuff.md) | 1 changed |
| [CastAttackofID1](changelog/logic/CastAttackofID1.md) | 1 changed |
| [CreateDmgPixel](changelog/logic/CreateDmgPixel.md) | 1 changed |
| [DamageDealed](changelog/logic/DamageDealed.md) | 1 changed |
| [Dreamstuff](changelog/logic/Dreamstuff.md) | 1 changed |
| [DungeonCalc](changelog/logic/DungeonCalc.md) | 1 changed |
| [ExpMulti](changelog/logic/ExpMulti.md) | 1 changed |
| [ForgeStats](changelog/logic/ForgeStats.md) | 1 changed |
| [Gallery](changelog/logic/Gallery.md) | 1 changed |
| [GamingStatType](changelog/logic/GamingStatType.md) | 1 changed |
| [HourlyKillRate](changelog/logic/HourlyKillRate.md) | 1 changed |
| [JellyOperation](changelog/logic/JellyOperation.md) | 1 changed |
| [MenagerieStuff](changelog/logic/MenagerieStuff.md) | 2 changed |
| [Minehead](changelog/logic/Minehead.md) | 1 changed |
| [Ninja](changelog/logic/Ninja.md) | 1 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 1 changed |
| [RiftStuff](changelog/logic/RiftStuff.md) | 1 changed |
| [RunCodeOfType](changelog/logic/RunCodeOfType.md) | 3 added |
| [RunCodeOfTypeXforThingY](changelog/logic/RunCodeOfTypeXforThingY.md) | 1 added, 3 changed |
| [Sailing](changelog/logic/Sailing.md) | 1 changed |
| [SkillStats](changelog/logic/SkillStats.md) | 5 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 1 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 9 added |
| [Summoning](changelog/logic/Summoning.md) | 2 changed |
| [Summoning2](changelog/logic/Summoning2.md) | 3 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 1 changed |
| [TotalStats](changelog/logic/TotalStats.md) | 1 changed |
| [fontorealz](changelog/logic/fontorealz.md) | 1 added |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.25 -> 1.26

NEW art (349)
    assets/data/2CardsK1.png
    assets/data/2CardsK10.png
    assets/data/2CardsK11.png
    assets/data/2CardsK12.png
    assets/data/2CardsK13.png
    assets/data/2CardsK14.png
    assets/data/2CardsK15.png
    assets/data/2CardsK16.png
    assets/data/2CardsK17.png
    assets/data/2CardsK18.png
    assets/data/2CardsK19.png
    assets/data/2CardsK2.png
    assets/data/2CardsK20.png
    assets/data/2CardsK21.png
    assets/data/2CardsK22.png
    assets/data/2CardsK23.png
    assets/data/2CardsK24.png
    assets/data/2CardsK25.png
    assets/data/2CardsK26.png
    assets/data/2CardsK27.png
    assets/data/2CardsK28.png
    assets/data/2CardsK29.png
    assets/data/2CardsK3.png
    assets/data/2CardsK30.png
    assets/data/2CardsK4.png
    assets/data/2CardsK5.png
    assets/data/2CardsK6.png
    assets/data/2CardsK7.png
    assets/data/2CardsK8.png
    assets/data/2CardsK9.png
    assets/data/36bg.png
    assets/data/37bg.png
    assets/data/38bg.png
    assets/data/39bg.png
    assets/data/40bg.png
    assets/data/41bg.png
    assets/data/ArcBall_x1.png
    assets/data/CardSet11.png
    assets/data/CardsK1.png
    assets/data/CardsK10.png
    ... and 309 more

REMOVED art (0)
    none

REDRAWN (131)
    assets/data/10bg.png  [24,794 -> 39,320 bytes]
    assets/data/CardBanner10.png  [4,345 -> 3,325 bytes]
    assets/data/CardBanner11.png  [2,901 -> 4,027 bytes]
    assets/data/CardBanner13.png  [1,649 -> 2,259 bytes]
    assets/data/CardBanner14.png  [816 -> 1,655 bytes]
    assets/data/CardBanner6.png  [2,724 -> 2,722 bytes]
    assets/data/CardBanner7.png  [1,517 -> 1,520 bytes]
    assets/data/Cardsetbg0.png  [2,006 -> 2,013 bytes]
    assets/data/Cardsetbg1.png  [2,580 -> 2,571 bytes]
    assets/data/Cardsetbg10.png  [2,562 -> 3,819 bytes]
    assets/data/Cardsetbg11.png  [1,957 -> 2,562 bytes]
    assets/data/Cardsetbg12.png  [1,530 -> 1,957 bytes]
    assets/data/Cardsetbg13.png  [108 -> 1,530 bytes]
    assets/data/Cardsetbg2.png  [2,541 -> 2,527 bytes]
    assets/data/Cardsetbg3.png  [2,838 -> 2,820 bytes]
    assets/data/Cardsetbg4.png  [3,166 -> 3,147 bytes]
    assets/data/Cardsetbg5.png  [2,592 -> 2,570 bytes]
    assets/data/Cardsetbg6.png  [3,039 -> 3,036 bytes]
    assets/data/Cardsetbg7.png  [2,585 -> 2,572 bytes]
    assets/data/ClassIcons42.png  [656 -> 774 bytes]
    assets/data/DropTblbg1.png  [862 -> 841 bytes]
    assets/data/DropTblbg11.png  [1,745 -> 820 bytes]
    assets/data/DropTblbg12.png  [841 -> 1,745 bytes]
    assets/data/DropTblbg13.png  [1,328 -> 841 bytes]
    assets/data/DropTblbg2.png  [1,112 -> 1,107 bytes]
    assets/data/DropTblbg3.png  [1,153 -> 1,149 bytes]
    assets/data/DropTblbg4.png  [1,127 -> 1,109 bytes]
    assets/data/DropTblbg5.png  [583 -> 579 bytes]
    assets/data/DropTblbg6.png  [599 -> 595 bytes]
    assets/data/DropTblbg7.png  [1,127 -> 1,125 bytes]
    assets/data/DropTblbg8.png  [1,277 -> 1,269 bytes]
    assets/data/DungWeaponPunchF1.png  (Eclectic Ordeal I)  [681 -> 1,249 bytes]
    assets/data/DungWeaponPunchF1_x1.png  [543 -> 1,081 bytes]
    assets/data/DungWeaponPunchF2.png  (Eclectic Ordeal II)  [659 -> 1,231 bytes]
    assets/data/DungWeaponPunchF2_x1.png  [538 -> 1,068 bytes]
    assets/data/DungWeaponPunchF3.png  (Eclectic Ordeal III)  [661 -> 1,227 bytes]
    assets/data/DungWeaponPunchF3_x1.png  [538 -> 1,068 bytes]
    assets/data/DungWeaponPunchF4.png  (Eclectic Ordeal IV)  [665 -> 1,247 bytes]
    assets/data/DungWeaponPunchF4_x1.png  [541 -> 1,080 bytes]
    assets/data/DungWeaponPunchF5.png  (Eclectic Ordeal V)  [661 -> 1,245 bytes]
    ... and 91 more

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (49)
    font-                        32
    2CardsK                      30
    CardsK                       30
    scene-                       28
    sprite-2-                    15
    Ore                          14
    Cardsetbg                    13
    DropTblbg                    12
    Plat                         10
    sprite-25-                   10
    sprite-673-                  9
    DG_Bon                       8
    OM_Button                    8
    OM_Bar                       7
    OM_NameA                     7
    OM_NameB                     7
    DG_BonGlow                   6
    MenaIconY                    6
    CardBanner                   6
    DG_Plushie                   5
    RF_Rect                      5
    RF_RectC                     5
    RF_Tab                       5
    RF_Title                     5
    DungWeaponPunchF             5
    DungWeaponSwordC             5
    DG_Descbox                   4
    DG_PlushieBG                 4
    DG_RewardGlow                4
    UIstampTAB                   4
    PachiShopICON                3
    DG_CalStatus                 2
    DG_Content                   2
    DG_ContentSlot               2
    DG_Gift                      2
    DG_GiftOpen                  2
    DG_GiftSmall                 2
    DG_GiftTitleA                2
    DG_GiftTitleB                2
    DG_Skill                     2

unchanged: 18779
```

## 5. MAPS -- which places changed, and what they look like now

3 of 169 maps changed.

### GrasslandaTown

- 1 actor(s) changed:
  - NPCs 18: x 258 -> 293

### MininggF

- nothing that is drawn: regions differ

### ySnowaTown

- 1 actor(s) changed:
  - NPCs 7 (Carpenter_Cardinal): x 63 -> 153

