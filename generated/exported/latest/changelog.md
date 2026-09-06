# 1.20d -> 1.21

Written 2026-09-06 10:46:51.

Compared using **at-the-time artefacts, as each capture recorded them**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.20d | `84cff975ded2` | 25023609 | 2026-09-04 09:48:25 | 12 | at capture |
| 1.21 | `47a60ba994e6` | 25144753 | 2026-09-06 10:46:46 | 15 | at capture |

> **These two captures were written by different shapes of exported data -- format version 12 against 15. Fields our own models gained or lost between them will be reported below as though the game changed them. Re-derive both sides to compare the game alone:**
>
> ```
> python -m idleonwikibot changelog 1.20d 1.21 --rederive
> ```

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.20d -> 1.21

NEW sections (0)
    none

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (18)
    AccountWideQuests: 95 -> 96 entries (+1)
    AchieveSpacing: 6 -> 7 entries (+1)
    AdvancedOptions: 16 -> 17 entries (+1)
    EvolvingBundles: 16 -> 18 entries (+2)
    MainQuests: 56 -> 57 entries (+1)
    NPCdialogue0: 102 -> 103 entries (+1)
    NPCdialogueChina: 103 -> 104 entries (+1)
    NPCdialogueGer: 103 -> 104 entries (+1)
    NPCdialogueJapan: 103 -> 104 entries (+1)
    NPCdialogueKorea: 103 -> 104 entries (+1)
    RegAchieves: 420 -> 490 entries (+70)
    SceneNPCquestInfo: 349 -> 350 entries (+1)
    SceneNPCquestOrder: 349 -> 350 entries (+1)
    SushiUPG: 45 -> 46 entries (+1)
    TaskDescriptions: 6 -> 7 entries (+1)
    TaskShopDesc: 6 -> 7 entries (+1)
    _assets: 18390 -> 18454 entries (+64)
    scripts.DialogueDefinitions2: 53 -> 54 entries (+1)

