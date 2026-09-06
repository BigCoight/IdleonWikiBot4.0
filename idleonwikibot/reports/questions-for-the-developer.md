# Questions about Legends of Idleon's data

Questions about the game's own data, from reading the shipped logic. Where
the data suggests an answer it is offered as a guess -- confirming or
correcting one is quicker than explaining from scratch.

Section and index names are the game's own. All measurements are from build
`1.20d`.

---

## 1. What does each numbered save slot hold?

**57** attributes are read at a literal slot number somewhere in the game's own formulas, **54** of them not the name of any table the game ships -- nothing can name their slots but the person who wrote the save format. Listed slots are the ones actually used, not the attribute's full width. **2187** call sites in total.

- `PixelHelperActor` -- 0-9, 11, 21-27
- `OptionsListAccount` -- 163 slots between 15 and 668
- `Holes` -- 0-1, 3, 5, 7-9, 11-19, 21-24, 26, 28, 30-32
- `Lv0` -- 0-4, 6-20
- `DummyList` -- 1-2
- `Spelunk` -- 0-2, 4-9, 11, 13-18, 44-47
- `UserInfo` -- 0
- `GemItemsPurchased` -- 32 slots between 2 and 139
- `Tasks` -- 0-5
- `Sailing` -- 1-3
- `Bubba` -- 0-5
- `Gaming` -- 0-5, 7-8, 10, 12
- `GamingSprout` -- 27-29, 32-33
- `PostOfficeInfo` -- 0-3
- `AnvilPAstats` -- 1-5
- `RoyalG` -- 0-3, 5, 22-23
- `EquipmentOrder` -- 0-2
- `Sushi` -- 0-5, 7
- `Ninja` -- 100, 102-103, 105-107
- `NONdummies` -- 8, 14-21, 24, 42, 46, 55, 60, 67-68
- `Breeding` -- 0-3
- `Rift` -- 0, 2
- `Summon` -- 0-3
- `Compass` -- 0-4
- `CauldronInfo` -- 0-2, 4, 8, 10
- `DungUpg` -- 0-2, 4-5
- `Cards` -- 0-1
- `CauldronP2W` -- 0-4
- `SailChests` -- 0
- `Divinity` -- 24-25, 39
- `CookMaster` -- 0-2
- `FarmRank` -- 0, 2
- `PlayerMoveMaps` -- 0-2
- `Dream` -- 0, 2, 6-8, 10-11, 13-14
- `TotemInfo` -- 0
- `Lab` -- 0, 14, 16
- `UpgVault` -- 60
- `CauldronJobs` -- 0-1
- `Meals` -- 0, 2
- `ExpReq0` -- 0
- `KillsLeft2Advance` -- 50, 101, 250
- `EquipmentMap` -- 0
- `FarmUpg` -- 2, 10
- `Atoms` -- 5-7
- `Exp0` -- 0, 11
- `MapMonstersList` -- 0
- `EquipmentQuantity` -- 2
- `PetsStored` -- 0
- `Tess` -- 0
- `OptionsList` -- 22
- `StampLevel` -- 2
- `Ribbon` -- 92
- `GetPlayersUsernames` -- 0
- `PlayerStuff` -- 1

Three of these also happen to share a name with a table the game ships. Their slots mostly land inside that table's row count, but not always, so the table is not assumed to be the answer -- a slot number and a table row are two different kinds of thing that happen to look alike:

- `DungItems` -- 46; the shipped table has 48 rows, and 1 of 1 slots land inside that count
- `Research` -- 0-2, 4-5, 7-9, 11-12; the shipped table has 44 rows, and 10 of 10 slots land inside that count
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
- `NinjaInfo[37]` w20. Same width (w20) as `[36 = LankRankUpgBonus]` -- the same kind of table?
- `NinjaInfo[39]` w112
- `PlayerCapacities[0]` w40
- `PlayerCapacities[1]` w50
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
- `WeeklySHOP[0]` w12


## 3. What do these columns hold?

**175** columns across **47** tables are read without anything naming them, so whatever reads them has to call them by their position. Every other column of these tables is understood; these are the leftovers. Positions count from 0.

(196 readers, 175 distinct columns -- some of these tables are read in more than one place, and the same column is not a different question for each.)

**33 of them hold the same value in every row**, and that is said in brackets below. A position that never varies is a different question from one that varies unreadably -- it is either reserved for something or left over from something -- and either answer is a word rather than an explanation.

