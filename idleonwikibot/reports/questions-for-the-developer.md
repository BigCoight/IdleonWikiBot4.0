# Questions about Legends of Idleon's data

Questions about the game's own data, from reading the shipped logic. Where
the data suggests an answer it is offered as a guess -- confirming or
correcting one is quicker than explaining from scratch.

Section and index names are the game's own. All measurements are from build
`1.22`.

---

## 1. What does each numbered save slot hold?

**69** attributes are read at a literal slot number somewhere in the game's own formulas, **66** of them not the name of any table the game ships -- nothing can name their slots but the person who wrote the save format. Listed slots are the ones actually used, not the attribute's full width. **2730** call sites in total.

- `PixelHelperActor` -- 0-9, 11-12, 14, 18-19, 21-27
- `OptionsListAccount` -- 179 slots between 10 and 668
- `Holes` -- 0-1, 3, 5, 7-9, 11-19, 21-24, 26, 28, 30-32
- `Lv0` -- 0-4, 6-20
- `UserInfo` -- 0
- `DummyList` -- 0-2
- `Spelunk` -- 0-2, 4-9, 11, 13-18, 44-47
- `Tasks` -- 0-5
- `GemItemsPurchased` -- 32 slots between 2 and 139
- `EquipmentOrder` -- 0-2
- `Sailing` -- 1-3
- `Bubba` -- 0-5
- `NONdummies` -- 8, 10, 14-21, 24, 32, 42, 46, 54-55, 60, 67-68
- `Gaming` -- 0-5, 7-8, 10, 12
- `PostOfficeInfo` -- 0-3
- `OptionsList` -- 7, 9, 11, 13, 18, 20, 22, 30
- `GamingSprout` -- 27-29, 32-33
- `RoyalG` -- 0-3, 5, 22-23
- `AnvilPAstats` -- 1-5
- `Sushi` -- 0-5, 7
- `Ninja` -- 100, 102-103, 105-107
- `Cards` -- 0-3
- `SkillLevelsMAX` -- 10-12, 23, 75, 79, 86-87, 266-267, 446-447, 625, 658
- `DummyList3` -- 0-3, 8
- `CauldronInfo` -- 0-4, 8, 10
- `EquipmentQuantity` -- 2
- `Breeding` -- 0-3
- `Summon` -- 0-3
- `dummyActor` -- 0-1
- `PlayerStuff` -- 0-1
- `Rift` -- 0, 2
- `DungUpg` -- 0-2, 4-5
- `Compass` -- 0-4
- `Divinity` -- 24-25, 39
- `CauldronP2W` -- 0-4
- `SailChests` -- 0
- `Meals` -- 0, 2
- `CookMaster` -- 0-2
- `PlayerMoveMaps` -- 0-2
- `FarmRank` -- 0, 2
- `Dream` -- 0, 2, 6-8, 10-11, 13-14
- `Lab` -- 0, 14, 16
- `CauldronJobs` -- 0-1
- `TotemInfo` -- 0
- `UpgVault` -- 60
- `EquipmentMap` -- 0-1
- `MapMonstersList` -- 0
- `KillsLeft2Advance` -- 50, 100-101, 150, 250
- `FurnaceLevels` -- 0-5
- `ExpReq0` -- 0
- `BugInfo` -- 0-1
- `FarmUpg` -- 2, 10
- `_Queue` -- 0
- `Atoms` -- 5-7
- `Exp0` -- 0, 11
- `Refinery` -- 0
- `DummyListDMGpixel` -- 0
- `ObolEquippedOrder` -- 0
- `ObolEquippedMap` -- 0
- `PetsStored` -- 0
- `Tess` -- 0
- `SkillLevels` -- 640
- `GuildTasks` -- 0
- `StampLevel` -- 2
- `Ribbon` -- 92
- `GetPlayersUsernames` -- 0

Three of these also happen to share a name with a table the game ships. Their slots mostly land inside that table's row count, but not always, so the table is not assumed to be the answer -- a slot number and a table row are two different kinds of thing that happen to look alike:

- `DungItems` -- 46; the shipped table has 48 rows, and 1 of 1 slots land inside that count
- `Research` -- 0-2, 4-5, 7-9, 11-12, 16-18; the shipped table has 52 rows, and 13 of 13 slots land inside that count
- `TowerInfo` -- 1-2, 5-6, 8, 62; the shipped table has 27 rows, and 5 of 6 slots land inside that count

## 2. What is at these ragged-section indices?

Each is one entry of a section whose entries have differing widths. `w` is
the number of values in that entry.

