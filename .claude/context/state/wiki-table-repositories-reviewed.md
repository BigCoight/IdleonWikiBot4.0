# The wiki-table repositories of commit `a272a6a`, reviewed

Every repository that commit added (34) or changed (7), checked against the
game's code on 1.22 (bundle `49a106e5ea60`). A column is **proved** when a rule
or a read site uses it for what its field name says; the site is quoted. Each
repository was also built on the real 1.22 sections, and its 74 tests pass there.

Verdicts: **kept** (every column proved), **fixed** (a column or a method
corrected; what changed is named), **removed** (none).

## The 34 new repositories

| Repository | Section | Verdict | Evidence (1.22) |
| --- | --- | --- | --- |
| `DungeonJobRepo` | `Dungeon3Jobs` | kept | the job screen draws `[0]` with `{` replaced by the job's count, compares progress with `[1]`, and passes `"1"==[3]` to `DungAction("Dungeon3",-999,…)` |
| `DungeonRoomRepo` | `DungPlatforms` | kept | `[4]` split on `,`: element 5 is the room's background (`…split(",")[5]+"bg.png"`) |
| `BallotBonusRepo` | `NinjaInfo` | kept | the `VotingBonusz` rule reads the bonus value |
| `CharacterSlotRepo` | `NewCharLvReq` | kept | the character screen compares the total level with `NewCharLvReq[slot + 6*page + CharSlotsMTX]` and draws `"LV."+` it |
| `EventShopRepo` | `NinjaInfo[39]` | kept | a purchase subtracts `NinjaInfo[39][1 + 2*upgrade]` from `OptionsListAccount[310]`; the name is `[2*upgrade]` |
| `MeritocracyBonusRepo` | `NinjaInfo[41]` | kept | the `MeritocBonusz` rule returns `NinjaInfo[41][1 + 3*t]` times the multiplier; the third value is read nowhere and is on the developer list |
| `ObolSlotRepo` | `ObolXYcoords` | kept | `[r][0]`, `[r][1]` place the slot; `[r][3]` is compared with `Lv0[0]` (personal) or `LvTotal0[0]` (family); `[r][2]+1` names the lock picture `ObolLocked…` |
| `RandomEventRewardRepo` | `RandoMap`, `RANDOlist[81..]` | kept | the event screen iterates `RANDOlist[82 + event]` and prints `"1>"+RandoMap[item]` |
| `TomeBonusRepo` | `NinjaInfo` | kept | the `TomeBonus` rule; the screen draws `NinjaInfo[33][i]` with `{` filled by `TomeBonus` |
| `VipBookRepo` | `TalentOrder`, `TalentIconNames`, `RANDOlist[57]` | kept | the screen names book *i* `TalentIconNames[TalentOrder[641 + i]]`; the `VIPlibbooksowned` rule counts `RANDOlist[57]` thresholds, at most 7 |
| `CogBoostAreaRepo` | `CogMatrices` | kept, extended | the board adds `CogMatrices[k][i][0]`, `[1]` to the cog's cell; **the index is proved**: `k` is set by the cog's word (`"adjacent"` 0, `"diagonal"` 1, … `"around"` 10), now the field `area_word` (the code-literal fact `cog_boost_areas`) |
| `FlagRequirementRepo` | `FlagReqs` | kept | `WorkbenchStuff("FlagReq", t)` returns `25*FlagReqs[t]` for `t < 96` |
| `WorshipWaveRepo` | `WorshipInfo` | kept | the trial reads `WorshipInfo[trial][wave]` into a list; `[0]` is scaled by the tier as the count, `[1]` raised by `2*tier` as the rank, `[2]` is the size (the list `Null, Zoomo, Normo, Largo, Gigao`) and feeds `WorshipMobHpMulti` with `[1]` |
| `GamingImportRepo` | `GamingBoxes` | kept | the `BoxCost` and `ImportItemCOST` rules read `GamingBoxes[t][1]` |
| `GamingMutationRepo` | `RandoListo2[0]`, `[3]` | kept | the gaming screen splits `RandoListo2[0][mutation]` on `|` into lines, and draws the mark at `RandoListo2[3][2*s]`, `[2*s+1]` |
| `PaletteTipRepo` | `Spelunky[15]` | kept | the tip index wraps at `Spelunky[15].length` |
| `LandRankUpgradeRepo` | `NinjaInfo` | kept | the `LankRankUpgBonus` rule |
| `NinjaTwinRepo` | `NinjaInfo[7]`, `[8]` | kept | the `PlayerUntied` rule compares `Ninja[t][3]` with `NinjaInfo[8][t]`; `NinjaInfo[7][n]` seeds each twin's row |
| `SneakingFloorRepo` | `NinjaInfo[3]`, `[9..23]` | kept | each floor's values are read per floor (`NinjaInfo[11][floor]` against experience, `[9]`, `[10]` in the floor build); the floor's boss is in no list and is on the developer list |
| `StickerRepo` | `Research[23..25]` | kept | the depot draws `Research[23][seed]` upper-cased; the sticker bonus multiplies by `Research[25][t]` |
| `SummoningBattleRepo` | `SummonEnemies` | kept | column 8 is the `OpponentDifficulty` rule's; `EnemyHP`, `EnemyDMG`, `WinBonus` and `EndlessModifierID` read the others |
| `BubbaBonusRepo` | `Spelunky[32]`, `[33]` | kept | the panel draws `Spelunky[32][n]`; the bonus rule multiplies `Spelunky[33][t]` |
| `BubbaGiftRepo` | `Spelunky[39..41]` | kept | the `GiftPassiveBonus` rule multiplies `Spelunky[41][t]` |
| `ClamworksPromotionRepo` | `Spelunky[30]` | kept | the promotions panel draws `Spelunky[30][i]` with `}` filled, for `i` below `OptionsListAccount[464]` |
| `ClamworksUpgradeRepo` | `Spelunky[27..29]` | kept | `ClamBonuses` multiplies `Spelunky[28][t]` by the level; `Clam_Cost` raises `Spelunky[29][t]` to it |
| `CoralKidUpgradeRepo` | `Spelunky[25]` | kept | the panel draws `"(Lv."+OptionsListAccount[427+s]+")_"+Spelunky[25][s]` with `{` filled by `CoralKidUpgBonus`; the text is the only column |
| `CoralReefFishRepo` | `Spelunky[19]` | kept | `Spelunky[19][e]` split on `,`: element 2 is the map the fish is caught on |
| `DancingCoralRepo` | `Spelunky[22]`, `[24]`, `TowerInfo` | kept | the `DancingCoralCOST` rule divides `Spelunky[22][t]`; `DancingCoralBonus` reads `TowerInfo` |
| `MineheadOpponentRepo` | `Research[10]`, `[11]`, `[15]`, `[16]`, `[19]`, `[20]` | kept | `MineheadID` returns `Research[10][t]`; only the name `Research[11]` is looked up by that id; `BonusQTY` returns `Research[20][t]` by position |
| `OrionBonusRepo` | `Owlz` | kept | the Orion panel draws `Owlz[i][4]` for `i` 0–7 and `OwlBonuses(i-1)` beside it |
| `PoppyBonusRepo` | `Owlz` | kept | the Poppy panel draws `Owlz[9+n][4]` |
| `PostyNoteRepo` | `Research[2]` | **fixed** | element 2 of each note is **a rotation**: `set_rotation(-14*[2])` and `spinImageTo(…, [2], …)`. It was declared as a coordinate; it is now `angle`. Elements 0 and 1 place the note (`attachImageToActor(…, [0], [1])`) |
| `ResearchShapeRepo` | `Research` | kept | the `Grid_Bonus` rule |
| `TomeEpilogueBonusRepo` | `Spelunky[21]` | kept | the `LoreEpiBon` rule multiplies `Spelunky[21][r]` split on `|`, element 0 |

