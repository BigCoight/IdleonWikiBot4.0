# Shipped names, 1.20a

The game ships a display name for most internal ids, in seven tables it
already extracts. This is what reading them reached.

**Nothing here is a proposal.** The join is the game's own, so it is
applied directly rather than confirmed by hand. The
list of unnamed rows is the point of the document: a gap you can see is
worth more than one hidden behind a plausible-looking id.

- **13056 of 13423 rows named** across 29 repositories
- 2451 ids nameable as items, 409 as monsters

## By repository

| Repository | Namespace | Rows | Named | Unnamed | Coverage |
| --- | --- | ---: | ---: | ---: | ---: |
| `ItemRepo` | item | 2458 | 2451 | 7 | 99.7% |
| `SpecificItemRepo` | item | 2460 | 2451 | 9 | 99.6% |
| `SlabItemOrderRepo` | item | 1925 | 1925 | 0 | 100.0% |
| `ItemSourceRepo` | item | 1967 | 1881 | 86 | 95.6% |
| `DetDropsRepo` | item | 824 | 780 | 44 | 94.7% |
| `ItemUsageRepo` | item | 613 | 613 | 0 | 100.0% |
| `AnvilRecipeRepo` | item | 412 | 412 | 0 | 100.0% |
| `EnemyRepo` | monster | 410 | 409 | 1 | 99.8% |
| `MonsterDropRepo` | monster | 365 | 353 | 12 | 96.7% |
| `CardRepo` | card | 312 | 312 | 0 | 100.0% |
| `ItemCodeGrantRepo` | item | 290 | 290 | 0 | 100.0% |
| `CardDropChanceRepo` | item | 228 | 228 | 0 | 100.0% |
| `CompanionRepo` | monster | 174 | 170 | 4 | 97.7% |
| `EnemyNavRepo` | monster | 146 | 146 | 0 | 100.0% |
| `MonsterMapRepo` | monster | 327 | 139 | 188 | 42.5% |
| `DeathNoteMonsterRepo` | monster | 99 | 99 | 0 | 100.0% |
| `StorageOrderRepo` | item | 90 | 81 | 9 | 90.0% |
| `RiftMonsterRepo` | monster | 70 | 70 | 0 | 100.0% |
| `BreedingPetStatRepo` | monster | 72 | 68 | 4 | 94.4% |
| `DungeonEnemyRepo` | monster | 49 | 48 | 1 | 98.0% |
| `FishingToolkitRepo` | item | 30 | 28 | 2 | 93.3% |
| `DungeonKeychainBonusRepo` | item | 25 | 25 | 0 | 100.0% |
| `BossDetailRepo` | monster | 18 | 18 | 0 | 100.0% |
| `AnvilProductionRepo` | item | 14 | 14 | 0 | 100.0% |
| `TrappingCritterRepo` | item | 11 | 11 | 0 | 100.0% |
| `SaltLickRepo` | item | 11 | 11 | 0 | 100.0% |
| `RefineryCostRepo` | item | 9 | 9 | 0 | 100.0% |
| `ItemEquipNoteRepo` | item | 7 | 7 | 0 | 100.0% |
| `TrappingTrapBoxRepo` | item | 7 | 7 | 0 | 100.0% |
| **Total** | | **13423** | **13056** | **367** | **97.3%** |

Rows, not keys: the ordered export holds the game's padding and its
repeats, and both of those are rows the resolver had to decide about.

## What has no shipped name

### `ItemRepo` -- 7 row(s), 7 distinct id(s)

`CardsC13`, `CardsC14`, `CardsC15`, `CardsD12`, `CardsD13`, `CardsF1`, `CardsF51`

### `SpecificItemRepo` -- 9 row(s), 9 distinct id(s)

`Blank`, `CardsC13`, `CardsC14`, `CardsC15`, `CardsD12`, `CardsD13`, `CardsF1`, `CardsF51`, `null`

### `ItemSourceRepo` -- 86 row(s), 86 distinct id(s)