- `CosmoUpgrades[0]` w9
- `EmperorBon[0]` w12. Same width (w12) as `[1 = EmperorBon]` -- the same kind of table?
- `HolesInfo[28]` w16
- `HolesInfo[30]` w8
- `HolesInfo[31]` w46
- `HolesInfo[32]` w58
- `HolesInfo[45]` w7. Same width (w7) as `[47 = HarpStringLVbonus]` -- the same kind of table?
- `HolesInfo[54]` w17. Same width (w17) as `[50 = CanWeAffordMeasurement]` -- the same kind of table?
- `HolesInfo[60]` w6. Same width (w6) as `[61 = BellMethodsQTY]` -- the same kind of table?
- `HolesInfo[68]` w20. Same width (w20) as `[70 = StudyBolaiaBonuses]` -- the same kind of table?
- `HolesInfo[69]` w18
- `NinjaInfo[33]` w6
- `NinjaInfo[37]` w20. Same width (w20) as `[36 = LankRankUpgBonus]` -- the same kind of table?
- `NinjaInfo[39]` w112
- `PlayerCapacities[0]` w40
- `PlayerCapacities[1]` w50
- `Research[15]` w32. Same width (w32) as `[10 = MineheadID]` -- the same kind of table?
- `Research[16]` w32. Same width (w32) as `[10 = MineheadID]` -- the same kind of table?
- `Research[19]` w32. Same width (w32) as `[10 = MineheadID]` -- the same kind of table?
- `RiftStuff[0]` w16. Same width (w16) as `[5 = RiftCompleted]` -- the same kind of table?
- `RiftStuff[1]` w65
- `Spelunky[16]` w12. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[23]` w9. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[27]` w9. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[35]` w6. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[36]` w6. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[38]` w12. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[39]` w6. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[40]` w6. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `SummonEnemies[1]` w133. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[2]` w133. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[3]` w133. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[4]` w133. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[6]` w32
- `TournyStuff[13]` w8
- `TournyStuff[17]` w8
- `TournyStuff[41]` w8
- `TournyStuff[42]` w9
- `WeeklySHOP[0]` w12


## 3. What do these columns hold?

**27** columns across **16** tables are read without anything naming them, so whatever reads them has to call them by their position. Every other column of these tables is understood; these are the leftovers. Positions count from 0.

**21 of them hold the same value in every row**, and that is said in brackets below. A position that never varies is a different question from one that varies unreadably -- it is either reserved for something or left over from something -- and either answer is a word rather than an explanation.

- `BubbaUpg` -- columns 5 (`0` in all 28 rows), 6 (`0` in all 28 rows)
- `CompassUpg` -- column 6 (`0` in all 173 rows)
- `Dungeon3Jobs` -- column 2 (`0` in all 18 rows)
- `GamingUpgrades` -- columns 1 (`1` in all 3 rows), 2 (`1` in all 3 rows), 3 (`1` in all 3 rows), 4 (`1` in all 3 rows)
- `GrimoireUpg` -- columns 7 (`0` in all 55 rows), 8 (`0` in all 55 rows)
- `HolesInfo[67]`, `|`-separated -- value 2 (`Filler` in all 40 rows)
- `LampWishes` -- column 3
- `LegendTalents` -- column 3 (`filler` in all 50 rows)
- `MainQuests` -- column 2
- `MarketExoticInfo` -- column 5 (`2` in all 80 rows)
- `NjEQ` -- columns 4, 5
- `ResGridSquares` -- columns 3 (`0` in all 240 rows), 4 (`0` in all 240 rows)
- `SpelunkUpg` -- columns 5 (`1` in all 68 rows), 9
- `TerritoryINF` -- column 20 (`0` in all 50 rows)
- `Titans` -- columns 5 (`1` in all 35 rows), 6 (`1` in all 35 rows), 7 (`1` in all 35 rows), 8 (`1` in all 35 rows)
- `TrappingInfo` -- column 3


## 4. What are these called?

**102** internal ids are used by the game's tables but have no display name in the item or monster definitions, so nothing in the data says what a player sees for them. Some are certainly unused slots; the ones that are not are the question.

### Used as an item -- 87 id(s)

- `EquipmentStatues`
- `Fishing Twine` -- in `FishToolkitInfo`
- `Fly` -- in `FishToolkitInfo`
- `FoodG`
- `GemP17`
- `GemP2`
- `GemP26`
- `GemP27`
- `GemP28`
- `GemP29`
- `GemP3`
- `GemP31`
- `GemP32`
- `GemP4`
- `GemP40`
- `GemP41`
- `GemP42`
- `GemP43`
- `GemP44`
- `GemP48`
- `GemP49`
- `GemP5`
- `GemP50`
- `GemP51`
- `GemP52`
- `GemP53`
- `GemP54`
- `GemP55`
- `GemP56`
- `GemP57`
- `GemP6`
- `GemP7`
- `GemP8`
- `GemQ18`
- `GemQ20`
- `InvBag10` -- in `PlayerCapacities`
- `InvBag11` -- in `PlayerCapacities`
- `InvBag12` -- in `PlayerCapacities`
- `InvBag13` -- in `PlayerCapacities`
- `InvBag14` -- in `PlayerCapacities`
- `InvBag15` -- in `PlayerCapacities`
- `InvBag16` -- in `PlayerCapacities`
- `InvBag17` -- in `PlayerCapacities`
- `InvBag18` -- in `PlayerCapacities`
- `ObolGold`
- `Pdaily0`
- `Pdaily1`
- `Quest116`
- `Quest2`
- `TaskSa1`
- `TaskSa2`
- `TaskSa3`
- `TaskSa4`
- `TaskSb1`
- `TaskSb2`
- `TaskSb3`
- `TaskSb4`
- `TaskSb5`
- `TaskSbb1`
- `TaskSbb2`
- `TaskSbd1`
- `TaskSbd2`
- `TaskSbd3`
- `TaskSbd4`
- `TaskSbd5`
- `TaskSbd6`
- `TaskSc1`
- `TaskSc2`
- `TaskSc3`
- `TaskSc4`
- `TaskSc5`
- `TaskSc6`
- `TaskSe1`
- `TaskSe2`
- `TaskSe3`
- `TaskSe4`
- `TaskSe5`
- `TaskSz1`
- `TaskSz2`
- `TaskSz3`
- `TaskSz4`
- `Tasksy1`
- `Tasksy2`
- `Tasksy3`
- `Tasksy4`
- `Tasksy5`
- `Timecandy#`

### Used as a monster -- 15 id(s)

- `BirchTree2` -- in `MonsterDrops`
- `BirchTree3` -- in `MonsterDrops`
- `Boss6` -- in `MonsterDrops`
- `Fillerzz3` -- in `DungMobs`
- `GiantMobzz69` -- in `MonsterDrops`
- `GrasslandsBoss` -- in `MonsterDrops`
- `frogFiller1` -- in `MonsterDrops`
- `frogFiller1b` -- in `MonsterDrops`
- `frogFiller1d` -- in `MonsterDrops`
- `frogFiller3de` -- in `MonsterDrops`
- `frogFiller3drt` -- in `MonsterDrops`
- `frogFiller3ed` -- in `MonsterDrops`
- `frogFiller3fd` -- in `MonsterDrops`
- `shovel` -- in `CompanionDB`
- `slimmer` -- in `CompanionDB`

---

## 5. What are these cloud-save keys for?

A real cloud save carries **11** keys that the game's own save routine never writes, and that appear nowhere in the game's code. Every other key in the file is written by an `addSaveEntry` call that names the attribute behind it, so its meaning can be worked out; these cannot be, by anybody reading the game.

They look like they are written by the server rather than by the client. A sentence each would settle all of them:

- `CSver` -- holds 32.05
- `ServerGems` -- holds 14371
- `bun_a` -- holds 1
- `bun_c` -- holds 1
- `bun_d` -- holds 1
- `bun_e` -- holds 1
- `bun_h` -- holds 1
- `bun_i` -- holds 1
- `companions` -- holds list, 79 entries
- `playerNames` -- holds list, 11 entries
- `servervars` -- holds map, 78 keys

---

## 6. What is each of these runs of save slots?

**6** attributes have a run of consecutive slots that the game's own code only ever reads inside a loop, all together, never one at a time. Because no single slot is ever read on its own, nothing in the game attaches a word to any of them, and the run's meaning cannot be worked out from the code at all.

A few words on what each run is would settle them:

- `CogOrder` -- slots 228 to 251 (24 of them, read by 1 formula)
- `Cooking` -- slots 0 to 9 (10 of them, read by 1 formula)
- `Lv0` -- slots 1 to 9 (9 of them, read by 2 formulas)
- `Ninja` -- slots 60 to 99 (40 of them, read by 1 formula)
- `Refinery` -- slots 3 to 8 (6 of them, read by 1 formula)
- `Ribbon` -- slots 28 to 101 (74 of them, read by 1 formula)

---

## 7. What does each of these stretches hold, one per row?

**3** stretches of a save attribute are exactly as long as a table the game reads at the same position, and the attribute holds that table's rows more than once over. So each stretch is one quantity per row -- a level, a cost, a count -- and which quantity is what nothing in the code says.

One word each would settle them:

- `TowerInfo` -- slots 0 to 26, one per row of `TowerInfo` (27 rows); 27 of them already answered
- `TowerInfo` -- slots 27 to 53, one per row of `TowerInfo` (27 rows)
- `TowerInfo` -- slots 66 to 92, one per row of `TowerInfo` (27 rows)

---

## 8. Which picture is each thing on a map meant to show?

A map file lists everything standing on it: what kind of thing it is, where it stands, how big it is and which layer it is on. It does not say which of that kind's pictures the thing shows, and neither does anything else in the packaged files -- so every one of the 374 things placed across the maps can only be drawn as its kind's first picture.

A sentence on where that choice is made would settle every map at once:

- `Scenery` -- 176 placed across 47 maps, with 56 pictures to choose between
- `NPCs` -- 103 placed across 75 maps, with 123 pictures to choose between
- `Scenery2` -- 53 placed across 12 maps, with 93 pictures to choose between
- `Scenery3` -- 40 placed across 24 maps, with 57 pictures to choose between
- `Portal` -- 2 placed across 1 map, with 9 pictures to choose between


## 9. What is in these entries that nothing reads?

**60** entries across **8** ragged sections that no
formula reads and that hold only numbers, so there is nothing to go on but
the numbers themselves. They are printed below. A ladder of costs, a run of
levels, a list of ids into another table -- any of those would be an answer.

### `HolesInfo` -- 32 entries