- `AccountWideQuests` -- columns 1, 2
- `ArcaneUpg` -- columns 3, 7 (`0` in all 63 rows), 8 (`0` in all 63 rows)
- `ArmoryUpg` -- columns 3, 7 (`0` in all 83 rows), 8 (`0` in all 83 rows)
- `BubbaUpg` -- columns 1, 5 (`0` in all 28 rows), 6 (`0` in all 28 rows)
- `ButtonTasks` -- column 4
- `ClassFamilyBonuses` -- columns 1, 2, 4 (`_` in all 42 rows), 5 (`_` in all 42 rows), 6 (`txt` in all 42 rows)
- `ColosseumInfo` -- columns 0, 1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14
- `CompanionDB` -- columns 3, 4, 5
- `CompassUpg` -- columns 6 (`0` in all 173 rows), 7, 8, 9, 10
- `CoralReef` -- columns 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12
- `DreamUpg` -- columns 2, 3
- `GamingPalette` -- column 9 (`9` in all 37 rows)
- `GamingUpg` -- columns 1, 2
- `GamingUpgrades` -- columns 1 (`1` in all 3 rows), 2 (`1` in all 3 rows), 3 (`1` in all 3 rows), 4 (`1` in all 3 rows)
- `GrimoireUpg` -- columns 3, 7 (`0` in all 55 rows), 8 (`0` in all 55 rows)
- `HoleFountUPG` -- column 2
- `HolesBuildings` -- columns 1, 2, 4
- `IslandInfo` -- column 6
- `LampWishes` -- columns 1, 2, 3
- `LegendTalents` -- column 3 (`filler` in all 50 rows)
- `MTXinfo` -- column 4
- `MainQuests` -- columns 0, 1, 2
- `MarketExoticInfo` -- columns 2, 3, 4, 5 (`2` in all 80 rows)
- `NjEQ` -- columns 1, 3, 4, 5
- `Occurrences` -- columns 1, 2, 3, 4, 5, 6
- `OrbletMarket` -- columns 1, 2, 3, 4, 5
- `Owlz` -- columns 1, 2, 3, 6
- `PetGenes` -- column 2
- `PetStats` -- columns 1, 2 (`2` in all 102 rows), 3, 4 (`3` in all 102 rows)
- `PrayerInfo` -- columns 3, 4
- `ResGridSquares` -- columns 2, 3 (`0` in all 240 rows), 4 (`0` in all 240 rows), 5
- `RoyalResources` -- columns 0, 1, 2, 3
- `SigilDesc` -- columns 7, 8, 9, 10, 11, 12
- `SpelunkRocks` -- columns 2, 4, 5, 6, 7
- `SpelunkUpg` -- columns 5 (`1` in all 68 rows), 8, 9
- `Spelunky[18]`, comma-separated -- values 2, 3
- `StarQuests` -- columns 1, 4, 5
- `SteamAchieves` -- columns 0, 1, 2, 3
- `TDtraits` -- columns 1, 2, 4, 5
- `TaskDescriptions` -- columns 2, 3
- `TaskShopDesc` -- columns 2, 3, 4, 5, 6, 9, 11
- `Titans` -- columns 1, 2, 3, 4, 5 (`1` in all 35 rows), 6 (`1` in all 35 rows), 7 (`1` in all 35 rows), 8 (`1` in all 35 rows), 9 (`0` in all 35 rows), 10, 11, 12
- `TrappingInfo` -- columns 1, 3
- `UpgradeVault` -- columns 3 (`0` in all 90 rows), 7 (`0` in all 90 rows), 8 (`0` in all 90 rows)
- `WeeklySHOP` -- column 4
- `WorshipBASEinfos` -- columns 0, 1, 3, 4, 5, 6, 7, 8
- `ZenithMarket` -- column 5 (`1` in all 11 rows)


## 4. What are these called?

**100** internal ids are used by the game's tables but have no display name in the item or monster definitions, so nothing in the data says what a player sees for them. Some are certainly unused slots; the ones that are not are the question.

### Used as an item -- 83 id(s)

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
- `GemP39`
- `GemP4`
- `GemP40`
- `GemP41`
- `GemP42`
- `GemP43`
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
- `GemQ19`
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
- `RibbonBig16`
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
- `Timecandy#`

### Used as a monster -- 17 id(s)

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
- `w7b8zzz` -- in `CompanionDB`
- `w7b9zzz` -- in `CompanionDB`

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

