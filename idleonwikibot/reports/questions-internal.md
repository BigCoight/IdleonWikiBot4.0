# Save-slot and ragged-index questions -- internal notes

What the public question list at `reports/questions-for-the-developer.md`
deliberately leaves out: which outstanding repositories an answer would
affect. Computed from the same pass over the deciphered logic, so the two
documents cannot drift apart. Not for the developer -- this names this
project's own repositories.

Build `1.20d`. **2** save containers already answered (DNSM=cache, DummyNumbersStatManager=cache).

## Save containers still open

- `PixelHelperActor`: 304 sites, 18 slots
- `OptionsListAccount`: 227 sites, 120 slots
- `Holes`: 210 sites, 23 slots
- `DummyList`: 96 sites, 2 slots
- `Spelunk`: 81 sites, 20 slots
- `Lv0`: 69 sites, 15 slots
- `GemItemsPurchased`: 46 sites, 24 slots
- `UserInfo`: 42 sites, 1 slots
- `Sailing`: 42 sites, 3 slots
- `AnvilPAstats`: 32 sites, 5 slots
- `Sushi`: 29 sites, 7 slots
- `RoyalG`: 29 sites, 7 slots
- `Ninja`: 28 sites, 6 slots
- `GamingSprout`: 27 sites, 4 slots
- `Tasks`: 25 sites, 4 slots
- `Bubba`: 25 sites, 6 slots
- `Gaming`: 24 sites, 7 slots
- `NONdummies`: 23 sites, 14 slots
- `Rift`: 20 sites, 2 slots
- `DungUpg`: 16 sites, 5 slots
- `Compass`: 16 sites, 4 slots
- `SailChests`: 14 sites, 1 slots
- `CauldronInfo`: 13 sites, 6 slots
- `CookMaster`: 13 sites, 3 slots
- `EquipmentOrder`: 12 sites, 2 slots
- `FarmRank`: 12 sites, 2 slots
- `PlayerMoveMaps`: 11 sites, 3 slots
- `Cards`: 11 sites, 2 slots
- `UpgVault`: 9 sites, 1 slots
- `TotemInfo`: 8 sites, 1 slots
- `Summon`: 7 sites, 4 slots
- `Dream`: 7 sites, 6 slots
- `Divinity`: 7 sites, 3 slots
- `Lab`: 7 sites, 2 slots
- `StatueLevels`: 7 sites, 7 slots
- `CauldronJobs`: 6 sites, 2 slots
- `Meals`: 5 sites, 2 slots
- `Breeding`: 5 sites, 3 slots
- `KillsLeft2Advance`: 5 sites, 3 slots
- `FarmUpg`: 4 sites, 2 slots
- `PostOfficeInfo`: 4 sites, 1 slots
- `MapMonstersList`: 3 sites, 1 slots
- `EquipmentMap`: 3 sites, 1 slots
- `EquipmentQuantity`: 2 sites, 1 slots
- `Exp0`: 2 sites, 1 slots
- `CauldronP2W`: 2 sites, 1 slots
- `Atoms`: 2 sites, 2 slots
- `OptionsList`: 1 sites, 1 slots
- `StampLevel`: 1 sites, 1 slots
- `PetsStored`: 1 sites, 1 slots
- `Ribbon`: 1 sites, 1 slots
- `GetPlayersUsernames`: 1 sites, 1 slots
- `PlayerStuff`: 1 sites, 1 slots

## Ragged indices still open

- `CosmoUpgrades[0]` -- unblocks CosmoUpgradeRepo
  - w9: `["25", "0", "Monumental_Vibes", "All_of…, ["1", "0", "String_is_Strung", "Adds_{_…, ["30", "0", "Wishy_Washy", "+{%_chance_…, ["35", "0", "Rupies_Everywhere", "Incre…, ["1", "0", "Profoun-tain", "Each_level_…, ["10", "0", "Confused_Bonus", "Who_am_I…, …`
- `EmperorBon[0]` -- unblocks EmperorBonusRepo
  - w12: `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades, +{_Opals, }x_Windwalker_Extra_Dust, +{%_Equinox_Bar_Fill_Rate, …`
