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

**109** columns across **36** tables are read without anything naming them, so whatever reads them has to call them by their position. Every other column of these tables is understood; these are the leftovers. Positions count from 0.

(114 readers, 109 distinct columns -- some of these tables are read in more than one place, and the same column is not a different question for each.)

**24 of them hold the same value in every row**, and that is said in brackets below. A position that never varies is a different question from one that varies unreadably -- it is either reserved for something or left over from something -- and either answer is a word rather than an explanation.

- `AccountWideQuests` -- columns 1, 2
- `BubbaUpg` -- columns 1, 5 (`0` in all 28 rows), 6 (`0` in all 28 rows)
- `ClassFamilyBonuses` -- columns 1, 2, 4 (`_` in all 42 rows), 5 (`_` in all 42 rows), 6 (`txt` in all 42 rows)
- `CompanionDB` -- columns 3, 4, 5
- `CompassUpg` -- columns 6 (`0` in all 173 rows), 7, 8, 9, 10
- `DreamUpg` -- columns 2, 3
- `DungPlatforms` -- columns 0, 1, 2, 3, 4, 7
- `Dungeon3Jobs` -- column 2 (`0` in all 18 rows)
- `GamingUpg` -- columns 1, 2
- `GamingUpgrades` -- columns 1 (`1` in all 3 rows), 2 (`1` in all 3 rows), 3 (`1` in all 3 rows), 4 (`1` in all 3 rows)
- `GrimoireUpg` -- columns 3, 7 (`0` in all 55 rows), 8 (`0` in all 55 rows)
- `HoleFountUPG` -- column 2
- `HolesInfo[67]`, `|`-separated -- value 2 (`Filler` in all 40 rows)
- `IslandInfo` -- column 6
- `LampWishes` -- columns 1, 2, 3
- `LegendTalents` -- column 3 (`filler` in all 50 rows)
- `MTXinfo` -- column 4
- `MainQuests` -- column 2
- `MarketExoticInfo` -- columns 2, 3, 4, 5 (`2` in all 80 rows)
- `NjEQ` -- columns 1, 3, 4, 5
- `Owlz` -- column 6
- `PetGenes` -- column 2
- `ResGridSquares` -- columns 2, 3 (`0` in all 240 rows), 4 (`0` in all 240 rows), 5
- `RoyalResources` -- columns 0, 1, 2, 3
- `SigilDesc` -- columns 7, 8, 9, 10, 11, 12
- `SpelunkUpg` -- columns 5 (`1` in all 68 rows), 9
- `Spelunky[3]`, one value per row -- values 0, 2, 3
- `StarQuests` -- columns 1, 4, 5
- `SteamAchieves` -- columns 0, 1, 2, 3
- `TDtraits` -- columns 1, 2, 4, 5
- `TaskDescriptions` -- columns 2, 3
- `TaskShopDesc` -- columns 2, 3, 4, 5, 6, 9, 11
- `TerritoryINF` -- column 20 (`0` in all 50 rows)
- `Titans` -- columns 5 (`1` in all 35 rows), 6 (`1` in all 35 rows), 7 (`1` in all 35 rows), 8 (`1` in all 35 rows)
- `TrappingInfo` -- columns 1, 3
- `WorshipBASEinfos` -- columns 0, 1, 3, 4, 5, 6, 7, 8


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

**65** entries across **8** ragged sections that no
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

**29** questions that reading the data cannot raise, because the answer is not in it. The 10 above are found by sweeping the shipped tables and the shipped code; these were written out one at a time, and each says below why nothing could find it.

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

### What does each of Research 45, 46, 48, 49 and 51 hold, and what in the Jelly Operation reads it?

*About `Research`.*

All five arrived with the Jelly Operation, and no rule anywhere in the game reads them. Their neighbours are read: `Research[44]` is the order the `JellyUPG` upgrades are bought in (`CanWeBuyUpg`, `UpgCost`), `Research[47]` the 72 values `RoG_BonusQTY` returns, and `Research[50]` the 40 slot regions `SlotUnlocked` opens, each a start, a width and a height on a grid 18 wide. `[45]` holds 72 names, `Longbone`, `Jawbone`, `Spine` through `Eloquent_Rapier` and `Centurion_Helmet`. `[46]` holds 72 bonus sentences, the first `}x_multiplier_to_Research_EXP_gain_@_Also,_+2_Jelly_Operator_slots!`; that is the same count as `[47]`'s values, which by itself does not say they belong together. `[48]` holds 9 single characters. `[49]` holds 9 lists of offsets -- `0`, `0,1`, `0,18,36`, `0,1,-1,18,-18`, `0,1,18,19`, `0`, a 4 by 4 block, a 13-cell diamond and `0` -- which, read against the grid 18 wide, look like the cells a unit covers. `[51]` holds 9 triples: `0,0,15`, `1,0,13`, `0,2,13`, `0,0,20`, `1,1,15`, `0,0,15`, `3,3,60`, `0,0,40`, `0,0,0`. Nine is the number of cells `MainAtkCD` and `MainAtkDMG` list values for.

Why this one is written out rather than found: an entry is normally named from the rule that reads it, and no rule reads these. The entries holding only numbers are asked about on their own; these hold names, sentences, single characters and comma-joined lists, so nothing asks about them unless it is written here.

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

### What are these 13 server variables for, given that the game's code in 1.22 never reads them: A_empoExpon, CompBatch, EventOddz, EventVal1, LetIOSin, PristineCharm, RandomTest, RemoveVials, Test, TestData, WhateverKeyYouWant, tgt_RPid and tgt_req?

*About `_vars`.*

The `_vars` document held 78 variables on 2026-09-28. The 1.22 code reads 65 of them, every one by a literal name through `getServerVarLoad`, `getServerVarLoadString` or `getServerVarLoadList` -- 321 reads in all -- and none of these 13. `tgt_req` is `[0, 150, 300, 400, 500, 600, 700, 99999]` and `tgt_RPid` is `[3, 1, 0]`; `tgt_EoS` and `tgt_season`, which the code does read, sit beside them. Whether the others are retired, reserved for a coming update, or read by something other than the game is not in the data.

Why this one is written out rather than found: the variables live on the server, not in the bundle, and the bundle only shows which of them it reads.