- `[0]` w60: 57, 57, 228, -29, 183, 0, 216, -150, 96, -219, 255, -45, 175, -28, 257, -36, …
- `[1]` w30: 0, 0, 8, 0, 0, 7, 0, 0, 0, 0, 10, 2, 2, 4, 3, 6, …
- `[2]` w18: 289, 208, 253, 244, 324, 244, 289, 282, 219, 282, 358, 282, 253, 321, 324, 321, …
- `[3]` w24: 497, 210, 443, 210, 432, 264, 454, 318, 486, 264, 551, 210, 540, 264, 562, 318, …
- `[4]` w24: 698, 207, 751, 214, 769, 258, 716, 251, 663, 244, 681, 288, 734, 295, 752, 339, …
- `[5]` w18: 289, 208, 253, 244, 324, 244, 289, 282, 219, 282, 358, 252, 253, 321, 324, 321, …
- `[6]` w24: 497, 210, 443, 210, 432, 264, 454, 318, 486, 264, 551, 210, 540, 264, 562, 318, …
- `[7]` w24: 698, 207, 751, 214, 769, 258, 716, 251, 663, 244, 681, 288, 734, 295, 752, 339, …
- `[8]` w2: 12, 21
- `[9]` w4: 12, 11, 12, 32
- `[10]` w6: 12, 2, 12, 21, 12, 41
- `[11]` w8: 10, 6, 3, 24, 21, 19, 14, 37
- `[12]` w2: 13, 13
- `[13]` w4: 3, 13, 24, 13
- `[14]` w6: 13, 5, 2, 22, 24, 22
- `[15]` w8: 3, 3, 24, 3, 3, 24, 24, 24
- `[16]` w2: 12, 12
- `[17]` w4: 5, 5, 18, 20
- `[18]` w6: 3, 7, 21, 7, 12, 21
- `[19]` w8: 12, 1, 1, 12, 23, 12, 12, 23
- `[23]` w120: 316, 639, 291, 372, 409, 533, 264, 409, 400, 600, 240, 400, 390, 556, 217, 382, …
- `[38]` w8: 3, 2, 5, 0, 4, 1, 6, 7
- `[39]` w7: 1, 4, 6, 11, 16, 21, 26
- `[48]` w24: 689, 185, 808, 146, 855, 61, 776, 6, 726, 89, 659, 2, 616, 104, 556, 24, …
- `[56]` w9: 3, 4, 2, 4, 4, 1, 1, 1, 1
- `[57]` w12: 4, 3, 2, 3, 4, 3, 1, 1, 1, 1, 1, 1
- `[58]` w12: 1, 4, 2, 4, 3, 4, 1, 1, 1, 1, 1, 1
- `[64]` w8: 21, 14, 8, 3, 3, 3, 3, 0
- `[66]` w10: 7, 3, 20, 17, 22, 11, 14, 5, 17, 13
- `[72]` w44: 15, 16, 17, 26, 27, 28, 14, 18, 25, 29, 37, 39, 24, 30, 8, 19, …
- `[73]` w44: 15, 16, 17, 26, 27, 28, 25, 29, 14, 18, 5, 38, 4, 6, 37, 39, …
- `[74]` w44: 13, 14, 15, 16, 17, 18, 19, 27, 4, 6, 26, 28, 12, 20, 3, 7, …

### `NinjaInfo` -- 8 entries

- `[0]` w12: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[1]` w12: 0, 0, 13, 19, 21, 22, 10, 21, 17, 15, 8, 18
- `[2]` w12: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[4]` w106: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, …
- `[5]` w106: 0, 0, -1, -1, 0, 1, 0, -1, 0, 0, -1, -1, 0, 0, -1, -1, …
- `[6]` w12: 0, 200, 650, 150, 350, 720, 180, 600, 760, 300, 170, 650
- `[7]` w12: 0, 2, 3, 4, 4, 5, 6, 6, 6, 7, 10, 11
- `[24]` w50: 0, 12, 5, 8, 22, 27, 18, 1, 17, 24, 19, 25, 13, 16, 26, 7, …

### `RANDOlist` -- 1 entry

- `[97]` w9: 9999999, 172800, 86400, 57600, 43200, 28800, 14400, 7200, 3600

### `RandoListo2` -- 1 entry

- `[3]` w18: 85, 143, 162, 165, 55, 256, 244, 166, 106, 306, 196, 311, 325, 210, 279, 328, …

### `Research` -- 3 entries

- `[12]` w32: 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, …
- `[13]` w5: 200, 170, 100, 65, 52
- `[17]` w32: 0, 0, 2, 5, 1, 6, 7, 9, 1, 1, 1, 1, 4, 4, 7, 4, …

### `RiftStuff` -- 2 entries

- `[3]` w70: 80, 80, 10, 170, 0, 150, 150, 270, 90, 0, 90, 215, 210, 163, 60, 80, …
- `[6]` w14: 0, 180, 60, 290, 100, 150, 230, 320, 0, 345, 0, 180, 60, 290

### `ShopQTY` -- 7 entries

- `[0]` w26: 750, 750, 750, 5000, 500, 400, 400, 400, 1000, 12, 24, 16, 1, 3, 4, 1, …
- `[1]` w14: 1000, 1000, 1000, 500, 500, 6, 1, 1, 1, 2, 1, 1, 30, 1
- `[2]` w21: 25000, 25000, 25000, 10000, 1, 12, 24, 16, 20000, 20000, 20000, 1, 1, 1, 1, 1, …
- `[3]` w13: 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1
- `[4]` w23: 25000, 25000, 25000, 99, 99, 12, 30, 21, 20000, 20000, 20000, 1, 1, 1, 1, 1, …
- `[7]` w13: 1, 1, 7500000, 7500000, 200000, 12, 30, 21, 1, 1, 1, 1, 1
- `[8]` w13: 10, 10, 9000000, 9000000, 1, 4, 4, 4, 1, 1, 1, 1, 1

### `Spelunky` -- 6 entries

- `[3]` w12: 2, 10, 2, 1, 2, 3, 1, 1, 4, 1, 1, 1
- `[8]` w15: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[9]` w15: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[10]` w7: 23, 40, 50, 60, 85, 130, 35
- `[11]` w7: 1, 2, 4, 7, 15, 50, 250
- `[12]` w7: 1, 2, 3, 4, 7, 15, 25


## 10. What are these growth functions?

**11** rows name a growth function that is not one of the thirteen `_customBlock_ArbitraryCode5Inputs` has a branch for. Each is either a branch somewhere else, or a word in that column that is not a growth function at all. Positions count from 0.

- ClassFamilyBonuses column 3 -- `txt` on 11; 31 row(s) of the same column name one of the thirteen

---

## 11. Questions added by hand

**49** questions that reading the data cannot raise, because the answer is not in it. The 10 above are found by sweeping the shipped tables and the shipped code; these were written out one at a time, and each says below why nothing could find it.

### What does each of the Qindicator pictures mean, and Qindicator6 in particular?

*About `Qindicator0.png through Qindicator6.png`.*

They are the markers drawn above an NPC, and the game picks between them. Column 2 of `MainQuests` is compared against the player's dialogue position to decide whether `Qindicator6.png` is drawn, so that column reads as "the index at or past which this NPC shows indicator 6" -- but what indicator 6 means to a player is not written anywhere. `99999` sits in that column for NPCs that never run out and `20` for the Picnic Stowaway. The same answer would settle the first element of `MainQuests`' third list, which is pushed into `DummyList3` alongside a value that goes to `setYForImage` and is read nowhere else observed.

Why this one is written out rather than found: the answer is a picture's meaning, which nothing in the shipped data states. The derived questions ask about columns of a table and about slots of a save, and this is neither.

### Which column of PetStats is filled in via RANDOlist entry 55?

*About `PetStats`.*

The developer's own notes annotate `PetStats` as `[ Name, Base Gene type, Filler, Filler, Filler, Index of pet in the chain ]` and add "filled in via RandoLIST #55" beside a remark about breeding difficulty. The two candidates are the gene type and the chain index. Compared position by position, `RANDOlist[55]` matches the gene type on 3 of 71 rows and the chain index on 4 of 71, so the shipped column looks like a placeholder the game overwrites at load rather than either of them.