**2** attributes have a run of consecutive slots that the game's own code only ever reads inside a loop, all together, never one at a time. Because no single slot is ever read on its own, nothing in the game attaches a word to any of them, and the run's meaning cannot be worked out from the code at all.

A few words on what each run is would settle them:

- `CogOrder` -- slots 228 to 251 (24 of them, read by 1 formula)
- `Ninja` -- slots 60 to 99 (40 of them, read by 1 formula)

---

## 7. What does each of these stretches hold, one per row?

**3** stretches of a save attribute are exactly as long as a table the game reads at the same position, and the attribute holds that table's rows more than once over. So each stretch is one quantity per row -- a level, a cost, a count -- and which quantity is what nothing in the code says.

One word each would settle them:

- `TowerInfo` -- slots 0 to 26, one per row of `TowerInfo` (27 rows); 27 of them already answered
- `TowerInfo` -- slots 27 to 53, one per row of `TowerInfo` (27 rows)
- `TowerInfo` -- slots 66 to 92, one per row of `TowerInfo` (27 rows)

---

## 8. Which picture is each thing on a map meant to show?

A map file lists everything standing on it: what kind of thing it is, where it stands, how big it is and which layer it is on. It does not say which of that kind's pictures the thing shows, and neither does anything else in the packaged files -- so every one of the 372 things placed across the maps can only be drawn as its kind's first picture.

A sentence on where that choice is made would settle every map at once:

- `Scenery` -- 176 placed across 47 maps, with 56 pictures to choose between
- `NPCs` -- 102 placed across 75 maps, with 121 pictures to choose between
- `Scenery2` -- 53 placed across 12 maps, with 93 pictures to choose between
- `Scenery3` -- 39 placed across 23 maps, with 56 pictures to choose between
- `Portal` -- 2 placed across 1 map, with 9 pictures to choose between


## 9. What is in these entries that nothing reads?

**68** entries across **8** ragged sections that no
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

### `RANDOlist` -- 6 entries

- `[88]` w74: 6, 7, 5, 6, 6, 3, 10, 15, 8, 5, 7, 6, 6, 0, 9, 0, …
- `[89]` w74: 7, 6, 4, -1, 9, 4, 3, 5, 6, 9, 5, 1, 7, 0, 2, 0, …
- `[94]` w10: 42, 318, 497, 79, 146, 362, 43, 536, 165, 35
- `[95]` w26: 30, 185, 237, 346, 238, 414, 398, 412, 178, 660, 879, 889, 731, 867, 724, 500, …
- `[96]` w26: 113, 208, 113, 89, 23, 191, 229, 212, 172, 64, 119, 88, 185, 22, 155, 145, …
- `[97]` w9: 9999999, 172800, 86400, 57600, 43200, 28800, 14400, 7200, 3600

### `RandoListo2` -- 3 entries

- `[3]` w18: 85, 143, 162, 165, 55, 256, 244, 166, 106, 306, 196, 311, 325, 210, 279, 328, …
- `[6]` w23: 1, 1, 1, 2, 3, 4, 5, 7, 8, 9, 9, 9, 9, 9, 9, 9, …
- `[7]` w25: 1, 1, 2, 3, 5, 8, 12, 24, 36, 72, 96, 96, 120, 120, 120, 120, …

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

### `Spelunky` -- 7 entries

- `[3]` w12: 2, 10, 2, 1, 2, 3, 1, 1, 4, 1, 1, 1
- `[8]` w15: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[9]` w15: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- `[10]` w7: 23, 40, 50, 60, 85, 130, 35
- `[11]` w7: 1, 2, 4, 7, 15, 50, 250
- `[12]` w7: 1, 2, 3, 4, 7, 15, 25
- `[26]` w50: 39, 7, 38, 14, 35, 2, 13, 3, 18, 5, 4, 9, 23, 33, 37, 1, …


## 10. What are these growth functions?

**68** rows name a growth function that is not one of the thirteen `_customBlock_ArbitraryCode5Inputs` has a branch for. Each is either a branch somewhere else, or a word in that column that is not a growth function at all. Positions count from 0.

- ButtonTasks column 2 -- `exponent` on 34, `linear` on 17, `step` on 6; no row of this column names one of the thirteen
- ClassFamilyBonuses column 3 -- `txt` on 11; 31 row(s) of the same column name one of the thirteen