## The 7 changed repositories, and the three defects the commit named

| Repository | Change in `a272a6a` | Verdict | Evidence (1.22) |
| --- | --- | --- | --- |
| `GameClassRepo` | family bonus paired by class id, not the next class's name | confirmed | `ClassNames[7]` is `WARRIOR`, `ClassFamilyBonuses[7]` `+{_TOTAL_STR`, `ClassPromotionChoices[7]` `8, 9` (Barbarian, Squire); all four are read with the class id |
| `InfiniteTerritoryRepo` | the pet arena's wave-2 `Mob3`; up to five enemies | confirmed | the arena copies `TerritoryINF[wave][4*_]` into `TerritoryInfo[14][8+4*_]` only where it starts with `Mob` |
| `BubbleRepo` | `cost_growth`, column 4 of the Liquid Shop rows | confirmed | the `CauldronCosts` rule raises it to the purchases made |
| `MapPortalsRepo` | the world-map label position, `MapDetails[map][2][0]`, `[1]` | confirmed | the world map places the label at those two values; `9999` marks a map the world map does not show |
| `VialRepo` | the level thresholds; a `levels` method | **fixed** | the thresholds are read by `VialCosts` (`AlchemyVialQTYreq`). The method was a table outside the repository pattern and is now `VialLevelRepo` |
| `RandoListRepo` | row-reading methods for four `RANDOlist` entries | **fixed** | each method's entry is proved (`RANDOlist[42]` clamps `FurnaceLevels`; `[59]` is the `TrapMGbonus` rule's; `[101]` is drawn seven lines; `[73..75]` are the Massive Troll's lines, spoken through `DialogueETC("Massive_Troll", …)`). Each is now its own repository: `ForgeUpgradeRepo`, `PenPalsBonusRepo`, `SneakMasteryRepo`, and the troll's lines in `DialogueLineRepo` |
| `RandoListo2Repo` | a row-reading method for the Bog Log | **fixed** | the method is now `BogLogGuessRepo`. Entries 6 and 7 are named by their read (`RandoListo2[6][min(guess, 9)]` in the Bog Log round); entries 13 and 14 are renamed `cove_upgrade_bonus` and `cove_upgrade_cost_base` for the rules that read them (`Cglunko_upgBon` multiplies 13 by the level; `Cglunko_upgCost` raises 14 to it) |
| `OwlUpgrade` (model) | column 4 moved off the Orion and Poppy upgrades | confirmed | column 4 is the panel text `Owlz[i][4]`, drawn by the Orion and Poppy panels, not an upgrade value |

## Outside the 41

- `HoleBuildingRepo.display_order` paired row *i* with another building's place
  (99 of 107 rows on 1.22). It is replaced by `position`; see
  `wiki-reads-repositories.md`.
- The 14 Caverns (`HolesInfo`) lists the commit left are built, with their
  fields proved the same way (`MeasurementBaseBonus` reads `HolesInfo[55]`;
  the Justice case's fields are split on `|` into 6 and read at 1, 3, 4, 5; jar
  collectibles and Gambit rows are exactly 4 wide).