Why this one is written out rather than found: the note that raises it is in a document beside the game rather than in the game, and the measurement rules both candidates out instead of choosing one. Nothing in the bundle can pick between two columns that both fail.

### Which column of a GuildBonuses row is the guild size the small-guild bonus stops at?

*About `GuildBonuses`.*

The sentence is "+}% GP earned if your guild has ] members or less", and the row is `[Bonus_GP_for_small_guilds, 194, 335, <the sentence>, 200, 50, decay, 50, 0, 2, 10, 10]`. Both 200 and 50 read as a guild size. Columns 5, 7 and 6 look like a growth curve -- 50, 50, decay -- which would leave 200, but nothing confirms it: no rule anywhere in the game reads `CustomLists.GuildBonuses` at all.

Why this one is written out rather than found: the derived list of unnamed columns is built from columns something reads. Nothing reads this table, so no reader exists to name a column by, and the question is which of two numbers a sentence means.

### Which column of a CoralReef row is the number of extra Trophy slots the Gallery upgrade gives?

*About `CoralReef`.*

The sentence is "The Gallery gives +{% higher bonuses, @ and has +} more slots for Trophies". `{` is the per-level bonus, as it is everywhere. `}` is a slot count and the row holds ten unnamed numbers, more than one of which could be it. No rule reads `CustomLists.CoralReef` at that position.

Why this one is written out rather than found: the same shape as the GuildBonuses row above: nothing reads the table, so there is no reader to name the column by.

### What is each of these entries a list of? NinjaInfo 31; Research 19 and 40; Spelunky 2, 35 and 38; EmperorBon 0.

*About `NinjaInfo, Research, Spelunky and EmperorBon`.*

These four tables are stored the other way up from the rest: the table is a list of purposes and each purpose is a whole list of sentences, so `NinjaInfo[38]` is 35 bonuses and `NinjaInfo[38][0]` is one of their descriptions. Six of the twenty purposes that carry a substitution mark are identified from the rule that reads them -- `NinjaInfo[38]` is read by `VotingBonusz`, `NinjaInfo[41]` by `MeritocBonusz`, `Research[34]` by `KnowledgeBonusTOT`, `Spelunky[18]` by `BigFishCost`, `Spelunky[20]` by `LoreEpiBon`, and `Research[36]` names itself as the sushi unlock bonuses. Seven more are identified from the screens that draw them: `Research[4]` is the research shapes' effects, `Research[24]` the stickers', `Spelunky[23]` the Dancing Coral's, `Spelunky[25]` the Coral Kid's upgrades, `Spelunky[27]` and `Spelunky[30]` the Clamworks upgrades and promotions, and `Spelunky[40]` Bubba's gifts. The eight listed here are read by no rule and were matched to no screen.

Why this one is written out rather than found: an entry is normally named from the rule that reads it. No rule reads any of these, so the sweep has nothing to name them by and reports them as unreachable rather than asking.

### What takes the Clown off GrasslandaTown, given that nothing on the map does?

*About `GrasslandaTown and zDesertaTown`.*

`GrasslandaTown` places `NPCs 19` at (158, 280) and its own `init` gives it the picture `Clown`. Nothing anywhere in that map's code hides it, recycles it or asks a question about it -- it is set up and left alone -- and a screenshot of `GrasslandaTown` does not show it. `zDesertaTown` places the same picture as `NPCs 20`, its code says no more about that one than `GrasslandaTown`'s does about this one, and a screenshot of `zDesertaTown` does show it. So one of the two is taken away by something that is not the map, and the likeliest reading is that it stands in for the arcade until `zDesertaTown` is reached.

Why this one is written out rather than found: the map's own code is the only thing that says what a map holds, and here it says the actor is there. Nothing in the shipped tables or in any map's code names it again, so there is no reader to ask.

### What does SummonEnemies entry 3 do for each opponent, and what difficulty does opponent 20, Bob and his Boops of Death, have?

*About `SummonEnemies`.*

Entries 1 and 2 are subtracted from the enemy picture's x and y when a battle unit is drawn. Entry 3 (samples 8, 9, 10) is pushed onto each spawned unit's list after its position values, and its use from there was not traced. In entry 8, the difficulty, opponent 20 holds `_` where every other named opponent holds a number; it sits inside the run of yellow opponents 20-31.

Why this one is written out rather than found: entry 3 is carried along with a spawned unit, not read by a formula, so no reader names it; and a missing difficulty is a gap in the data rather than a column to ask about.

### What are NinjaInfo entry 0, entries 4 and 5, and the third value of each Multi Meritocracy triple in entry 41 for?

*About `NinjaInfo`.*

Entry 0 holds one value per sneaking floor, `0` on all twelve, and no read of it was found. Entries 4 and 5 hold 106 values each (`0, 0, 0`, and -1 from position 16; `0, 0, -1`): they are the x and y offsets of a picture on a ninja actor, indexed by its current animation frame. In entry 41 each bonus is three values -- text, amount, and a third that is `0` in all 28 and read nowhere. In entry 38, the Bonus Ballot's, the third value (0, 3, 4, 5 or 6) is the threshold below which the bonus gives nothing; the account value compared against it is `PixelHelperActor[3]`, read through a screen's `_GenINFO[58]`, and its nonzero thresholds appear to follow the skill's world (Refinery 3, Sailing 5, Sneaking 6).

Why this one is written out rather than found: entry 0 and the meritocracy value are read by nothing; entries 4 and 5 are read only as drawing offsets; and the ballot threshold is named, but what the save value it is compared with counts is not in the data.

### What do Research entries 12 and 17 choose for each Minehead opponent?

*About `Research`.*

Both are indexed by the opponent's id. Entry 12 (values 0-4) selects an entry of Research 13 (image scale 200, 170, 100 ...), 14 and 21 (offsets) when the head is drawn, which reads as a head shape or size class. Entry 17 (samples 0, 0, 2) selects a colour set from Research 18 (`255,236,223;228,176,146;96,64,52`) and Research 22 for the name letters and the head. The name `Brainhead` is opponents 20 and 21 alike.

Why this one is written out rather than found: both are read only by the drawing code, which chooses a picture with them; nothing states what the classes are called.

### What does the counter on the eighth line of Orion's panel count, and what are the bonuses in column 4 of Owlz rows 21-24?

*About `Owlz`.*

Orion's side panel shows eight lines: line 0 is the feather rate, lines 1-6 are his bonuses (column 4 of rows 1-6), and line 7 is row 7's `{` filled from `OptionsListAccount[264]` in comma notation. Poppy's panel reads column 4 of rows 10-16 and stops at 16. Rows 21-24 hold `+{%_Accuracy`, `+{%_Total_DMG`, `+{%_AFK_Gains` and `+{%_Cash` in column 4, and nothing reads that column of those rows; their columns 0, 1, 2, 5 and 6 are read.

Why this one is written out rather than found: one is a save slot's meaning and the other is text no screen shows yet; neither is a column of a table something reads.

### What is value 2 of the third element of each MapDetails row?

*About `MapDetails`.*

The third element of a MapDetails row is the map's label on the world map: its first two values are the label's x and y (`9999` on maps without a label). Value 2 is 0 on 151 maps and 1 on 176, and it is pushed into the world map's draw list beside the label position.

Why this one is written out rather than found: the value sits inside a nested list rather than in a column of the row, so the question about unnamed columns cannot address it.

### Why are RandoListo2 entries 6 and 7 read at min(round, 9) and min(round, 12) in the Bog Log?

*About `RandoListo2`.*