- `HolesInfo[28]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w16: `BIGGER_BITE, Hounds_now_have_a_base_attack_value_of_{, ELUSIVE_INSTINCT, Hounds_now_require_{_Accuracy_for_100%_…, CANINE_RECOVERY, All_hounds_now_heal_{%_HP_every_3s, …`
- `HolesInfo[30]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w8: `1, 80, 300, 750, 2000, 5000, …`
- `HolesInfo[31]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w46: `Swords_deal_{~}_damage, +2_additional_Sword, You_can_Re-Throw_5_swords_per_story, +1_additional_Sword, You_get_1_Retelling_per_story, +1_additional_Sword, …`
- `HolesInfo[32]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w58: `+{%|Mining|Efficiency, }x_Bucket|Fill_Rate, }x|Cooking_Speed, +{%_EXP|Gain_for|Villagers, }x|Gaming_Bits|Gain, +{%_Chance|for_Bravery|Opals, …`
- `HolesInfo[45]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w7: `Creates_{_of_the_note_you're_tuned_to!_…, Has_a_{%_chance_of_finding_an_opal!_@_L…, Doesn't_do_anything..._but_its_LV_bonus…, Creates_{_of_the_tune,_and_notes_next_t…, Gives_{_EXP_to_all_string_types!_@_LV_b…, Creates_{_of_every_note_you_know!_@_LV_…, …`
- `HolesInfo[54]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w17: `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE, +{%_HARP|NOTE_GAIN, +{%_DAILY|LAMP_WISHES, +{%_BUCKET|FILL_RATE, …`
- `HolesInfo[60]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w6: `+{%_Bell_Ring/hr, +{%_Bell_Clean/hr, +{%_Bell_Ring/hr, +{%_Bell_Ping/hr, +{%_Bell_Ring/hr, +{%_Bell_Ring/hr`
- `HolesInfo[68]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w20: `THE_WELL, MOTHERLODE, THE_DEN, BRAVERY, THE_BELL, THE_HARP, …`
- `HolesInfo[69]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w18: `You_only_lose_25%_sediment_when_bar_exp…, Every_layer_destroyed_lowers_the_resour…, Defeating_the_Golden_Hound_gives_a_}x_s…, Minimum_DMG_is_at_least_{%_of_Max,_and_…, Every_20th_Bell_Ring_gives_a_random_bon…, All_strings_give_2x_EXP,_and_have_a_1%_…, …`
- `NinjaInfo[37]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
  - w20: `1, 5, 20, 30, 60, 80, …`
- `NinjaInfo[39]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
  - w112: `Golden_Tome_@_Adds_a_new_DMG_Multi_bonu…, 35, Stamp_Stack_@_Get_+3_Stamp_LVs_every_da…, 30, Bubble_Broth_@_Get_+5_LVs_for_a_random_…, 20, …`
- `PlayerCapacities[0]` -- unblocks StorageOrderRepo
  - w40: `["0", "1", "InvBag1"], ["1", "1", "InvBag2"], ["2", "1", "InvBag3"], ["3", "1", "InvBag4"], ["4", "1", "InvBag5"], ["5", "1", "InvBag6"], …`
- `PlayerCapacities[1]` -- unblocks StorageOrderRepo
  - w50: `["0", "1", "InvStorage1"], ["1", "1", "InvStorage2"], ["2", "1", "InvStorage3"], ["3", "1", "InvStorage4"], ["4", "1", "InvStorage5"], ["5", "1", "InvStorage6"], …`
- `Spelunky[16]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w12: `For_the_current_player,_{%_of_all_stami…, Highlights_an_area_on_the_floor._@_The_…, Gives_the_current_player_a_50%_chance_t…, Boosts_your_amber_gain_by_+{%_per_10_st…, Boosts_POW_to_5x_your_normal_amount._@_…, For_the_next_2_depths,_whenever_an_obje…, …`
- `Spelunky[23]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w9: `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain, }x_Class_EXP_gain, +{%_Research_EXP, +{%_Minehead_DMG潤Money, …`
- `Spelunky[27]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w9: `Pearls_you_find_are_worth_$_instead_of_…, Increases_the_total_number_of_clams_on_…, Pearls_have_a_$%_chance_to_be_worth_10x…, Boosts_pearl_value_based_on_your_Multik…, All_upgrades_are_$%_cheaper, Clams_now_drop_pure_pearls!_These_are_w…, …`
- `Spelunky[35]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`
- `Spelunky[36]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `Hustle, Rizz, Joy, Courage, Mindful, Savvy`
- `Spelunky[38]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w12: `+1%_Meat_Slices_produced_per_total_upgr…, Bubba's_IdleOn_Bonuses_are_all_1.20x_hi…, You_can_now_select_2_Gifts_at_the_start…, Bubba's_IdleOn_Bonuses_are_now_all_1.40…, +1_Dice_rolled,_+5_max_sides_per_Dice,_…, Double_tap_a_Charisma_Attribute_to_emul…, …`
- `Spelunky[39]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`
- `Spelunky[40]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `}x_extra_Meat_Slice_production_@_貴貯_@_G…, +{%_extra_happiness_for_Bubba_from_all_…, }x_faster_Charisma_attribute_level_up_r…, +{%_Dice_Luck,_making_low_rolls_more_ra…, {%_chance_for_10x_smoked_meat_@_貴貯_@_Sm…, +{%_chance_for_+1_LV_when_upgrading_whi…`
- `SummonEnemies[1]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `26, 27, 20, 21, 26, 20, …`
- `SummonEnemies[2]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `41, 18, 21, 17, 19, 17, …`
- `SummonEnemies[3]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `8, 9, 10, 11, 11, 10, …`
- `SummonEnemies[4]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr_and_his_Battle_Poops, _, …`
- `SummonEnemies[6]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w32: `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find, +{_Lab_Con_Range, <x_All_Essence, …`
- `WeeklySHOP[0]` -- unblocks WeeklyShopRepo
  - w12: `["Galaxy_UI", "50", "UImain_a", "filler…, ["Hardwood_UI", "15", "UImain_b", "fill…, ["Deadwood_UI", "15", "UImain_c", "fill…, ["Corkboard_UI", "25", "UImain_d", "fil…, ["Catacomb_UI", "40", "UImain_e", "fill…, ["Rift_UI", "35", "UImain_f", "filler",…, …`

## Unnamed columns still open

**208** placeholder fields across **53** repositories, on **187** distinct columns of **51** sections. Asked per column, because a column two models both read is one question and not two.

The sampled values live here rather than in the public document. The person that one is written for wrote the tables, so naming a table and pointing at a position is the whole question; the person reading this one is trying to work out what the column is, and needs to see it.

### `AccountWideQuests`

- `AccountWideQuests` column 1 -- AccountWideQuest.x1 (AccountWideQuestRepo)
- `AccountWideQuests` column 2 -- AccountWideQuest.x2 (AccountWideQuestRepo)

### `AlchemyDescription`

- `AlchemyDescription` column 1 -- Bubble.x1 (BubbleRepo)
  - `1`, `2`, `50`, `23.5`, `100`, `4`
- `AlchemyDescription` column 2 -- Bubble.x2 (BubbleRepo)
  - `0`, `50`, `100`, `1.5`, `80`, `0`

### `ArcadeShopInfo`

- `ArcadeShopInfo` column 1 -- ArcadeBonus.x1 (ArcadeBonusRepo)
  - `1`, `0.2`, `60`, `60`, `60`, `4`
- `ArcadeShopInfo` column 2 -- ArcadeBonus.x2 (ArcadeBonusRepo)
  - `0`, `0`, `100`, `100`, `100`, `100`

### `ArcaneUpg`

- `ArcaneUpg` column 3 -- TieredUpgrade.x1 (TesseractUpgradeRepo), VaultUpgrade.x1 (TesseractUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ArcaneUpg` column 7 -- TieredUpgrade.x2 (TesseractUpgradeRepo), VaultUpgrade.x2 (TesseractUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ArcaneUpg` column 8 -- TieredUpgrade.x3 (TesseractUpgradeRepo), VaultUpgrade.x3 (TesseractUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `ArmoryUpg`

- `ArmoryUpg` column 3 -- TieredUpgrade.x1 (ArmoryUpgradeRepo), VaultUpgrade.x1 (ArmoryUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ArmoryUpg` column 7 -- TieredUpgrade.x2 (ArmoryUpgradeRepo), VaultUpgrade.x2 (ArmoryUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ArmoryUpg` column 8 -- TieredUpgrade.x3 (ArmoryUpgradeRepo), VaultUpgrade.x3 (ArmoryUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `BubbaUpg`

- `BubbaUpg` column 1 -- BubbaUpgrade.x0 (BubbaUpgradeRepo)
  - `1`, `1`, `.6`, `1`, `1`, `1.3`
- `BubbaUpg` column 5 -- BubbaUpgrade.x2 (BubbaUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `BubbaUpg` column 6 -- BubbaUpgrade.x3 (BubbaUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `ButtonTasks`

- `ButtonTasks` column 4 -- ButtonTask.x1 (ButtonTaskRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `CardStuff`

- `CardStuff` column 2 -- Card.x1 (CardRepo)
  - `5`, `10`, `6`, `7`, `8`, `9`
- `CardStuff` column 4 -- Card.x2 (CardRepo)
  - `12`, `3`, `10`, `7`, `2`, `1`

### `ClassFamilyBonuses`

- `ClassFamilyBonuses` column 1 -- GameClass.x1 (GameClassRepo)
  - `_`, `0`, `1`, `6`, `5`, `1`
- `ClassFamilyBonuses` column 2 -- GameClass.x2 (GameClassRepo)
  - `_`, `0`, `5`, `100`, `250`, `0`
- `ClassFamilyBonuses` column 4 -- GameClass.x3 (GameClassRepo)
  - `_`, `_`, `_`, `_`, `_`, `_`
- `ClassFamilyBonuses` column 5 -- GameClass.x4 (GameClassRepo)
  - `_`, `_`, `_`, `_`, `_`, `_`
- `ClassFamilyBonuses` column 6 -- GameClass.x5 (GameClassRepo)
  - `txt`, `txt`, `txt`, `txt`, `txt`, `txt`

### `ColosseumInfo`

- `ColosseumInfo` column 0 -- Colosseum.x1 (ColosseumRepo)
  - `2`, `52`, `103`, `152`, `202`, `252`
- `ColosseumInfo` column 1 -- Colosseum.x2 (ColosseumRepo)
  - `14`, `11`, `9`, `13`, `10`, `9`
- `ColosseumInfo` column 2 -- Colosseum.x3 (ColosseumRepo)
  - `36`, `68`, `115`, `164`, `215`, `265`
- `ColosseumInfo` column 3 -- Colosseum.x4 (ColosseumRepo)
  - `1`, `2`, `3`, `6`, `10`, `30`
- `ColosseumInfo` column 4 -- Colosseum.x5 (ColosseumRepo)
  - `1071`, `632`, `584`, `662`, `103`, `139`
- `ColosseumInfo` column 5 -- Colosseum.x6 (ColosseumRepo)
  - `53`, `86`, `355`, `380`, `10`, `536`
- `ColosseumInfo` column 9 -- Colosseum.x7 (ColosseumRepo)
  - `0`, `0`, `0`, `0`, `1`, `0`
- `ColosseumInfo` column 10 -- Colosseum.x8 (ColosseumRepo)
  - `1`, `0`, `0`, `0`, `1`, `1`
- `ColosseumInfo` column 11 -- Colosseum.x9 (ColosseumRepo)
  - `2`, `3`, `1`, `0`, `2`, `2`
- `ColosseumInfo` column 12 -- Colosseum.x10 (ColosseumRepo)
  - `665`, `475`, `50`, `300`, `900`, `590`
- `ColosseumInfo` column 13 -- Colosseum.x11 (ColosseumRepo)
  - `475`, `256`, `375`, `700`, `1020`, `470`
- `ColosseumInfo` column 14 -- Colosseum.x12 (ColosseumRepo)
  - `168`, `190`, `708`, `950`, `400`, `400`

### `CompanionDB`

- `CompanionDB` column 3 -- Companion.x1 (CompanionRepo)
  - `-66`, `-31`, `-26`, `-19`, `-6`, `0`
- `CompanionDB` column 4 -- Companion.x2 (CompanionRepo)
  - `-22`, `6`, `16`, `20`, `0`, `0`
- `CompanionDB` column 5 -- Companion.x3 (CompanionRepo)
  - `-14`, `-14`, `-19`, `-8`, `-11`, `-5`
- `CompanionDB` column 6 -- Companion.x4 (CompanionRepo)
  - `2000`, `450`, `150`, `150`, `10`, `10`
- `CompanionDB` column 7 -- Companion.x5 (CompanionRepo)
  - `165`, `125`, `120`, `110`, `80`, `70`
- `CompanionDB` column 8 -- Companion.x6 (CompanionRepo)
  - `3000`, `2500`, `2100`, `1750`, `1500`, `1400`
- `CompanionDB` column 9 -- Companion.x7 (CompanionRepo)
  - `240`, `180`, `170`, `150`, `130`, `100`

### `CompassUpg`

- `CompassUpg` column 6 -- CompassUpgrade.x1 (CompassUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `CompassUpg` column 7 -- CompassUpgrade.x2 (CompassUpgradeRepo)
  - `693`, `581`, `525`, `443`, `406`, `297`
- `CompassUpg` column 8 -- CompassUpgrade.x3 (CompassUpgradeRepo)
  - `540`, `470`, `377`, `444`, `347`, `385`
- `CompassUpg` column 9 -- CompassUpgrade.x4 (CompassUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `CompassUpg` column 10 -- CompassUpgrade.x5 (CompassUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `CoralReef`

- `CoralReef` column 1 -- CoralReefUpgrade.x0 (CoralReefUpgradeRepo)
  - `15`, `1`, `10`, `12`, `10`, `1`
- `CoralReef` column 2 -- CoralReefUpgrade.x1 (CoralReefUpgradeRepo)
  - `10`, `10`, `15`, `10`, `40`, `10`
- `CoralReef` column 3 -- CoralReefUpgrade.x2 (CoralReefUpgradeRepo)
  - `1.25`, `1.5`, `1.75`, `1.65`, `1.6`, `1.5`
- `CoralReef` column 4 -- CoralReefUpgrade.x3 (CoralReefUpgradeRepo)
  - `243`, `300`, `236`, `263`, `290`, `300`
- `CoralReef` column 5 -- CoralReefUpgrade.x4 (CoralReefUpgradeRepo)
  - `0`, `332`, `328`, `611`, `0`, `615`
- `CoralReef` column 6 -- CoralReefUpgrade.x5 (CoralReefUpgradeRepo)
  - `274`, `63`, `248`, `270`, `13`, `52`
- `CoralReef` column 7 -- CoralReefUpgrade.x6 (CoralReefUpgradeRepo)
  - `22`, `400`, `350`, `647`, `24`, `400`
- `CoralReef` column 8 -- CoralReefUpgrade.x7 (CoralReefUpgradeRepo)
  - `324`, `300`, `309`, `325`, `95`, `300`
- `CoralReef` column 9 -- CoralReefUpgrade.x8 (CoralReefUpgradeRepo)
  - `19`, `20`, `25`, `24`, `28`, `20`
- `CoralReef` column 10 -- CoralReefUpgrade.x9 (CoralReefUpgradeRepo)
  - `31`, `0`, `0`, `0`, `13`, `0`
- `CoralReef` column 11 -- CoralReefUpgrade.x10 (CoralReefUpgradeRepo)
  - `171`, `400`, `479`, `789`, `164`, `400`
- `CoralReef` column 12 -- CoralReefUpgrade.x11 (CoralReefUpgradeRepo)
  - `389`, `400`, `381`, `384`, `189`, `400`

### `DreamUpg`

- `DreamUpg` column 2 -- DreamUpgrade.x1 (DreamUpgradeRepo)
  - `5`, `4`, `3`, `4`, `8`, `5`
- `DreamUpg` column 3 -- DreamUpgrade.x2 (DreamUpgradeRepo)
  - `0`, `0`, `0`, `9`, `10`, `1`

### `GamingPalette`

- `GamingPalette` column 9 -- GamingPalette.x9 (GamingPaletteRepo)
  - `9`, `9`, `9`, `9`, `9`, `9`

### `GamingUpg`

- `GamingUpg` column 1 -- GamingSuperbit.x1 (GamingSuperbitsRepo)
  - `1`, `3`, `2`, `5`, `1`, `3`
- `GamingUpg` column 2 -- GamingSuperbit.x2 (GamingSuperbitsRepo)
  - `9`, `10`, `12`, `16`, `22`, `44`

### `GamingUpgrades`

- `GamingUpgrades` column 1 -- GamingUpgrade.x1 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 2 -- GamingUpgrade.x2 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 3 -- GamingUpgrade.x3 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 4 -- GamingUpgrade.x4 (GamingUpgradeRepo)
  - `1`, `1`, `1`

### `GrimoireUpg`

- `GrimoireUpg` column 3 -- TieredUpgrade.x1 (GrimoireUpgradeRepo), VaultUpgrade.x1 (GrimoireUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `GrimoireUpg` column 7 -- TieredUpgrade.x2 (GrimoireUpgradeRepo), VaultUpgrade.x2 (GrimoireUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `GrimoireUpg` column 8 -- TieredUpgrade.x3 (GrimoireUpgradeRepo), VaultUpgrade.x3 (GrimoireUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `GuildBonuses`

- `GuildBonuses` column 4 -- GuildBonus.x1 (GuildBonusRepo)
  - `700`, `40`, `70`, `10`, `10`, `30`
- `GuildBonuses` column 5 -- GuildBonus.x2 (GuildBonusRepo)
  - `100`, `50`, `50`, `50`, `50`, `50`

### `HoleFountUPG`

- `HoleFountUPG` column 2 -- FountainUpgrade.x1 (FountainUpgradeRepo)
  - `85,169`, `171,145`, `390,86`, `301,161`, `229,171`, `326,223`

### `HolesBuildings`

- `HolesBuildings` column 1 -- HoleBuilding.x1 (HoleBuildingRepo)
  - `0`, `1`, `0`, `1`, `1`, `1`
- `HolesBuildings` column 2 -- HoleBuilding.x2 (HoleBuildingRepo)
  - `0`, `0`, `0`, `0`, `1`, `2`
- `HolesBuildings` column 4 -- HoleBuilding.x3 (HoleBuildingRepo)
  - `1`, `1`, `1`, `1`, `1`, `f`

### `IslandInfo`

- `IslandInfo` column 6 -- IslandInfo.x1 (IslandInfoRepo)
  - `1.2`, `3.5`, `4.6.3`, `5`, `1`, `7`

### `LampWishes`

- `LampWishes` column 1 -- LampWish.x1 (LampWishRepo)
  - `1`, `6`, `2`, `2`, `1`, `2`
- `LampWishes` column 2 -- LampWish.x2 (LampWishRepo)
  - `3`, `0`, `2`, `0`, `.2`, `.5`
- `LampWishes` column 3 -- LampWish.x3 (LampWishRepo)
  - `1`, `0`, `1`, `0`, `1`, `1`

### `LegendTalents`

- `LegendTalents` column 3 -- LegendTalent.x3 (LegendTalentRepo)
  - `filler`, `filler`, `filler`, `filler`, `filler`, `filler`

### `MTXinfo`

- `MTXinfo` column 4 -- GemShopItem.x1 (GemShopRepo)
  - `0`, `1`, `2`, `3`, `4`, `5`

### `MainQuests`

- `MainQuests` column 0 -- MainQuestLine.x1 (MainQuestRepo)
- `MainQuests` column 1 -- MainQuestLine.x2 (MainQuestRepo)
- `MainQuests` column 2 -- MainQuestLine.x3 (MainQuestRepo)

### `MarketExoticInfo`

- `MarketExoticInfo` column 2 -- ExoticMarketUpgrade.x1 (ExoticMarketRepo)
  - `3`, `5`, `6`, `7`, `9`, `11`
- `MarketExoticInfo` column 3 -- ExoticMarketUpgrade.x2 (ExoticMarketRepo)
  - `500`, `600`, `700`, `800`, `6`, `12`
- `MarketExoticInfo` column 4 -- ExoticMarketUpgrade.x3 (ExoticMarketRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `MarketExoticInfo` column 5 -- ExoticMarketUpgrade.x4 (ExoticMarketRepo)
  - `2`, `2`, `2`, `2`, `2`, `2`

### `NjEQ`

- `NjEQ` column 1 -- NinjaCharm.x1 (NinjaItemRepo), NinjaPristineCharm.x1 (NinjaItemRepo), NinjaGemstone.x1 (NinjaItemRepo), NinjaSymbol.x1 (NinjaItemRepo)
- `NjEQ` column 3 -- NinjaSymbol.x2 (NinjaItemRepo)
- `NjEQ` column 4 -- NinjaHandItem.x1 (NinjaItemRepo)
- `NjEQ` column 5 -- NinjaSymbol.x3 (NinjaItemRepo)

### `Occurrences`

- `Occurrences` column 1 -- Occurrence.x1 (OccurrenceRepo)
  - `1`, `3`, `5`, `6`, `8`, `10`
- `Occurrences` column 2 -- Occurrence.x2 (OccurrenceRepo)
  - `14`, `300`, `51`, `24`, `301`, `27`
- `Occurrences` column 3 -- Occurrence.x3 (OccurrenceRepo)
  - `553`, `1462`, `658`, `1173`, `993`, `551`
- `Occurrences` column 4 -- Occurrence.x4 (OccurrenceRepo)
  - `484`, `795`, `342`, `355`, `708`, `337`
- `Occurrences` column 5 -- Occurrence.x5 (OccurrenceRepo)
  - `1`, `2`, `3`, `4`, `5`, `6`
- `Occurrences` column 6 -- Occurrence.x6 (OccurrenceRepo)
  - `1`, `30`, `50`, `60`, `70`, `75`

### `OrbletMarket`

- `OrbletMarket` column 1 -- OrbletMarketUpgrade.x1 (OrbletMarketRepo)
  - `2`, `3`, `5`, `10`, `25`, `20`
- `OrbletMarket` column 2 -- OrbletMarketUpgrade.x2 (OrbletMarketRepo)
  - `50`, `1.08`, `1.120`, `1.250`, `1.250`, `1.125`
- `OrbletMarket` column 3 -- OrbletMarketUpgrade.x3 (OrbletMarketRepo)
  - `5`, `200`, `100`, `50`, `50`, `100`
- `OrbletMarket` column 4 -- OrbletMarketUpgrade.x4 (OrbletMarketRepo)
  - `1`, `5`, `1`, `1`, `4`, `1`
- `OrbletMarket` column 5 -- OrbletMarketUpgrade.x5 (OrbletMarketRepo)
  - `1`, `1`, `1`, `4`, `1`, `1`

### `Owlz`

- `Owlz` column 1 -- Feather.x1 (FeatherRepo), OwlUpgrade.x0 (OrionUpgradeRepo), OwlUpgrade.x0 (PoppyUpgradeRepo)
  - `5`, `350`, `500`, `3000`, `1000000.0`, `2000000.0`
- `Owlz` column 2 -- Feather.x2 (FeatherRepo), OwlUpgrade.x1 (OrionUpgradeRepo), OwlUpgrade.x1 (PoppyUpgradeRepo)
  - `1.1`, `25`, `1.11`, `1.16`, `14`, `1.12`
- `Owlz` column 3 -- Feather.x3 (FeatherRepo)
  - `100`, `1000`, `2500`, `30000`, `750000`, `10000000.0`
- `Owlz` column 6 -- Feather.x4 (FeatherRepo), OwlUpgrade.x2 (OrionUpgradeRepo), OwlUpgrade.x2 (PoppyUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `PetGenes`

- `PetGenes` column 2 -- PetGene.x2 (PetGeneRepo)
  - `5`, `10`, `12`, `13`, `17`, `15`

### `PetStats`

- `PetStats` column 1 -- PetStat.x1 (PetStatRepo)
  - `0`, `_`, `1`, `2`, `3`, `4`
- `PetStats` column 2 -- PetStat.x2 (PetStatRepo)
  - `2`, `2`, `2`, `2`, `2`, `2`
- `PetStats` column 3 -- PetStat.x3 (PetStatRepo)
  - `10`, `10`, `10`, `10`, `10`, `10`
- `PetStats` column 4 -- PetStat.x4 (PetStatRepo)
  - `3`, `3`, `3`, `3`, `3`, `3`

### `PrayerInfo`

- `PrayerInfo` column 3 -- Prayer.x1 (PrayerRepo)
  - `30`, `30`, `25`, `20`, `5`, `10`
- `PrayerInfo` column 4 -- Prayer.x2 (PrayerRepo)
  - `250`, `20`, `10`, `15`, `12`, `10`

### `ResGridSquares`

- `ResGridSquares` column 2 -- ResearchGridBonus.x1 (ResearchGridBonusRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `ResGridSquares` column 3 -- ResearchGridBonus.x2 (ResearchGridBonusRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ResGridSquares` column 4 -- ResearchGridBonus.x3 (ResearchGridBonusRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ResGridSquares` column 5 -- ResearchGridBonus.x4 (ResearchGridBonusRepo)
  - `desc`, `desc`, `desc`, `desc`, `desc`, `desc`

### `RoyalResources`

- `RoyalResources` column 0 -- RoyalResource.x1 (RoyalResourceRepo)
  - `93`, `197`, `327`, `343`, `467`, `395`
- `RoyalResources` column 1 -- RoyalResource.x2 (RoyalResourceRepo)
  - `361`, `151`, `115`, `281`, `403`, `198`
- `RoyalResources` column 2 -- RoyalResource.x3 (RoyalResourceRepo)
  - `1000000`, `15000`, `1500`, `50000`, `50000`, `30000`
- `RoyalResources` column 3 -- RoyalResource.x4 (RoyalResourceRepo)
  - `5`, `3`, `3`, `3`, `5`, `0`

### `SigilDesc`

- `SigilDesc` column 7 -- Sigil.x1 (SigilRepo)
  - `50000`, `60000`, `70000`, `90000`, `100000`, `130000`
- `SigilDesc` column 8 -- Sigil.x2 (SigilRepo)
  - `40`, `40`, `40`, `40`, `1000`, `30`
- `SigilDesc` column 9 -- Sigil.x3 (SigilRepo)
  - `250000`, `300000`, `400000`, `500000`, `600000`, `700000`
- `SigilDesc` column 10 -- Sigil.x4 (SigilRepo)
  - `100`, `100`, `100`, `100`, `5000`, `50`
- `SigilDesc` column 11 -- Sigil.x5 (SigilRepo)
  - `10000000`, `20000000`, `30000000`, `50000000`, `60000000`, `100000000`
- `SigilDesc` column 12 -- Sigil.x6 (SigilRepo)
  - `200`, `200`, `200`, `200`, `10000`, `60`

### `SpelunkRocks`

- `SpelunkRocks` column 2 -- SpelunkingDiscovery.x1 (DiscoveryRepo)
  - `1`, `1`, `2`, `2`, `3`, `4`
- `SpelunkRocks` column 4 -- SpelunkingDiscovery.x2 (DiscoveryRepo)
  - `0`, `0`, `0`, `0`, `0`, `1`
- `SpelunkRocks` column 5 -- SpelunkingDiscovery.x3 (DiscoveryRepo)
  - `1`, `1`, `1`, `1`, `1`, `1.2`
- `SpelunkRocks` column 6 -- SpelunkingDiscovery.x4 (DiscoveryRepo)
  - `0`, `2`, `6`, `11`, `16`, `20`
- `SpelunkRocks` column 7 -- SpelunkingDiscovery.x5 (DiscoveryRepo)
  - `1`, `f`, `f`, `f`, `f`, `f`

### `SpelunkUpg`

- `SpelunkUpg` column 5 -- SpelunkingUpgrade.x1 (UpgradeRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `SpelunkUpg` column 8 -- SpelunkingUpgrade.x2 (UpgradeRepo)
  - `0`, `1`, `2`, `3`, `0`, `1`
- `SpelunkUpg` column 9 -- SpelunkingUpgrade.x3 (UpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `Spelunky`

- `Spelunky[18]`, comma-separated, value 2 -- BigFishBonus.x0 (BigFishBonusRepo)
  - `10`, `8`, `20`, `10`, `25`, `10`
- `Spelunky[18]`, comma-separated, value 3 -- BigFishBonus.x1 (BigFishBonusRepo)
  - `26`, `29`, `31`, `33`, `35`, `38`

### `StarQuests`

- `StarQuests` column 1 -- Constellation.x1 (ConstellationRepo)
  - `908`, `827`, `575`, `387`, `296`, `653`
- `StarQuests` column 4 -- Constellation.x2 (ConstellationRepo)
  - `99`, `99`, `99`, `99`, `99`, `30`
- `StarQuests` column 5 -- Constellation.x3 (ConstellationRepo)
  - `4`, `1`, `4`, `3`, `3`, `1`

### `SteamAchieves`

- `SteamAchieves` column 0 -- SteamAchieveRow.x1 (SteamAchieveRepo)
  - `1`, `1`, `1`, `20`, `40`, `60`
- `SteamAchieves` column 1 -- SteamAchieveRow.x2 (SteamAchieveRepo)
  - `10`, `18`, `25`, `8`, `12`, `16`
- `SteamAchieves` column 2 -- SteamAchieveRow.x3 (SteamAchieveRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `SteamAchieves` column 3 -- SteamAchieveRow.x4 (SteamAchieveRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `TDtraits`

- `TDtraits` column 1 -- TowerTrait.x1 (TowerTraitRepo)
  - `25`, `15`, `50`, `15`, `200`, `25`
- `TDtraits` column 2 -- TowerTrait.x2 (TowerTraitRepo)
  - `3`, `4`, `4`, `4`, `4`, `0`
- `TDtraits` column 4 -- TowerTrait.x3 (TowerTraitRepo)
  - `5`, `25`, `2`, `2`, `20`, `15`
- `TDtraits` column 5 -- TowerTrait.x4 (TowerTraitRepo)
  - `5`, `5`, `5`, `5`, `1`, `9`

### `TaskDescriptions`

- `TaskDescriptions` column 2 -- TaskDescription.x1 (TaskDescriptionRepo)
  - `broken_homes|more_widows|sad_ch…`, `Blank420q`, `Blank420q`, `Bored_Bean|Slime|Carrotman|Giga…`, `Blank420q`, `Blank420q`
- `TaskDescriptions` column 3 -- TaskDescription.x2 (TaskDescriptionRepo)
  - `5`, `5`, `5`, `5`, `5`, `5`

### `TaskShopDesc`

- `TaskShopDesc` column 2 -- TaskShopEntry.x1 (TaskShopDescRepo)
  - `0`, `0`, `0`, `0`, `0`, `1`
- `TaskShopDesc` column 3 -- TaskShopEntry.x2 (TaskShopDescRepo)
  - `0`, `0`, `0`, `0`, `0`, `6`
- `TaskShopDesc` column 4 -- TaskShopEntry.x3 (TaskShopDescRepo)
  - `0`, `0`, `0`, `0`, `0`, `2`
- `TaskShopDesc` column 5 -- TaskShopEntry.x4 (TaskShopDescRepo)
  - `5`, `10`, `12`, `10`, `10`, `5`
- `TaskShopDesc` column 6 -- TaskShopEntry.x5 (TaskShopDescRepo)
  - `1`, `1`, `1`, `2`, `1`, `2`
- `TaskShopDesc` column 9 -- TaskShopEntry.x6 (TaskShopDescRepo)
  - `B|C|E|F|H|BCEFH`, `Blank420q`, `Blank420q`, `Blank420q`, `Blank420q`, `Shoes|Pants|Torso|Helmet|Pendan…`
- `TaskShopDesc` column 11 -- TaskShopEntry.x7 (TaskShopDescRepo)
  - `0`, `2`, `4`, `5`, `7`, `0`

### `Titans`

- `Titans` column 1 -- Titan.x1 (TitanRepo)
  - `100`, `100`, `100`, `100`, `100`, `100`
- `Titans` column 2 -- Titan.x2 (TitanRepo)
  - `1`, `14`, `24`, `28`, `30`, `15`
- `Titans` column 3 -- Titan.x3 (TitanRepo)
  - `3`, `3`, `1`, `2`, `3`, `7`
- `Titans` column 4 -- Titan.x4 (TitanRepo)
  - `600`, `520`, `600`, `420`, `480`, `520`
- `Titans` column 5 -- Titan.x5 (TitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 6 -- Titan.x6 (TitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 7 -- Titan.x7 (TitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 8 -- Titan.x8 (TitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 9 -- Titan.x9 (TitanRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `Titans` column 10 -- Titan.x10 (TitanRepo)
  - `10`, `15`, `20`, `25`, `10`, `500`
- `Titans` column 11 -- Titan.x11 (TitanRepo)
  - `9`, `13`, `25`, `31`, `82`, `10`
- `Titans` column 12 -- Titan.x12 (TitanRepo)
  - `17`, `0`, `11`, `1`, `54`, `7`

### `TrappingInfo`

- `TrappingInfo` column 1 -- Critter.x1 (CritterRepo)
  - `1`, `2`, `6`, `8`, `8`, `1`
- `TrappingInfo` column 3 -- Critter.x2 (CritterRepo)
  - `8`, `8`, `7`, `10`, `9`, `8`

### `UpgradeVault`

- `UpgradeVault` column 3 -- TieredUpgrade.x1 (UpgradeVaultRepo), VaultUpgrade.x1 (UpgradeVaultRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `UpgradeVault` column 7 -- TieredUpgrade.x2 (UpgradeVaultRepo), VaultUpgrade.x2 (UpgradeVaultRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `UpgradeVault` column 8 -- TieredUpgrade.x3 (UpgradeVaultRepo), VaultUpgrade.x3 (UpgradeVaultRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `WeeklySHOP`

- `WeeklySHOP` column 4 -- WeeklyShop.x1 (WeeklyShopRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `WorshipBASEinfos`

- `WorshipBASEinfos` column 0 -- WorshipTotem.x1 (WorshipRepo)
  - `3`, `5`, `9`, `15`, `30`, `55`
- `WorshipBASEinfos` column 1 -- WorshipTotem.x2 (WorshipRepo)
  - `130`, `70`, `40`, `190`, `300`, `45`
- `WorshipBASEinfos` column 3 -- WorshipTotem.x3 (WorshipRepo)
  - `0`, `21`, `38`, `56`, `74`, `91`
- `WorshipBASEinfos` column 4 -- WorshipTotem.x4 (WorshipRepo)
  - `170`, `42`, `655`, `42`, `2`, `158`
- `WorshipBASEinfos` column 5 -- WorshipTotem.x5 (WorshipRepo)
  - `570`, `357`, `200`, `357`, `493`, `362`
- `WorshipBASEinfos` column 6 -- WorshipTotem.x6 (WorshipRepo)
  - `25`, `40`, `60`, `90`, `120`, `250`
- `WorshipBASEinfos` column 7 -- WorshipTotem.x7 (WorshipRepo)
  - `60`, `250`, `1000`, `3000`, `8000`, `20000`
- `WorshipBASEinfos` column 8 -- WorshipTotem.x8 (WorshipRepo)
  - `1`, `10`, `30`, `40`, `50`, `60`

### `ZenithMarket`

- `ZenithMarket` column 5 -- ZenithMarket.x1 (ZenithMarketRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`

### Not asked about

**19** more placeholder fields sit on **5** model(s) no repository declares as its own, and none of them is one column of a section's rows -- `StampData` unpacks a comma-packed description line, and `PostOfficeUpgrade` is one slot of a group that repeats three times along its row. Counted here rather than made into a question that would have to invent an address:

- `ChapterBonus`: x1, x2, x3, x4, x5, x6
- `DungeonPassive`: x1, x2
- `PostOfficeExtra`: x1, x2, x3, x4, x5
- `PostOfficeUpgrade`: x1, x2
- `StampData`: x1, x2, i10, i12