```

## Data

**33** of 177 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Arcade Bonus](changelog/data/ArcadeBonusRepo.md) | Arcade | 72 changed (72 of them only in fields these two captures did not both have) |
| [Card](changelog/data/CardRepo.md) | Cards | 273 changed (273 of them only in fields these two captures did not both have) |
| [Dungeon Passive](changelog/data/DungeonPassiveRepo.md) | Dungeon | 2 changed |
| [Item](changelog/data/ItemRepo.md) | Item | 2461 changed (2461 of them only in fields these two captures did not both have) |
| [Source](changelog/data/SourceRepo.md) | Item/Sources | 6 added, 1776 changed |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Item | 2461 changed (2333 of them only in fields these two captures did not both have) |
| [Item Uses](changelog/data/UsesRepo.md) | Item | 3 changed |
| [Asset](changelog/data/AssetRepo.md) | Misc | 64 added, 26 changed |
| [Behaviour](changelog/data/BehaviourRepo.md) | Misc | 1 changed |
| [Bonus](changelog/data/BonusRepo.md) | Misc | 26 changed |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Misc | 1 changed |
| [Companion](changelog/data/CompanionRepo.md) | Misc | 2 added, 2 removed, 172 changed (84 of them only in fields these two captures did not both have) |
| [Death Note](changelog/data/DeathNoteRepo.md) | Misc | 5 added, 4 changed |
| [Gem Shop](changelog/data/GemShopRepo.md) | Misc | 2 added |
| [Guild Bonus](changelog/data/GuildBonusRepo.md) | Misc | 18 changed (18 of them only in fields these two captures did not both have) |
| [Map Layout](changelog/data/MapLayoutRepo.md) | Misc | 1 changed |
| [Rando List](changelog/data/RandoListRepo.md) | Misc | 2 changed |
| [Task Description](changelog/data/TaskDescriptionRepo.md) | Misc | 7 added |
| [Task Shop Desc](changelog/data/TaskShopDescRepo.md) | Misc | 6 added |
| [Tome](changelog/data/TomeRepo.md) | Misc | 1 changed |
| [Account Wide Quest](changelog/data/AccountWideQuestRepo.md) | Npc | 1 added |
| [Main Quest](changelog/data/MainQuestRepo.md) | Npc | 1 added |
| [Npc Head](changelog/data/NpcHeadRepo.md) | Npc | 1 added |
| [Npc](changelog/data/NpcRepo.md) | Npc | 1 added |
| [Quest Name](changelog/data/QuestNameRepo.md) | Npc | 1 added |
| [Talent Tree](changelog/data/TalentTreeRepo.md) | Talents | 33 changed |
| [Bubble](changelog/data/BubbleRepo.md) | Worlds/2 | 232 changed |
| [Post Office Upgrades](changelog/data/PostOfficeUpgradesRepo.md) | Worlds/2 | 24 changed |
| [Armory Upgrade](changelog/data/ArmoryUpgradeRepo.md) | Worlds/7 | 1 changed |
| [Spelunking Chapter](changelog/data/ChapterRepo.md) | Worlds/7 | 6 changed |
| [Research Grid Bonus](changelog/data/ResearchGridBonusRepo.md) | Worlds/7 | 1 changed |
| [Sushi Station Upgrade](changelog/data/SushiStationUpgradeRepo.md) | Worlds/7 | 1 added, 33 changed |
| [Spelunking Upgrade](changelog/data/UpgradeRepo.md) | Worlds/7 | 1 changed |

## Logic

**6** functions changed, 1488 rules unchanged. 8 of 11 changes read as prose, 2 in rules shown whole.

| Function | What changed |
| --- | --- |
| [Minehead](changelog/logic/Minehead.md) | 1 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 1 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 1 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 4 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 2 added, 1 changed |
| [performETCaction](changelog/logic/performETCaction.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.20d -> 1.21

NEW art (64)
    assets/data/JellyBG_0.png
    assets/data/JellyCellBG.png
    assets/data/MfaceT185.png
    assets/data/MfaceT186.png
    assets/data/MfaceT187.png
    assets/data/MfaceT188.png
    assets/data/MfaceT189.png
    assets/data/MfaceT190.png
    assets/data/SushiUpg45.png
    assets/data/TaskAchBoard7.png
    assets/data/TaskAchBorder7.png
    assets/data/TaskAchG1.png
    assets/data/TaskAchG10.png
    assets/data/TaskAchG11.png
    assets/data/TaskAchG12.png
    assets/data/TaskAchG13.png
    assets/data/TaskAchG14.png
    assets/data/TaskAchG15.png
    assets/data/TaskAchG16.png
    assets/data/TaskAchG17.png
    assets/data/TaskAchG18.png
    assets/data/TaskAchG19.png
    assets/data/TaskAchG2.png
    assets/data/TaskAchG20.png
    assets/data/TaskAchG21.png
    assets/data/TaskAchG22.png
    assets/data/TaskAchG23.png
    assets/data/TaskAchG24.png
    assets/data/TaskAchG25.png
    assets/data/TaskAchG26.png
    assets/data/TaskAchG27.png
    assets/data/TaskAchG28.png
    assets/data/TaskAchG29.png
    assets/data/TaskAchG3.png
    assets/data/TaskAchG30.png
    assets/data/TaskAchG31.png
    assets/data/TaskAchG32.png
    assets/data/TaskAchG33.png
    assets/data/TaskAchG34.png
    assets/data/TaskAchG35.png
    ... and 24 more

REMOVED art (0)
    none

REDRAWN (26)
    assets/data/MfaceT174.png  [107 -> 954 bytes]
    assets/data/PatchNotesIG.png  [4,719 -> 4,890 bytes]
    assets/data/ResearchQuick2.png  [107 -> 2,491 bytes]
    assets/data/SushiUpg39.png  [769 -> 1,751 bytes]
    assets/data/TaskTab10.png  [2,628 -> 2,542 bytes]
    assets/data/TaskTab12.png  [2,077 -> 1,978 bytes]
    assets/data/TaskTab6.png  [2,569 -> 2,564 bytes]
    assets/data/TaskTab7.png  [106 -> 2,360 bytes]
    assets/data/behaviors.mbs  [55,794 -> 55,816 bytes]
    assets/data/menubut6.png  [1,177 -> 1,237 bytes]
    assets/data/menubut7.png  [1,413 -> 1,475 bytes]
    assets/data/resources.mbs  [61,001 -> 61,063 bytes]
    assets/data/scene-137.mbs  (uAquaaTown)  [1,451 -> 1,485 bytes]
    assets/graphics/1x/font-106.fnt  [1,626 -> 1,624 bytes]
    assets/graphics/1x/font-109.fnt  [2,859 -> 3,011 bytes]
    assets/graphics/1x/font-109.png  [32,739 -> 38,300 bytes]
    assets/graphics/1x/font-316.fnt  [1,485 -> 1,520 bytes]
    assets/graphics/1x/font-316.png  [4,570 -> 4,781 bytes]
    assets/graphics/1x/font-318.fnt  [1,702 -> 1,721 bytes]
    assets/graphics/1x/font-318.png  [53,047 -> 53,316 bytes]
    assets/graphics/1x/font-336.fnt  [2,179 -> 2,202 bytes]
    assets/graphics/1x/font-336.png  [40,963 -> 41,101 bytes]
    assets/graphics/1x/font-496.fnt  [1,978 -> 2,000 bytes]
    assets/graphics/1x/font-707.png  [56,219 -> 56,218 bytes]
    assets/graphics/1x/font-784.fnt  [837 -> 913 bytes]
    assets/graphics/1x/font-784.png  [36,613 -> 38,486 bytes]

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (7)
    TaskAchG                     35
    font-                        13
    MfaceT                       7
    Tasksy                       5
    TaskTab                      4
    SushiUpg                     2
    menubut                      2

unchanged: 18364
```