Entry 6 (`1, 1, 1, ...`) and entry 7 (`1, 1, 2, ...`) are read per guess round of the Bog Log game, clamped at 9 and 12. Entry 6 reads as the number of death cards among 10, drawn with `randomInt(0,9)`, and entry 7 as the hours won. Both lists change up to round 12.

Why this one is written out rather than found: the question is why two clamps differ, which is design intent rather than data.

### What does each value of position 3 of a WorshipInfo wave mean, and what is 5?

*About `WorshipInfo`.*

Each Worship trial is 30 waves, each wave a group of values. Position 3 takes values 0-5; 24 waves hold 5. The wave readout gives values 1-4 their own fonts (315, 475, 137, 223) and anything else the default (316).

Why this one is written out rather than found: the value chooses a font and nothing else, so no formula reads it and no reader names it.

### Which CogMatrices entry belongs to which boost cog?

*About `CogMatrices`.*

CogMatrices holds 11 entries of relative grid positions, for example `[[0,1],[0,-1],[1,0],[-1,0]]` for entry 0. Entries 6 and 7 are `[[0,0]]`, and entry 9 equals entry 0.

Why this one is written out rather than found: the cogs are chosen by a number computed from the cog's kind, and the mapping from kind to entry is not written as a table.

### Which character slots do NewCharLvReq entries 23-37 gate?

*About `NewCharLvReq`.*

Entries 0-5 are 0, 8, 30, 70, 150 and 300, the class levels at which character slots open; `99999` marks a slot that never opens by level. Entries 23-37 (6000, 7000, 8000, ...) are reached only when bought slots shift the index.

Why this one is written out rather than found: which purchase shifts the index, and by how much, is set by the account's purchases, not by the table.

### What are ObolXYcoords entries 2 and 3 for?

*About `ObolXYcoords`.*

Entries 0 and 1 are the personal and family obol slots: position, shape and the level at which each opens. Entry 2 holds three groups like `[314,167,-1,0]` and entry 3 one, `[960,540,4,0]`. The obol level check does not read them.

Why this one is written out rather than found: nothing reads them, so there is no reader to name them by.

### What is the first value of a ClassAccountBonus row?

*About `ClassAccountBonus`.*

For rows 0-5 it is bonus text (`%_Rare_Drop_Chance`); after that it looks like a class name, but it differs from `ClassNames` at 15 indices -- row 11 is `DEATH_BRINGER` where `ClassNames[11]` is `NOPE`, and row 31 is `WIZARD` where `ClassNames[31]` is `MAGE`. The rows are collected into `_ClassAccountBonuses`; the second value is the level offset the family bonus counts from.

Why this one is written out rather than found: the value is collected into a list whose use was not traced, and it disagrees with the class table it seems to copy.

### Is the { inside each line of RANDOlist entry 101 a separator between the skill bonus and the account bonus, and which statistic does each value of entry 59 raise?

*About `RANDOlist`.*

Entry 101 holds the eight Sneak Mastery ranks, one line each, such as `Gemstone_Ninja_Knowledge_{_+30%_DROP_RATE`; the screen draws seven of the eight. Entry 59 holds the Pen Pals minigame bonuses (5, 5, 15, ...), awarded at scores of 25, 50, 75 and so on; the formulas that consume them were not traced.

Why this one is written out rather than found: the first is a question of text layout, and the second needs the consumer of each value, which is not a table.

### Where does the game keep the boss of each sneaking floor?

*About `NinjaInfo, sneaking floors`.*

Each floor's detection, door strength, coin and experience gains and loot table are in `NinjaInfo` (entries 3 and 9-23). A boss per floor, such as the first floor's `Safe Room`, matched no list.

Why this one is written out rather than found: no list holds it, so there is nothing to sample.

### What number is slot 344 of OptionsListAccount, the jackpot countdown, meant to start from in each event, and is the number the jackpot text shows the same one?

*About `OptionsListAccount, slot 344`.*

The slot is set to a literal when play starts, in `ActorEvents_266`'s `_customBlock_OnPlayStart4`, and lowered by 1 on each play in `ActorEvents_670`'s `_event_OwlEvent`; the screen writes `Jackpot_Guaranteed_in_` + the slot + `_plays!`. The literal changes with the event: 58 in version 1.00, 38 from 1.00e, 49 from 1.04, 39 from 1.06, 48 from 1.09, 52 from 1.13 and 59 from 1.19. Player-written guides print 50, and 60 for the 4th Anniversary.

Why this one is written out rather than found: the code holds one start value per version and the guides another; which one players meet is not in the bundle.

### What does slot 324 of OptionsListAccount count?

*About `OptionsListAccount, slot 324`.*

Every event minigame's prize tiers add to it beside the Event Points of slot 310, such as 10 and 10 on the wheel's top prize. The Skeleton Key (`Quest120`) adds 1 to it with the line `You_got_a_Cosmic_Ball!_Check_it_in_Arcade_Shop,_use_them_to_double_the_bonus_of_any_LV._100_upgrade!`, so it reads as the Cosmic Ball count.

Why this one is written out rather than found: a slot of a save list is named only by what reads it, and what spends the slot was not traced.

### Is slot 383 of OptionsListAccount the count of Prisma Bubble fragments?

*About `OptionsListAccount, slot 383`.*

The Daily Dig adds its amount to it with the line `The_treasure_was_Prisma_Bubbles_for_Alchemy!`, the Skeleton Key adds 1 with `You_got_a_Prisma_Bubble_fragment!_..._you_need_10_for_a_full_Prisma!`, and the Summer Break 2025 Buried Treasure prizes (versions 1.00 to 1.05a) add 20, 8 and 4 to it.

Why this one is written out rather than found: a slot of a save list is named only by what reads it, and what spends the slot was not traced.

### Do slots 385 and 386 of OptionsListAccount hold the last Daily Dig treasure found and the number found, and is 25 a limit per event or for ever?

*About `OptionsListAccount, slots 385 and 386`.*

Typing `dig` pays out only while slot 385 is below field 0 of the server string `EventFun` and slot 386 is below 25; a find sets slot 385 to field 0 and adds 1 to slot 386. Nothing observed resets slot 386.

Why this one is written out rather than found: whether the count is ever reset is decided outside the code that reads it.

### What does slot 615 of OptionsListAccount record, and is it ever cleared?

*About `OptionsListAccount, slot 615`.*

While an event runs, a monster kill drops the Pet Bonus Token (`Quest119`) unless the token is held and the slot is not 0; the drop sets the slot to 1. The same kill drops `Quest111` and `Quest114` whenever they are not held.

Why this one is written out rather than found: a flag's meaning and its reset are not stated where it is set.

### What does slot 337 of OptionsListAccount unlock when it is 1?

*About `OptionsListAccount, slot 337`.*

It is set to 1 by the top two prize tiers of the Giftmas 2025 ticket (version 1.04, which also give cooking ribbons 15 and 13) and whenever the server's `EventActive` is `ValOn`.

Why this one is written out rather than found: a flag is named only by what reads it, and no reader of the slot was observed.

### Are these the six fields of the server string EventFun: the treasure's id, map, node, x position, kind and amount?

*About `EventFun`.*

The `dig` chat command splits `EventFun` on commas. Field 0 is compared with slot 385 of OptionsListAccount; field 1's world (field 1 / 50) and map must match the player's; field 2 must be the player's node; field 3 must be within 80 of the player's x. Field 4 is the kind: 0 drops 25 gem piles of field 5 / 25, 1 adds field 5 event plays (slot 325), 2 adds field 5 Prisma Bubbles (slot 383), 3 drops the event's box twice, field 5 / 2 each, and 4 drops `Quest89` Event Points twice, field 5 / 2 each.

