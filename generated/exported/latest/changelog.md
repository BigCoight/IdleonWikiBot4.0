# 1.24 -> 1.25

Written 2026-11-02 15:28:50.

Compared using **re-derived from the archived bundles with today's code**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.24 | `6a2fb3bbae93` | -- | 2026-10-22 14:37:19 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |
| 1.25 | `0e47e87bbe36` | 26365625 | 2026-11-02 14:10:53 | 20 | manifest re-derived, assets re-derived, rules re-derived, data re-derived |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.24 -> 1.25

    (the manifests were extracted as 6a2fb3bbae93 and 0e47e87bbe36)

NEW sections (0)
    none

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (7)
    GemPopupBundleMessages: 62 -> 63 entries (+1)
    SlabItemSort: 1935 -> 1938 entries (+3)
    _assets: 18894 -> 18910 entries (+16)
    _grants: 443 -> 445 entries (+2)
    _server_vars: 79 -> 80 entries (+1)
    scripts.ItemDefinitions: 487 -> 488 entries (+1)
    scripts.MonsterDefinitions: 417 -> 418 entries (+1)

```

## Data

**33** of 535 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Friend Bonus History](changelog/data/FriendBonusHistoryRepo.md) | Account/Friends | 1 changed |
| [Limited Specials History](changelog/data/LimitedSpecialsHistoryRepo.md) | Account/Gem Shop | 1 added, 1 removed |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Account/Pets | 1 changed |
| [Companion](changelog/data/CompanionRepo.md) | Account/Pets | 1 added, 1 removed |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 1 added |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 1 added |
| [Event Pet History](changelog/data/EventPetHistoryRepo.md) | Events | 1 added, 1 removed, 1 changed |
| [Event Shop History](changelog/data/EventShopHistoryRepo.md) | Events | 12 changed |
| [Map Layout](changelog/data/MapLayoutRepo.md) | General/Maps | 1 changed |
| [Scene Picture](changelog/data/ScenePictureRepo.md) | General/Maps | 1 added |
| [Item Code Grant](changelog/data/ItemCodeGrantRepo.md) | Items | 1 added |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Items | 1 added |
| [Item](changelog/data/ItemRepo.md) | Items | 1 added |
| [Item Source](changelog/data/ItemSourceRepo.md) | Items | 1 added |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Items | 1 added |
| [Timely Source](changelog/data/TimelySourceRepo.md) | Items | 32 changed |
| [Asset](changelog/data/AssetRepo.md) | Plumbing/Assets | 16 added, 20 changed |
| [Stat Bonus](changelog/data/StatBonusRepo.md) | Plumbing/Bonus Index | 1 added, 15 changed |
| [Behaviour](changelog/data/BehaviourRepo.md) | Plumbing/Game Lists | 1 changed |
| [Rando List](changelog/data/RandoListRepo.md) | Plumbing/Game Lists | 1 changed |
| [Server Var](changelog/data/ServerVarRepo.md) | Plumbing/Server | 1 added, 79 changed |
| [Tournament Division Points](changelog/data/TournamentDivisionPointsRepo.md) | Plumbing/Server | 3 changed |
| [Tournament Level Up](changelog/data/TournamentLevelUpRepo.md) | Plumbing/Server | 5 changed |
| [Tournament Raid Lineup](changelog/data/TournamentRaidLineupRepo.md) | Plumbing/Server | 10 changed |
| [Tournament Raid Loot](changelog/data/TournamentRaidLootRepo.md) | Plumbing/Server | 6 changed |
| [Tournament Shop Item](changelog/data/TournamentShopItemRepo.md) | Plumbing/Server | 5 changed |
| [Display Name](changelog/data/DisplayNameRepo.md) | Plumbing/Text | 2 added |
| [Font Glyph](changelog/data/FontGlyphRepo.md) | Plumbing/Text | 5 added |
| [Killroy Skull Shop](changelog/data/KillroySkullShopRepo.md) | World 2/Killroy/Skull Shop | 1 changed |
| [Rift Skill Mastery Facts](changelog/data/RiftSkillMasteryFacts.md) | World 4/Rift/Skill Mastery | 7 added |
| [Slab Item Order](changelog/data/SlabItemOrderRepo.md) | World 5/The Slab | 3 added |
| [Armory Upgrade](changelog/data/ArmoryUpgradeRepo.md) | World 6/Royal Armory | 1 changed |
| [Menagerie Mission](changelog/data/MenagerieMissionRepo.md) | World 7/Luminous Menagerie | 1 changed |

## Logic

**10** functions changed, 1790 rules unchanged. 16 of 17 changes read as prose.

| Function | What changed |
| --- | --- |
| [DamageDealed](changelog/logic/DamageDealed.md) | 1 changed |
| [FarmingStuffs](changelog/logic/FarmingStuffs.md) | 1 changed |
| [Gallery](changelog/logic/Gallery.md) | 3 added |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 4 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 2 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 2 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 1 added |
| [Summoning](changelog/logic/Summoning.md) | 1 changed |
| [Thingies](changelog/logic/Thingies.md) | 1 added |
| [WorkbenchStuff](changelog/logic/WorkbenchStuff.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.24 -> 1.25

NEW art (16)
    assets/data/B_c.png
    assets/data/CapeHelpA.png
    assets/data/CapeHelpB.png
    assets/data/CapeVineBG.png
    assets/data/CapeVineDeposit.png
    assets/data/CapeVineHighlight.png
    assets/data/CapeVineInfo.png
    assets/data/CapeVineRope0.png
    assets/data/CapeVineRope1.png
    assets/data/EquipmentCape23.png  (Lovely Balloon)
    assets/data/EquipmentCape23_x1.png
    assets/data/M_c.png
    assets/data/ban_o.png
    assets/graphics/1x/sprite-2-254.png  (Catherine)
    assets/graphics/1x/sprite-574-24.png  (WeaponCape)
    assets/graphics/1x/sprite-673-63.png  (Scenery3)

REMOVED art (0)
    none

REDRAWN (20)
    assets/data/MfaceT105.png  [758 -> 1,382 bytes]
    assets/data/MfaceT178.png  [107 -> 1,158 bytes]
    assets/data/NametagLeft_44.png  [941 -> 935 bytes]
    assets/data/NametagRight_44.png  [918 -> 910 bytes]
    assets/data/PatchNotesIG.png  [4,890 -> 5,875 bytes]
    assets/data/Plat106.png  [75,958 -> 81,299 bytes]
    assets/data/behaviors.mbs  [56,329 -> 56,342 bytes]
    assets/data/resources.mbs  [61,932 -> 62,008 bytes]
    assets/data/scene-53.mbs  (ySnowaTown)  [1,591 -> 1,611 bytes]
    assets/data/scene-78.mbs  (xSpaceaaTown)  [1,271 -> 1,326 bytes]
    assets/graphics/1x/font-259.fnt  [1,842 -> 1,864 bytes]
    assets/graphics/1x/font-259.png  [16,907 -> 17,402 bytes]
    assets/graphics/1x/font-558.fnt  [1,035 -> 1,062 bytes]
    assets/graphics/1x/font-558.png  [71,649 -> 71,761 bytes]
    assets/graphics/1x/font-726.fnt  [1,781 -> 1,808 bytes]
    assets/graphics/1x/font-726.png  [59,931 -> 60,097 bytes]
    assets/graphics/1x/font-784.fnt  [1,952 -> 1,994 bytes]
    assets/graphics/1x/font-784.png  [68,717 -> 71,660 bytes]
    assets/graphics/1x/sprite-673-53.png  (Scenery3)  [377 -> 325 bytes]
    assets/graphics/1x/sprite-673-54.png  (Scenery3)  [443 -> 371 bytes]

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (5)
    font-                        8
    sprite-673-                  3
    CapeVineRope                 2
    MfaceT                       2
    scene-                       2

unchanged: 18874
```

## 5. MAPS -- which places changed, and what they look like now

1 of 162 maps changed.

### xSpaceaaTown

- 1 actor(s) added: Scenery3 22
- regions 11 -> 12