`Blank`, `CritterCard1`, `CritterCard2`, `CritterCard3`, `CritterCard4`, `CritterCard5`, `CritterCard6`, `CritterCard7`, `EquipmentStatues`, `FoodG`, `GemP17`, `GemP2`, `GemP26`, `GemP27`, `GemP28`, `GemP29`, `GemP3`, `GemP31`, `GemP32`, `GemP39`, `GemP4`, `GemP40`, `GemP41`, `GemP42`, `GemP43`, `GemP48`, `GemP49`, `GemP5`, `GemP50`, `GemP51`, `GemP52`, `GemP53`, `GemP54`, `GemP55`, `GemP56`, `GemP57`, `GemP6`, `GemP7`, `GemP8`, `GemQ18`, `GemQ19`, `Key0`, `ObolGold`, `Pdaily0`, `Pdaily1`, `Quest116`, `Quest2`, `RibbonBig16`, `SoulCard1`, `SoulCard2`, `SoulCard3`, `SoulCard4`, `SoulCard5`, `TaskSa1`, `TaskSa2`, `TaskSa3`, `TaskSa4`, `TaskSb1`, `TaskSb2`, `TaskSb3`, `TaskSb4`, `TaskSb5`, `TaskSbb1`, `TaskSbb2`, `TaskSbd1`, `TaskSbd2`, `TaskSbd3`, `TaskSbd4`, `TaskSbd5`, `TaskSbd6`, `TaskSc1`, `TaskSc2`, `TaskSc3`, `TaskSc4`, `TaskSc5`, `TaskSc6`, `TaskSe1`, `TaskSe2`, `TaskSe3`, `TaskSe4`, `TaskSe5`, `TaskSz1`, `TaskSz2`, `TaskSz3`, `TaskSz4`, `Timecandy#`

### `DetDropsRepo` -- 44 row(s), 44 distinct id(s)

`DropTable1`, `DropTable11`, `DropTable12`, `DropTable13`, `DropTable14`, `DropTable15`, `DropTable16`, `DropTable17`, `DropTable18`, `DropTable19`, `DropTable2`, `DropTable20`, `DropTable21`, `DropTable22`, `DropTable23`, `DropTable25`, `DropTable26`, `DropTable27`, `DropTable28`, `DropTable29`, `DropTable3`, `DropTable30`, `DropTable31`, `DropTable32`, `DropTable33`, `DropTable34`, `DropTable39`, `DropTable3b`, `DropTable3c`, `DropTable4`, `DropTable5`, `DropTable5b`, `DropTable5c`, `DropTable6`, `DropTable7`, `DropTable8`, `DropTable9`, `SuperDropTable1`, `SuperDropTable2`, `SuperDropTable3`, `SuperDropTable4`, `SuperDropTable5`, `SuperDropTable6`, `SuperDropTable7`

### `EnemyRepo` -- 1 row(s), 1 distinct id(s)

`Nothing`

### `MonsterDropRepo` -- 12 row(s), 12 distinct id(s)

`BirchTree2`, `BirchTree3`, `Boss6`, `GiantMobzz69`, `GrasslandsBoss`, `frogFiller1`, `frogFiller1b`, `frogFiller1d`, `frogFiller3de`, `frogFiller3drt`, `frogFiller3ed`, `frogFiller3fd`

### `CompanionRepo` -- 4 row(s), 4 distinct id(s)

`shovel`, `slimmer`, `w7b8zzz`, `w7b9zzz`

### `MonsterMapRepo` -- 188 row(s), 4 distinct id(s)

`Filler`, `JungleZ`, `Nothing`, `Z`

### `StorageOrderRepo` -- 9 row(s), 9 distinct id(s)

`InvBag10`, `InvBag11`, `InvBag12`, `InvBag13`, `InvBag14`, `InvBag15`, `InvBag16`, `InvBag17`, `InvBag18`

### `BreedingPetStatRepo` -- 4 row(s), 1 distinct id(s)

`_`

### `DungeonEnemyRepo` -- 1 row(s), 1 distinct id(s)

`Fillerzz3`

### `FishingToolkitRepo` -- 2 row(s), 2 distinct id(s)

`Fishing Twine`, `Fly`