Why this one is written out rather than found: the day's values live on the server, not in the bundle; only their reading is shipped.

### In versions 1.04 to 1.05a the event status tests two times, 1764600471000 and 1767192471000; is the first the event's start, and why do other versions test only one?

*About `_customBlock_eventStatus`.*

The status block returns `On` while the server's `EventActive` names the event and the clock is before the end time (plus `EventTimerBypass` days). 1764600471000 is 2025-12-01 14:47:51 UTC and 1767192471000 is 2025-12-31 14:47:51 UTC, the Giftmas 2025 window; every other version compares one time, the end.

Why this one is written out rather than found: which time the server treats as the start is a server setting, not in the bundle.

### Does Research have a Skill Mastery in the Rift, and if so, what are its seven lines?

*About `scripts.ActorEvents_481`.*

The Rift's mastery screen clamps the selected skill with `Math.min(18, ...)` on `_GenINFO[92]`, so it selects skills 0 to 18: the eighteen words in `_GenINFO[96]` (MINING to SUMMONING) and skill 18, whose lines are the screen's own Spelunking list. Entries 19 to 23 of `_GenINFO[96]` are FILLER. The same holds in all 53 builds examined. If a twentieth skill were selectable, the screen would draw the general lines of `_GenINFO[95]` with its word: +25% EXP GAIN, +10% EFFICIENCY, +5% TOTAL DAMAGE, +10% ALL SKILL EXP, +5% ALL SKILL EFFICIENCY, +1% PRINTER OUTPUT, +25% ALL SKILL EXP.

Why this one is written out rather than found: whether a skill the screen cannot select still has a mastery is a design question, not in the bundle.

### In the Sneak Mastery line +30_Max_LV_for_Sneaking_Items_{_1.10#_DMG_MULTI, is the # drawn as a multiplication sign?

*About `RANDOlist[101]`.*

The entry holds eight lines, each split in two by `{`: the sneaking bonus and the account bonus. This is the only one with `#`. Elsewhere in the game's text `#` is replaced by a count the player has, and nothing replaces it in this line.

Why this one is written out rather than found: what a character looks like in the game's font is not in the bundle.

### What are these 13 server variables for, given that the game's code in 1.22 never reads them: A_empoExpon, CompBatch, EventOddz, EventVal1, LetIOSin, PristineCharm, RandomTest, RemoveVials, Test, TestData, WhateverKeyYouWant, tgt_RPid and tgt_req?

*About `_vars`.*

The `_vars` document held 78 variables on 2026-09-28. The 1.22 code reads 65 of them, every one by a literal name through `getServerVarLoad`, `getServerVarLoadString` or `getServerVarLoadList` -- 321 reads in all -- and none of these 13. `tgt_req` is `[0, 150, 300, 400, 500, 600, 700, 99999]` and `tgt_RPid` is `[3, 1, 0]`; `tgt_EoS` and `tgt_season`, which the code does read, sit beside them. Whether the others are retired, reserved for a coming update, or read by something other than the game is not in the data.

Why this one is written out rather than found: the variables live on the server, not in the bundle, and the bundle only shows which of them it reads.

### Is the World 7 map uAquaB10, named fillername, a map still to come, and what will it be called?

*About `MapName`.*

Map 324 is `uAquaB10`, and `MapName` gives it the name `fillername`. Its `MapDetails` row places a world-map node at (729, 213), between Ancient Fissure and Pirate Mess Hall, with the third label value 0, so the world map draws it even while it is locked. The other 23 World 7 maps have real names; `uAquaA13` and `uAquaA14` are named `Unused` and have no node. The wiki leaves map 324 off its map until it has a name.

Why this one is written out rather than found: the name is a placeholder in the data, and whether a map is planned for the slot is not in the bundle.

### Which opponents does the World 7 summoning stone field in its 16th and 17th fights, given that DeathNoteMobs[6] names w7b11 and w7b12 there and SummonEnemies has no opponent for either?

*About `DeathNoteMobs[6]`.*

The summoning screen gives the World 7 stone 18 fights (`W7sumfightsunlocked` returns 18) and picks fight `p` as `SummonEnemies[0].indexOf(DeathNoteMobs[6][p])`. DeathNoteMobs[6] lists w7a1 to w7a12, w7b1, w7b2, w7b3, w7b11, w7b12, w7b4 to w7b10, in that order, so its first 18 entries end at w7b4. SummonEnemies[0] ends at w7b8 and holds neither w7b11 nor w7b12, so `indexOf` returns -1 for fights 16 and 17. Its other lists end at w7b6: w7b7 and w7b8 have an id and no opponent. The opponents SummonEnemies names for World 7 are w7a1 to w7a12 and w7b1 to w7b6, eighteen in all, of which w7b5 and w7b6 fall after the 18th fight.

Why this one is written out rather than found: which opponent the game means where its list names one it has not written is a design question, not in the bundle.

### What were HolesInfo entries 5 to 19, 43 and 74 for, given that nothing in the game reads them?

*About `HolesInfo`.*

Entries 5, 6 and 7 are copies of entries 2, 3 and 4, the positions the Caverns' cosmic screen draws at. Entries 8 to 19 are twelve short lists of small numbers (`12,21`; `12,11,12,32`; `12,2,12,21`), four of each length 2, 4, 6 and 8. Entry 43 is the single word `lol`; entry 74 is 44 numbers like entries 72 and 73, which a minigame shuffles, but no code reads 74.

Why this one is written out rather than found: the entries are read nowhere, so no rule or function names them, and whether they are leftovers or waiting for content is not in the bundle.

### What are RANDOlist entries 39, 52, 56 and 97 for, given that nothing in the game reads them?

*About `RANDOlist`.*

Entry 39 is `DungCredits1, DungCredits2`, the same as entry 28, which the inventory reads to use a stack whole. Entry 52 is twelve map numbers (`1, 16, 28, 51`). Entry 56 is 61 small numbers (`0, 2, 7, 0`). Entry 97 is nine durations (`9999999, 172800, 86400, 57600`), whole days and parts of days in seconds.

Why this one is written out rather than found: the entries are read nowhere, so no rule or function names them, and whether they are leftovers is not in the bundle.

### Are Research entry 31, NinjaInfo entry 0 and Spelunky entry 1 placeholders, given that nothing in the game reads them?

*About `Research[31], NinjaInfo[0], Spelunky[1]`.*

`Research[31]` is the single word `lol`. `NinjaInfo[0]` is twelve zeroes. `Spelunky[1]` is twelve copies of `Name0`.

Why this one is written out rather than found: the entries are read nowhere, so no rule or function names them.

### What is the system called whose six flavours are SALTY, SPICY, SWEET, SMOKY, SOUR and SAVORY, and whose save attribute is CookMaster?

*About `RandoListo2[8], RandoListo2[9], RandoListo2[10]`.*

`RandoListo2[9]` names the six flavours, drawn beside `CookMaster[2][i]`. `Summoning2("BonusAmountcook", t)` is `RandoListo2[8][t] * CookMaster[2][t]`, so entry 8 (`200, 1, 30, 10, 2, 20`) is each flavour's bonus per level. Entry 10 holds twelve glyphs drawn on the same screen. The flavours are not the Cooking skill's spices, which are a different list.

Why this one is written out rather than found: a system's name as players know it is not in the bundle; the code calls the save attribute CookMaster and nothing else names the screen.

### In each Worship trial's path, what does a node flagged 0 in WorshipNODESnETC's second list do, where a node flagged 1 makes the enemy walk to the node's far end?

*About `WorshipNODESnETC`.*

`WorshipNODESnETC[trial]` is two lists of the same length: the map nodes the enemies walk, in order, and a 0 or 1 for each. Where the flag is 1 the game tests the enemy's position against `NodeLength` of that node before moving it on (`x > -80 + NodeLength[node]`). Trial 0's path is nodes 4, 3, 5 with flags 0, 0, 1.

