# Shipped names, 1.20a

The game ships a display name for most internal ids, in seven tables it
already extracts. This is what reading them reached.

**Nothing here is a proposal.** The join is the game's own, so it is
applied directly rather than confirmed by hand -- see decision 109. The
list of unnamed rows is the point of the document: a gap you can see is
worth more than one hidden behind a plausible-looking id.

- **9580 of 9896 rows named** across 23 repositories
- 2458 ids nameable as items, 409 as monsters

## By repository

| Repository | Namespace | Rows | Named | Unnamed | Coverage |
| --- | --- | ---: | ---: | ---: | ---: |
| `ItemRepo` | item | 2458 | 2458 | 0 | 100.0% |
| `SlabItemSortRepo` | item | 1925 | 1925 | 0 | 100.0% |
| `SourceRepo` | item | 1683 | 1632 | 51 | 97.0% |
| `DetDropsRepo` | item | 824 | 780 | 44 | 94.7% |
| `UsesRepo` | item | 608 | 608 | 0 | 100.0% |
| `RecipeRepo` | item | 412 | 412 | 0 | 100.0% |
| `EnemyRepo` | monster | 410 | 409 | 1 | 99.8% |
| `EnemyTableRepo` | monster | 365 | 353 | 12 | 96.7% |
| `CardDropChanceRepo` | item | 228 | 228 | 0 | 100.0% |
| `CompanionRepo` | monster | 174 | 170 | 4 | 97.7% |
| `EnemyNavRepo` | monster | 146 | 146 | 0 | 100.0% |
| `MapDataRepo` | monster | 327 | 139 | 188 | 42.5% |
| `StorageOrderRepo` | item | 90 | 81 | 9 | 90.0% |
| `PetStatRepo` | monster | 72 | 68 | 4 | 94.4% |
| `DungeonEnemyRepo` | monster | 49 | 48 | 1 | 98.0% |
| `FishingToolkitRepo` | item | 30 | 28 | 2 | 93.3% |
| `KeychainBonusRepo` | item | 25 | 25 | 0 | 100.0% |
| `BossDetailRepo` | monster | 18 | 18 | 0 | 100.0% |
| `AnvilRepo` | item | 14 | 14 | 0 | 100.0% |
| `CritterRepo` | item | 11 | 11 | 0 | 100.0% |
| `SaltLickRepo` | item | 11 | 11 | 0 | 100.0% |
| `RefineryCostRepo` | item | 9 | 9 | 0 | 100.0% |
| `TrapBoxRepo` | item | 7 | 7 | 0 | 100.0% |
| **Total** | | **9896** | **9580** | **316** | **96.8%** |

Rows, not keys: the ordered export holds the game's padding and its
repeats, and both of those are rows the resolver had to decide about.

## What has no shipped name

### `SourceRepo` -- 51 row(s), 51 distinct id(s)

`CritterCard1`, `CritterCard2`, `CritterCard3`, `CritterCard4`, `CritterCard5`, `CritterCard6`, `CritterCard7`, `GemP17`, `GemP2`, `GemP26`, `GemP27`, `GemP28`, `GemP29`, `GemP3`, `GemP31`, `GemP32`, `GemP39`, `GemP4`, `GemP40`, `GemP41`, `GemP42`, `GemP43`, `GemP48`, `GemP49`, `GemP5`, `GemP50`, `GemP51`, `GemP52`, `GemP53`, `GemP54`, `GemP55`, `GemP56`, `GemP57`, `GemP6`, `GemP7`, `GemP8`, `GemQ18`, `GemQ19`, `Key0`, `ObolGold`, `Pdaily0`, `Pdaily1`, `Quest116`, `Quest2`, `RibbonBig16`, `SoulCard1`, `SoulCard2`, `SoulCard3`, `SoulCard4`, `SoulCard5`, `Timecandy#`

### `DetDropsRepo` -- 44 row(s), 44 distinct id(s)

`DropTable1`, `DropTable11`, `DropTable12`, `DropTable13`, `DropTable14`, `DropTable15`, `DropTable16`, `DropTable17`, `DropTable18`, `DropTable19`, `DropTable2`, `DropTable20`, `DropTable21`, `DropTable22`, `DropTable23`, `DropTable25`, `DropTable26`, `DropTable27`, `DropTable28`, `DropTable29`, `DropTable3`, `DropTable30`, `DropTable31`, `DropTable32`, `DropTable33`, `DropTable34`, `DropTable39`, `DropTable3b`, `DropTable3c`, `DropTable4`, `DropTable5`, `DropTable5b`, `DropTable5c`, `DropTable6`, `DropTable7`, `DropTable8`, `DropTable9`, `SuperDropTable1`, `SuperDropTable2`, `SuperDropTable3`, `SuperDropTable4`, `SuperDropTable5`, `SuperDropTable6`, `SuperDropTable7`

### `EnemyRepo` -- 1 row(s), 1 distinct id(s)

`Nothing`

### `EnemyTableRepo` -- 12 row(s), 12 distinct id(s)

`BirchTree2`, `BirchTree3`, `Boss6`, `GiantMobzz69`, `GrasslandsBoss`, `frogFiller1`, `frogFiller1b`, `frogFiller1d`, `frogFiller3de`, `frogFiller3drt`, `frogFiller3ed`, `frogFiller3fd`

### `CompanionRepo` -- 4 row(s), 4 distinct id(s)

`shovel`, `slimmer`, `w7b8zzz`, `w7b9zzz`

### `MapDataRepo` -- 188 row(s), 4 distinct id(s)

`Filler`, `JungleZ`, `Nothing`, `Z`

### `StorageOrderRepo` -- 9 row(s), 9 distinct id(s)

`InvBag10`, `InvBag11`, `InvBag12`, `InvBag13`, `InvBag14`, `InvBag15`, `InvBag16`, `InvBag17`, `InvBag18`

### `PetStatRepo` -- 4 row(s), 1 distinct id(s)

`PetStat(pet_id='_', x1=0.0, x2=2.0, x3=10.0, x4=3.0, unlock_`

### `DungeonEnemyRepo` -- 1 row(s), 1 distinct id(s)

`Fillerzz3`

### `FishingToolkitRepo` -- 2 row(s), 2 distinct id(s)

`Fishing Twine`, `Fly`