Why this one is written out rather than found: the flag is read by movement code whose effect on the screen is not a value; the derived questions ask about table columns that a rule names.

### What does a Spelunking tool's second number, in Spelunky entry 11, do to the rock it hits?

*About `Spelunky[11]`.*

For the selected tool, `Spelunky[10]` is how near a rock must be to be hit, `Spelunky[12]` the stamina a swing costs and `Spelunky[13]` the tool's name (Hammer, Mace, Mallet, Flail, Warhammer, Scepter, Mjolnir). `Spelunky[11]` (`1, 2, 4, 7, 15, 50, 250`) is handed to what the swing hits and fills the `#` of the shop's best-tool line, and reads as the tool's strength.

Why this one is written out rather than found: the value is pushed into an object the cave code reads by position, and what the rock does with it is not a named rule.

### In NinjaInfo entry 29, what are the two numbers before each golden food?

*About `NinjaInfo[29]`.*

The entry is read in threes: `41, 6, PeanutG, 12, 292, ButterBar, ...`. `Ninja("EmporiumBonus", 1)` loops over it and reads the third of each three as a golden food item. The first two numbers of each three are not read by that loop.

Why this one is written out rather than found: no rule reads the two numbers, so nothing names them.

### What do the Breeding genes listed in RANDOlist entry 76 have in common?

*About `RANDOlist[76]`.*

When a pet's friendly effect is active, a stored pet whose gene is in the list has a 30% chance to trigger. The list is 16 gene numbers (`0, 1, 6, 7`).

Why this one is written out rather than found: the list is tested against a gene and no rule names what the genes share.

### Which item or event rolls the obol tables in RANDOlist entries 22 and 23?

*About `RANDOlist[22], RANDOlist[23]`.*

Each entry is pairs of an obol and a threshold (`ObolSilver0, 7, ObolSilver1, 14`); a roll between 67 or 65 and 100 takes the first obol whose threshold it is under. The code that rolls them sits beside the other item-use outcomes but is reached through a condition that names no item.

Why this one is written out rather than found: the roll's trigger is a condition on a state value, not an item or a table the derived questions follow.

### What do the monster lists RANDOlist entry 104 and NinjaInfo entry 30 track?

*About `RANDOlist[104], NinjaInfo[30]`.*

`RANDOlist[104]` is 78 monsters in world order; killing the one at the position `OptionsListAccount[336]` holds advances it, beside achievement 239. `NinjaInfo[30]` is ten bosses (`slimeB, poopBig, babayaga, babaHour`) that the `OverkillQTY` rule of the workbench tests a kill against.

Why this one is written out rather than found: both lists are tested against a monster, and what the test grants is held in save values nothing names.

### Should Cell Metabolism boost Cell DMG for every 10 combined Cell LVs, as its text and its total say, or for every 100, as the damage rule applies it?

*About `JellyUPG`.*

Row 32 of `JellyUPG`, Cell_Metabolism, reads `Boost_the_DMG_of_all_cells_by_+{%_for_every_10_combined_LVs_of_all_Cells!_@_Total_bonus:_+$%_all_Cell_DMG`, and the upgrade screen fills its `$` with `UpgradeQTY(32) * floor(CellLV_tot / 10)`. `CellDMG`, which the cells' damage is multiplied by, applies it as `1 + UpgradeQTY(32) * floor(CellLV_tot / 100) / 100`: one step per 100 combined levels, so the damage is a tenth of what the screen's total shows.

Why this one is written out rather than found: the text and the rule disagree, and which one is meant is a design question the bundle cannot settle.

### In Grandfrog's Gazebo, what does chopping compare with the number that rises from 7 to 26 by stage before it summons a frog?

*About `DungAction("ChopTree")`.*

`_customBlock_DungAction("ChopTree", 1, i)` sets `DungActDN` to 7, 10, 18 or 26 by the stage (`_DungINFO[0]`) and summons the stage's frog when `i >= DungActDN`. The popup beside it names the hatchet by the keys `copper`, `iron`, `plat` and `void_imperium`.

Why this one is written out rather than found: the number is compared with the action's third argument, and no table or rule names what that argument counts.

### What does each of the twelve numbers of a food tier's odds weigh on the companion banner that is not Legacy?

*About `RunCodeOfType("COMP_foodtypeOdds")`.*

For Legacy the rule answers one multiplier per tier (1, 1.25, 1.6, 2, 3). For the other banner it answers twelve numbers per tier: tier 0 is `0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66`, tier 1 `0.6,0.7,0.7,2.66,...`. They repeat in threes.

Why this one is written out rather than found: the rule returns the twelve as one string, and no table names what a position stands for.

### Does an egg's rarity change which mob hatches next, and by how much?

*About `Breeding[0]`.*

An egg's rarity (`Breeding[0][slot]`, 1 to 11) multiplies the Breeding EXP it gives by `1.85^rarity` and its pet's power by `.2*rarity + .3*floor((rarity+1)/4) + 1`. `Breeding("3rdMulti")` gives `1 + .25*r^1.4 + (r/3)^6` from the first slot's rarity, which is 1.25, 1.75 and 3.16 for rarities 1 to 3.

Why this one is written out rather than found: no rule located that reads the rarity gives a chance of the next mob, so there is nothing to derive the question from.

### When an obol is rerolled, how are its new stats chosen?

*About `ObolRerollCostFrag, ObolRerollCostMoney`.*

The reroll's costs are `RunCodeOfTypeXforThingY("ObolRerollCostFrag")`, `ceil(.8 * sellPrice)` fragments, and `("ObolRerollCostMoney")` coins. Combining two obols succeeds on `1 == randomInt(1, round(4 + ID))`.

Why this one is written out rather than found: neither cost's call site draws the stats, and nothing that names the reroll does.

### Which keychains drop with which tier, and what do EquipmentKeychain25 to 29 roll?

*About `keychainn`, `GiveItem`, `DungKEYCHAINS`.*

`keychainn(e)` draws a keychain's two bonuses from `RANDOlist[45 + e]` for `e` of 0, 1 or 2, and the second is a copy of the first 22.5% of the time. GiveItem fills `UQ1`/`UQ2` of any item whose name contains `EquipmentKeychain` from a generated list. EquipmentKeychain0 to 24 are rolled keychains. EquipmentKeychain25 to 28 (Eye Owe Ess, Key to Desert, Mountains, Purgatory) have `UQ1txt`/`UQ2txt` of `"0"` and no `DungKEYCHAINS` row. Which `e` each keychain is generated with, and whether GiveItem's roll replaces the fixed `UQ` bonuses of EquipmentKeychain29 (`%_MONEY` 30, `%_DAMAGE_MULTI` 5), is decided by a caller that the logic export does not hold.

Why this one is written out rather than found: no extracted rule calls `keychainn` or sets the generated list GiveItem reads.

### In Gaming, what is the switch that makes every sprout grow 100 times slower?

*About `GamingStatType("SproutGrowthTime")` and `OptionsListAccount[411]`.*

A sprout's growth time is `5000 * (1 + 99 * OptionsListAccount[411])` divided by its speed bonuses, so the time is a hundred times longer while slot 411 is 1. The Gaming screen flips slot 411 between 0 and 1 when a button at (600-700, 150-190) is pressed, and on each flip runs `GardenETC` on every growing sprout. The screen draws a different glyph for each state (`D` for 0, `E` with `H` for 1). Which control this is, and what a player gains by slowing growth, is not said by any text the game holds.

Why this one is written out rather than found: the slot has no label, and the button's glyphs are font characters with no text.

### On what day did the friend bonus list stop offering Coins and start offering Extra Kills?

*About `A_friendBons`.*

Until 1.18 the friend screen offers Total Damage, Class EXP, Skill Efficiency, Drop Rate, Skill EXP and Coins. From 1.19 (21 June 2026) the list is the server value `A_friendBons`, and Extra Kills exists; on 28 September 2026 the value was `0,1,2,3,4,6`, without Coins.

Why this one is written out rather than found: the list is the server's, and only one reading of it exists.

### How does a tournament or raid match decide its winner?

*About `parseMatchData`, `getRaidLineupList`.*

The client receives each match already decided and only replays its rounds. The win chance of a pet lineup against a raid's opponents, by total pet power, needs the server's combat rule.

Why this one is written out rather than found: the client holds no combat calculation.

### What does the game draw for a `{` or `}` that has no number to stand for?

*About `ItemDefinitions` descriptions and `TalentDescriptions` enhancements.*

Five texts hold a mark where no number goes, or where the number is the player's own:

- Dungeon Loot Dice: "You need to be Dungeon Rank 10{ to get Tier 2 Keychains, and Rank 20{ to get Tier 3 keychains."
- Damaged Cog: "IF you have a construction LV of 75{."
- The premium hat reset: "give it {1 all stat and 5 Premium Upgrade Slots".
- Blood Berserker's Apocalypse Chow enhancement ends "Each one gives 1.1x cooking spd on all characters. {".
- Maestro's Lucky Charms enhancement: "Skill EXP equal to the Class EXP that LUK gives you, which is }%".

Are the first four drawn as written, drawn as a symbol, or filled? Which value fills the last?

Why this one is written out rather than found: the marks are in the text alone, and no replacement of them was found where the item tooltip draws a description.

### Which icon does the Royal Armory draw for upgrades 70 to 80?

*About `ArmoryUpgBonus` and `Research[43]`.*

The Royal Armory screen draws an upgrade's icon as `RAupg` followed by the upgrade's entry in `Research[43]`. That list has 69 entries, and the armory has 81 upgrades (Resource Replenish, the five Ranks, Farmer Joe, State-Wide Propoganda, Statue Flair, Compounding Outposting and Prismatic Guardian come after it).

Why this one is written out rather than found: the list ends before the upgrades do, and no other icon rule for them was found.


### What opens the first breedable mob of World 2 and World 3?

*About `Breeding[1]` and `PetStats`.*

`Breeding[1][w]` counts the mobs open in world `w`. A new mob in an open world opens at `Breeding[1][w] = max(found + 2, Breeding[1][w])`, and World 4's first opens when the Massive Troll falls (`TrollDed`: `Breeding[1][3] = 1` where it is 0). Nothing sets `Breeding[1][1]` or `Breeding[1][2]` by number, and `PetStats` rows (`mushR 3 2 10 3 5`, `jarSand 16 2 10 3 7`) carry no column naming a mob that opens another world. Players report Sandy Pot opening with Red Mushroom, and Sheepie with Pincermin.

Why this one is written out rather than found: the value is written through a world number computed elsewhere, and no rule ties it to a mob.


### Where do these bonuses reach the stat they describe?

*About the formulas of the stats named below.*

Each bonus is described as raising a stat, and the formula that computes that stat reads no term for it. A guess, where one exists, is in brackets.

- **Evolution GMO, Value GMO, Speed GMO, OG Fertilizer** (Farming): crop evolution chance, crop value, growth speed and overgrowth chance read no term for them. (Read elsewhere, per crop owned?)
- **Paint Bucket** (Breeding): shiny level speed reads none. **Giant's Eye** (Sailing): shiny breeding chance reads no sailing term.
- **Genetic Splicing** (Breeding upgrade 1): described as more DNA; the upgrade's own text says it helps unlock the next mob.
- **Shiny Chance** (Arcade) and **Shiny Snitch** (Prayer): the shiny critter chance reads neither.
- **Arcade bonus "Trapping Efficiency"**: trapping efficiency reads no arcade term.
- **Fat Souls** (W3 achievement): Worship Tower Defence starting points read no achievement.
- **Geared for Success** (W3 achievement): Construction EXP reads no achievement.
- **Paragorgia Coral** (Coral Reef): the gallery bonus multiplier reads no coral term.
- **Construction Mastery** (Rift): refinery cycle time reads no rift term.
- **Redox Rates** (Squire talent): build speed reads no talent.
- **Fluorescent Flaggies** (Gem Shop): no flag rate formula is found.
- **Blacksmith Box, third bonus** (Post Office): neither crafted-item formula reads it.
- **Fuscismatia** (pendant, "Purple Depth"): the fishing minigame reads no pendant.
- **Ender Captain** (Sailing): no captain so named; captains add Artifact Find Chance by their bonus type.
- **Hyper Pyre Obol**: no item of that name.

Why this one is written out rather than found: each is described on the wiki and absent from the formula it describes.

### When does the Pet Mart's shop day change, and how are its five companions, their prices and their discounts chosen each day?

*About `_TOURNAMENT/_TOURNAMENT (S, I, B, A, LI, LB, LA)`.*

The server sends the day's shop as three columns: the companion (`I`), the full price (`B`) and the price asked (`A`), and the same three for the level-ups (`LI`, `LB`, `LA`). The client draws them and shows a discount badge where the price is 90, 85, 80, 70 or 50 percent of the full price. The level-ups' full price equals the companion's upgrade cost; the shop's full price is in no file the game ships. On 2026-10-14 the document read shop day 238 and was last changed at 20:27 UTC the day before.

Why this one is written out rather than found: the choice is made on the server, and nothing the client ships holds the pool, the shop's full prices, the discount rule or the hour of the change.

### Does the Pet Mart+ requirement of 50 companions count each companion once, or every copy owned?

*About `getCompanionInfoMe().length >= 50 (Pet Mart+)`.*

The screen shows Pet Mart+ when every companion in the day's shop is owned and `getCompanionInfoMe().length` is 50 or more. Each entry of that list is one owned companion record, and a player may hold more than one copy of a companion, tradeable and untradeable.

Why this one is written out rather than found: the list's length is clear in the code; whether a second copy is meant to count toward 50 is a question of intent.

### Which actions in the Anvil reset the Pack Mule Crafter count: what are `ClickQuickCraft` and `AnvilProdCFShold` to a player?

*About `TaskProgress(0, 4, "total", 0)`.*

The Pack Mule Crafter task counts the distinct items crafted. Four handlers set its count to 0: opening the Storage Chest, `ClickQuickCraft`, `AnvilProdCFShold`, and picking up an item that is not a card. The first three also empty the map of items crafted; the pick-up leaves the map, so the next new item crafted restores the count. `ClickQuickCraft` runs from a button at (369..459, 78..121) in the inventory menu's first tab and removes the recipe's ingredients; `AnvilProdCFShold` runs on the Anvil's production screen. The task's text also forbids leaving town and dropping items, and no handler tests either.

Why this one is written out rather than found: the handlers' names and positions are in the code; which button and screen they are to a player is not.

### Is the Sneak Mastery rank that rewrites four upgrade prerequisites the highest rank reached, or the rank the account is on?

*About `OptionsListAccount[232]` and `OptionsListAccount[231]`.*

The prerequisites of Gemstone Pilfer, Mastery Loot, Way of Bargain and Centurion Lineage are rewritten at load under `1<=OptionsListAccount[232]`, `3<=` and `5<=`. The mastery screen raises slot 232 when a rank is earned and sets slot 231 to it, and lets the player lower 231 below 232; the floors' loot and rescaling read 231. The wiki reads slot 232 as the highest rank reached.

Why this one is written out rather than found: the two slots' roles are read from the screen's code; their names in the game's interface are not in any file.
