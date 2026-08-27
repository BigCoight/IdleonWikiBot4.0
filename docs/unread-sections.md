# Tables nothing reads, 1.20a

The port tracker answers how much of 3.0 is done. This answers a larger
question: how much of the *game* is modelled at all.

- **133 of 310 tables are read** by a repository.
- **177 are not.**
- **168 of those were never within 3.0's reach either** -- its
  reader could name 131 tables, so finishing the port finishes 3.0's
  coverage, not the game's.

Plenty below is interface scaffolding no wiki would show. The list is a
starting point for a person, not a verdict.

**A width match is a hint and nothing more.** Where every row of a table
is the same width, the models that read rows of that width are named --
it costs nothing and occasionally saves an hour. It is not a reason to
bind anything: decision 24 counted 127 asset families matching some
table's row count exactly, and nearly all of it meant nothing.

| Table | Rows | Shape | First row |
| --- | ---: | --- | --- |
| `SceneNPCquestOrder` | 349 | values, not rows | `TP_Pete1` |
| `MapAFKtargetSide` | 327 | 1 wide | `_` |
| `MapMainNPC` | 327 | values, not rows | `Scripticus` |
| `SceneNPCnodes` | 327 | ragged, 1-13 | `9`, `10`, `16`, `13`, `15`, `14` |
| `SceneTransitions` | 327 | ragged, 1-5 | `["5", "MininggA"]`, `["6", "zDesertaTown"]`, `["7", "GrasslandsA"]` |
| `AchSteam2Reg` | 130 | values, not rows | `11` |
| `CardsHideStats` | 122 | values, not rows | `Crystal0` |
| `NPCdialogueChina` | 103 | ragged, 2-63 | `厕纸皮特`, `喂,_叫你呢!_没错,_就是你,_那个不是便便的家伙..._你能帮帮我吗？`, `我刚丢了工作。愚蠢的便便,_它们觉得自己比我强!_毫不夸张的说,_我从一生下来就比它们…`, `没错,_我受够这个地方了!_我要报复,_现在就要!_@_任务:在200秒内打败40个便…`, `你的背包空间不够!_赶紧腾点地方出来,_然后再跟我说话!`, `哈,_这下它们该学乖了吧!_但是,_出于某种原因,_把我的怒气盲目地撒到其他人身上..…` |
| `NPCdialogueGer` | 103 | ragged, 2-63 | `TP_Pete`, `Hey_du!_Ja,_du,_derjenige,_der_kein_Stinkha…`, `Ich_habe_gerade_meinen_Job_verloren._Diese_…`, `Das_war's,_ich_habe_die_Nase_voll_von_diese…`, `Nicht_genug_Platz_im_Inventar!_Mach_Platz_u…`, `Hah,_das_wird_es_ihnen_zeigen!_Aber_aus_irg…` |
| `NPCdialogueJapan` | 103 | ragged, 2-63 | `TPピート`, `おーい、君!_そうだよ、そこのプリプリしてない君だよ。ちょっと手伝ってくれない？`, `ついさっき仕事を失ってしまったところなんだ。あんのプープどもめ、ボクをバカにしやがって…`, `もういい、こんな場所はもうたくさんだ!_今すぐ仕返ししてやらないと気が済まないよ!__…`, `インベントリにスペースが足りないよ!_スペースを空けてからまたボクに話しかけて!_`, `フン、ざまあみやがれってんだ!_でも、なんでかな..._やみくもに自分の怒りを他人にぶ…` |
| `NPCdialogueKorea` | 103 | ragged, 2-63 | `TP_피트`, `얘,_너!_그래,_너_말야,_똥_아닌_쪽..._나_좀_도와줄_수_있겠어?`, `방금_일에서_잘렸어._멍청한_똥덩어리들,_지들이_나보다_나은줄_알아!_난_말_…`, `됐어,_나도_여기가_질렸어._여길_떠나고_싶어._지금_당장!_@_퀘스트:_20…`, `인벤토리_공간이_충분치_않네!_가방을_좀_비우고_다시_말걸어_줘!`, `하,_그정도면_알아들었을_거야!_하지만_왠지,_내_분노를_마구_표출해도_기분이…` |
| `NPCdialogue0` | 102 | ragged, 2-63 | `Pierre_Péku`, `Hey_toi!_Oui_toi,_celui_qui_n'est_pas_un_po…`, `Je_viens_juste_de_perdre_mon_travail._Stupi…`, `C'est_bon,_j'en_ai_assez_de_cet_endroit!_Je…`, `Pas_assez_d'espace_dans_l'inventaire!_Va_fa…`, `Ha,_ça_leur_apprendra!_Mais,_pour_une_raiso…` |
| `FlagReqs` | 96 | values, not rows | `10000000` |
| `AccountWideQuests` | 95 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `Obol_Altar`, `1`, `0` |
| `NjEQ` | 87 | ragged, 5-6 | `0`, `0`, `Straw_Hat`, `A_basic_hat_made_of_straw_held_together_by_…`, `filler` |
| `AlchemyVialItems` | 86 | values, not rows | `Copper` |
| `AlchemyVialItemsPCT` | 86 | values, not rows | `99` |
| `NPCdialogueFillerLang` | 84 | 1 wide | `NAME_IN_GERMAN` |
| `ArmoryUpg` | 83 | 10 wide, as `TieredUpgrade` | `Resource_Grades_製`, `1`, `1.00`, `0`, `1`, `1` |
| `MarketExoticInfo` | 80 | 6 wide, as `AtomCollider`, `Bribe`, `GamingUpgrade` and 6 more | `SPROUTLUCK_I`, `}x_crop_evolution_chance`, `3`, `500`, `1`, `2` |
| `Occurrences` | 80 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `Bored_Tree`, `1`, `14`, `553`, `484`, `1` |
| `RoyalResources` | 80 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `93`, `361`, `1000000`, `5` |
| `NonAFKmonsters` | 74 | values, not rows | `frogNest` |
| `CompassIconz` | 67 | values, not rows | `0` |
| `ImgInstCards` | 67 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `776`, `6`, `0` |
| `SteamAchieves` | 61 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `1`, `10`, `0`, `0` |
| `GemPopupBundleMessages` | 56 | values, not rows | `..._wait,_whats_going_on?_What_am_I_meant_t…` |
| `MainQuests` | 56 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `[0, 0]`, `[6, 9, 13, 17, 20, 23, 25, 33, 39, 42]`, `[99999]` |
| `TalentMultiDisp` | 56 | values, not rows | `_AAAAA` |
| `BGselectOrder` | 48 | values, not rows | `0` |
| `ClassSpecializeSkills` | 48 | values, not rows | `0` |
| `UnlockinRNGitems` | 48 | values, not rows | `0` |
| `TournyStuff` | 43 | ragged, 8-11 | `肥`, `肢`, `肖`, `肋`, `肉`, `職` |
| `ClassAccountBonus` | 42 | 2 wide, as `DivinityStyle` | `Z`, `0` |
| `ClassFamilyBonuses` | 42 | 7 wide, as `ArcadeBonus`, `Critter`, `Feather` and 5 more | `NO_FAMILY_BONUS`, `_`, `_`, `txt`, `_`, `_` |
| `ClassPromotionChoices` | 42 | ragged, 1-3 | `Na` |
| `DungPlatforms` | 42 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `407,566,183,65,400,229,564,907,419,25,552,4…`, `1;0,3;3;1,2,5;5;3,4;`, `0;0,1;0;1,0,1;0;1,0;`, `0;0,127;0;127,0,447;0;447,0;`, `31,1280,800,300,5,9`, `Defeat_the_giant_mafioso_before_it_reaches_…` |
| `SpecLetters` | 41 | values, not rows | `SLq0` |
| `CharFamInfo` | 40 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `787`, `396`, `1` |
| `QuestsToRECLAIM` | 40 | values, not rows | `Scripticus2` |
| `SpecLetters2` | 40 | values, not rows | `SLqB0` |
| `NewCharLvReq` | 38 | values, not rows | `0` |
| `RG_KillReq` | 32 | values, not rows | `27` |
| `MineheadUPG` | 30 | 6 wide, as `AtomCollider`, `Bribe`, `GamingUpgrade` and 6 more | `Base_Damage_I`, `9999`, `1.10`, `1`, `0`, `Boosts_your_base_damage_in_the_classic_game…` |
| `PlayerSelectBG` | 30 | 2 wide, as `DivinityStyle` | `6bg.png`, `Plat23.png` |
| `DesertBossLimbs` | 27 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `700`, `159`, `99`, `99`, `0`, `0` |
| `GuildGPtasks` | 26 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `Defeat_Monsters`, `300`, `10` |
| `ClassFamilyBonusDISPorder` | 25 | values, not rows | `7` |
| `CoinStrings` | 25 | values, not rows | `^` |
| `ExpBarHues` | 25 | values, not rows | `0` |
| `GemShopExtraDisplay` | 25 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `1`, `883`, `132` |
| `AchBallzBonuses` | 24 | 2 wide, as `DivinityStyle` | `40`, `3` |
| `DungEquipClassReq` | 24 | 5 wide, as `BigFishBonus`, `ButtonTask`, `Card` and 5 more | `7`, `25`, `0`, `0`, `0` |
| `SkillDescriptions` | 24 | ragged, 1-12 | `Mining_Efficiency:`, `Mining_Speed:`, `Multi-Ore_Drop_Chance:`, `Ore_Value_Per_Drop:`, `EXP_Multiplier:`, `Minigame_Reward_Multi:` |
| `SkillNames` | 24 | values, not rows | `Mining` |
| `WorldServerNames` | 24 | values, not rows | `Pizza` |
| `get_vertices` | 24 | values, not rows | `-1` |
| `MusicTracks` | 23 | ragged, 1-31 | `999` |
| `SkillLvReqSymbol` | 22 | values, not rows | `KillsSkull.png` |
| `BoatsInHarbor` | 20 | 2 wide, as `DivinityStyle` | `218`, `81` |
| `NonAFKscreens` | 20 | values, not rows | `27` |
| `PatchNotesInfo` | 20 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `V0.05`, `NEW_CONTENT;_@_*Complete_180_tasks_to_unloc…`, `Tasks_are_the_main_way_to_unlock_recipes_fo…`, `talk_to_the_Taskmaster_in_each_World_town_t…` |
| `TalentPow10Disp` | 20 | values, not rows | `_Max_HP` |
| `PetIDtoBundle` | 19 | values, not rows | `bon_s` |
| `SnowBossLimbs` | 19 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `70`, `553`, `211`, `17`, `13`, `0` |
| `CloudsMap` | 18 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `317`, `-15`, `4` |
| `Dungeon3Jobs` | 18 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `Collect_goldfish_from_the_water_reservoire.…`, `2`, `0`, `0` |
| `SailingMapPaths` | 17 | ragged, 2-12 | `[195, 111]`, `[202, 199]` |
| `AdvancedOptions` | 16 | values, not rows | `Disable_Daily_Pack_Popups|#` |
| `EvolvingBundles` | 16 | 6 wide, as `AtomCollider`, `Bribe`, `GamingUpgrade` and 6 more | `52`, `2500`, `800`, `7`, `bin_a`, `JELLY_JOY_PACK:` |
| `GrassBossLimbs` | 16 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `66`, `70`, `44`, `97`, `15`, `0` |
| `AFKdescriptions` | 15 | ragged, 1-11 | `KILLS]HR;@`, `MONEY]HR;@`, `EXP]HR;@`, `SURVIVABILITY;@`, `AFK_GAINS_RATE;@`, `MONSTER_HP;@` |
| `AFKicons` | 15 | values, not rows | `ClassIconsF` |
| `BugNestCurrentMap` | 15 | values, not rows | `51` |
| `BugNestInfo` | 15 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `1`, `905`, `17` |
| `RandoListo2` | 15 | ragged, 6-25 | `Gives_3x_more_₣_when_picked,_but_gives_no_g…`, `Gives_4x_₣_per_evolution_instead_of_the_nor…`, `Gives_growth_cycles_to_surrounding_plants_w…`, `Gives_2x_more_₣_when_picked,_and_5x_more_ga…`, `Instantly_grows_plants,_the_amount_based_on…`, `Gives_7x_more_₣_when_picked,_and_3x_more_ga…` |
| `SummonEnemies` | 15 | ragged, 9-135 | `mushG`, `frogG`, `Copper`, `Iron`, `poopSmall`, `Plat` |
| `XYoffsetCape` | 15 | ragged, 8-42 | `1`, `0`, `0`, `0`, `0`, `0` |
| `AlchemyVialQTYreq` | 14 | values, not rows | `0` |
| `AnimationOffsets` | 14 | ragged, 10-42 | `1`, `0`, `0`, `0`, `0`, `0` |
| `ExtraLetters4Chat` | 14 | values, not rows | `,` |
| `StartupImgInst` | 13 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `406`, `120`, `0`, `0`, `0`, `1` |
| `NestActorNum` | 12 | values, not rows | `16` |
| `OptionsTogglesData` | 12 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `9`, `-1`, `1` |
| `SpeedNames` | 12 | values, not rows | `IMMOBILE` |
| `CogMapKeys` | 11 | values, not rows | `_Build_Rate/HR` |
| `CogMapSurroundDisp` | 11 | values, not rows | `G` |
| `CogMatrices` | 11 | ragged, 1-12 | `[0, 1]`, `[0, -1]`, `[1, 0]`, `[-1, 0]` |
| `TalentEnhDisp` | 11 | values, not rows | `Plunderous_mobs_spawn_twice_as_often._Also,…` |
| `MapMulticharReq` | 10 | values, not rows | `2` |
| `Num` | 10 | values, not rows | `0` |
| `OrbletMarket` | 10 | 7 wide, as `ArcadeBonus`, `Critter`, `Feather` and 5 more | `EMULSION`, `2`, `50`, `5`, `1`, `1` |
| `CarryCapItemNames` | 9 | ragged, 1-3 | `Ores`, `Bars`, `Barrels` |
| `TDtraits` | 9 | 6 wide, as `AtomCollider`, `Bribe`, `GamingUpgrade` and 6 more | `+{%_chance_to_multi_hit`, `25`, `3`, `Hits_push_back_Non_Gigao_enemies_by_+{_pixe…`, `5`, `5` |
| `WorshipBASEinfos` | 8 | 9 wide, as `Constellation`, `IslandInfo`, `MarketInfo` and 2 more | `3`, `130`, `goblinG`, `0`, `170`, `570` |
| `WorshipInfo` | 8 | 30 wide | `[2, 0, 2, 0]`, `[5, 0, 2, 0]`, `[10, 0, 1, 0]`, `[2, 0, 2, 1]`, `[1, 0, 3, 0]`, `[2, 1, 2, 0]` |
| `WorshipMapType` | 8 | values, not rows | `0` |
| `WorshipNODESnETC` | 8 | 2 wide, as `DivinityStyle` | `[4, 3, 5]`, `[0, 0, 1]` |
| `AnvilRecipeHints` | 7 | ragged, 24-88 | `_`, `Craft_Boxing_Gloves_to_unlock`, `Craft_Boxing_Gloves_to_unlock`, `Craft_Boxing_Gloves_to_unlock`, `_`, `_` |
| `ArcadeRewardPossibilities` | 7 | ragged, 3-8 | `["a0", "1", "25"]`, `["a7", "3", "33.3"]`, `["a8", "50xLV", "41.7"]` |
| `DeathNoteMobs` | 7 | ragged, 11-19 | `mushG`, `mushR`, `frogG`, `beanG`, `slimeG`, `snakeG` |
| `ItemEquipDesc` | 7 | values, not rows | `You're_truly_one_in_a_million!` |
| `PowerSuffixes` | 7 | values, not rows | `Mining` |
| `RandoMap` | 7 | values, not rows | `80` |
| `RiftStuff` | 7 | ragged, 14-100 | `DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_…`, `KILL_200000_MONSTERS_WHILE_AFK._YOU'VE_KILL…`, `COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_…`, `DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,…`, `DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CH…`, `KILL_A_LAVA_SKULL_MONSTER_ON_2_CHARS._SKULL…` |
| `AchieveOrderingz` | 6 | ragged, 71-72 | `0`, `2`, `1`, `3`, `4`, `5` |
| `AchieveSpacing` | 6 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `65`, `56`, `63`, `11` |
| `CompanionDefLANG` | 6 | 24 wide | `All_Divinities_from_World_5_count_as_Active`, `+25_Lv_for_all_Talents`, `You_can_use_Storage_Chest_anywhere_in_Quick…`, `{100%_Drop_Rate_and_Exp_from_monsters`, `All_big_bubbles_in_Alchemy_count_as_equipped`, `{5%_All_Skill_Efficiency` |
| `IslandPlatformsInfo` | 6 | 8 wide, as `BubbaUpgrade`, `Companion`, `FishingToolkit` and 3 more | `459,1192,727,920,1200,1270`, `1;0`, `0;0`, `0;0`, `146,1632,928,750,0,23`, `0,684,320,737` |
| `ItemNamesLANG` | 6 | 1423 wide | `Copper_Ore`, `Iron_Ore`, `Gold_Ore`, `Platinum_Ore`, `Dementia_Ore`, `Void_Ore` |
| `MobNamesLANG` | 6 | ragged, 266-267 | `Fire_Forge`, `Cinder_Forge`, `Bandit_Bob`, `Forest_Soul`, `Dune_Soul`, `Rooted_Soul` |
| `NumberOfWeaponsMAP` | 6 | values, not rows | `0` |
| `ObolRarities` | 6 | values, not rows | `Bronze` |
| `SpelunkingOverworldZones` | 6 | values, not rows | `5,Spelunking0` |
| `AlchemyCoords` | 5 | ragged, 35-88 | `[122, 262]`, `[76, 224]`, `[140, 189]`, `[79, 142]`, `[128, 92]`, `[85, 259]` |
| `AlchemyShopsLANG` | 5 | 36 wide | `OBOLES_MÉDIOCRES`, `Une_obole_aléatoire_de_très_mauvaise_qualit…`, `PIERRE_FAIBLE`, `Donne_une_Pierre_Bonus_de_faible_qualité._T…`, `EAU_DISTILLÉE`, `Cette_Eau_Distillée_a_été_purifiée_en_ruiss…` |
| `ArrowBulletFrames` | 5 | values, not rows | `1` |
| `BubbleLANG` | 5 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `["RAGE'O'VOLANT", "+{_au_total_de_FOR._Atte…`, `["PAS_CHASS\u00c9S", "+{_au_total_d'AGI._Pr…`, `["G\u00c9NIE_INCOMPRIS", "+{_au_total_d'INT…`, `["BINGO", "+{_CHA._De_plus,_cette_bulle_aug…` |
| `CardBonusDesc` | 5 | ragged, 94-96 | `+{_nothing`, `+{_PV_de_Base`, `+{_CHA_de_Base`, `+{_PM_de_Base`, `+{_DMG_DE_Base`, `+{_INT_de_Base` |
| `EquipmentBonusMISC` | 5 | 72 wide | `+{_nothing`, `%_VITESSE`, `%_TAUX_DE_BUTIN`, `%_D'ARGENT`, `%_EXP_DES_MONSTRES`, `%_DMG_AUX_BOSS` |
| `FishItemXYcoords` | 5 | 7 wide, as `ArcadeBonus`, `Critter`, `Feather` and 5 more | `;`, `}`, `|`, `\`, `?`, `<` |
| `GemshopEtcLANG` | 5 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `["COMINGSOON", "COMINGSOON", "COMINGSOON", …`, `["Les_bonbons_temporels_vous_permettent_d'a…`, `["Les_Pierres_Bonus_Premium_peuvent_uniquem…` |
| `Genders` | 5 | values, not rows | `Male` |
| `LangMapName` | 5 | ragged, 250-251 | `Plaines_Du_Débutant`, `Prairies_Champiverts`, `Champs_De_Grenouilles`, `JungleZ`, `ChoixJoueur`, `ChoixJoueur` |
| `PlayerInfoStatsLANG` | 5 | 18 wide | `PV_MAX:`, `PM_MAX:`, `Dommages:`, `FOR:`, `AGI:`, `INT:` |
| `RandostuffLANG` | 5 | 56 wide | `Collecter_`, `Vaincre_`, `votre_maximum_lv;_`, `Bon,_je_présume_que_je_suis_coincé_ici_pour…`, `Où_sont_les_flèches_du_didacticiel_qui_vous…`, `Tu_eh..._n'élimines_pas_de_monstre_en_resta…` |
| `StartingHat` | 5 | 2 wide, as `DivinityStyle` | `None`, `;` |
| `TalentDescLANG` | 5 | 680 wide | `[["Augmente_les_PV_max_de_{"], ["1", ".15",…`, `[["Augmente_les_MP_max_de_{"], ["1", ".1", …`, `[["Augmente_les_gains_d'EXP_de_{%|(Uniqueme…`, `[["Chaque_monstre_donne_|{%_d'argent_en_plu…`, `[["Augmente_les_chances_de_butin_rare|par_{…`, `[["Augmente_les_D\u00e9g\u00e2ts_d'Arme_de_…` |
| `TalentNamesLANG` | 5 | ragged, 680-682 | `PV_AMPLIFIÉS`, `PM_AMPLIFIÉS`, `EXP_AMPLIFIÉE`, `ARGENT_DE_POCHE`, `LA_CHANCE_DU_DÉBUTANT`, `HACHE_AFFÛTÉE` |
| `VialsLANG` | 5 | 120 wide | `CUIVRONNÉ`, `+{%_à_la_vitesse_d'Infusion_du_Chaudron_Ora…`, `SIROP_SCINDÉ`, `+{%_à_la_vitesse_d'Infusion_du_Chaudron_Ver…`, `SOUPE_DE_CHAMPIS`, `+{%_à_la_vitesse_d'Infusion_du_Chaudron_Jau…` |
| `gemshopDescLANG` | 5 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `[[["Blank", "NAME_OF_ITEM"], ["Blank", "NAM…`, `[[["JUSTE_UN,_S'IL_VOUS_PLAIT", "Obtenez_un…`, `[[["PIERRE_DE_FORCE", "+5_en_FOR_\u00e0_l'o…` |
| `CauldronP2Wbonuses` | 4 | ragged, 2-3 | `["3", ".2", "add"]`, `["2.5", "100", "decayMulti"]`, `["70", "100", "decay"]` |
| `ClassStatTypes` | 4 | 2 wide, as `DivinityStyle` | `LUK`, `LUK` |
| `Hints` | 4 | ragged, 10-26 | `["Hint_Intro_\u4f20", "Hints_will_tell_you_…`, `["Game_Overview_\u4f2a", "Juggle_between_fi…`, `["NPCs_\u4f2f", "Many_quests_give_unique_it…`, `["Talents_\u4f30", "You_get_3_Talent_Points…`, `["Specialized_Skills_\u4f34", "Warriors_spe…`, `["New_Characters_\u4f3c", "Make_new_charact…` |
| `MinigameANItoHS` | 4 | values, not rows | `0` |
| `NonDMGLinemonsterTypes` | 4 | values, not rows | `Ore` |
| `ObolShapes` | 4 | values, not rows | `Circle` |
| `ObolXYcoords` | 4 | ragged, 1-24 | `[264, 134, 1, 32]`, `[330, 154, 0, 0]`, `[398, 134, 2, 105]`, `[466, 154, 0, 40]`, `[532, 134, 1, 60]`, `[286, 196, 0, 25]` |
| `SkillDescNumber1` | 4 | values, not rows | `20` |
| `TotalFramesPerSpriteForAnimationABC` | 4 | values, not rows | `17` |
| `TournyRewards` | 4 | ragged, 1-3 | `EquipmentRingsChat12` |
| `CompanionSetsInfo` | 3 | ragged, 0-2 | `0,10,0,1,3,6,10,11|12,23,12,14,17,20,23,12|…` |
| `CosmoUpgrades` | 3 | ragged, 9-12 | `["25", "0", "Monumental_Vibes", "All_of_you…`, `["1", "0", "String_is_Strung", "Adds_{_more…`, `["30", "0", "Wishy_Washy", "+{%_chance_to_g…`, `["35", "0", "Rupies_Everywhere", "Increases…`, `["1", "0", "Profoun-tain", "Each_level_give…`, `["10", "0", "Confused_Bonus", "Who_am_I_to_…` |
| `EmperorBon` | 3 | ragged, 12-48 | `}x_Ninja_Stealth`, `}x_Deathbringer_Extra_Bones`, `$%_cheaper_Farming_Upgrades`, `+{_Opals`, `}x_Windwalker_Extra_Dust`, `+{%_Equinox_Bar_Fill_Rate` |
| `EquipmentTypeReq` | 3 | ragged, 8-16 | `aHelmet`, `aWeapon`, `aShirt`, `aPendant`, `aPants`, `aRing` |
| `EquiptypeGens` | 3 | ragged, 6-10 | `aHelmet`, `aShirt`, `aPants`, `aShoes`, `aPendant`, `aRing` |
| `HoleFountUPG` | 3 | 20 wide | `["Yellow_Water", "6", "85,169", "2", "10000…`, `["Currency_Booster_I", "4", "171,145", "2",…`, `["Penny_Lane", "9", "390,86", "0", "1", "1.…`, `["Nickel_and_Diming", "12", "301,161", "1",…`, `["Dubloon_Desires", "8", "229,171", "2", "1…`, `["Stackin'_Silver", "3", "326,223", "0", "1…` |
| `MTXdescriptions` | 3 | 6 wide, as `AtomCollider`, `Bribe`, `GamingUpgrade` and 6 more | `Unlock_permanent_upgrades_to_all_things_cav…`, `Use_these_time_skips_to_get_instant_progres…`, `COMINGSOON`, `COMINGSOON`, `COMINGSOON`, `COMINGSOON` |
| `StampBonusIndex` | 3 | ragged, 22-55 | `BaseDmg`, `PctDmg`, `BaseHP`, `BaseMP`, `BaseAcc`, `BaseDef` |
| `YoutubeVideos` | 3 | 3 wide, as `CardSet`, `DungeonEnhancement`, `StorageOrder` | `15_Tips_for`, `World_1!`, `https://www.youtube.com/watch?v=0V1hRjwoDn0` |
| `BuffChanger` | 2 | values, not rows | `229` |
| `Censorship` | 2 | ragged, 1-69 | `fuck`, `fck`, `shit`, `shlt`, `shat`, `sht` |
| `ClassNamesLANG` | 2 | 57 wide | `0`, `DÉBUTANT`, `COMPAGNON`, `MAESTRO`, `VIRTUOSO`, `INFINILYTE` |
| `MapType` | 2 | ragged, 9-343 | `-1`, `0`, `37`, `50`, `100`, `150` |
| `SkillInfoDesc` | 2 | 0 wide | -- |
| `fillerzz4` | 2 | 0 wide | -- |
| `fillerzz4~2` | 2 | 0 wide | -- |
| `makeClipPointVector` | 2 | values, not rows | `{}` |
| `BossAttackSequences` | 1 | 5 wide, as `BigFishBonus`, `ButtonTask`, `Card` and 5 more | `[0, 0, 2, 0, 4, 2, 0]`, `[2, 2, 4, 2, 0, 4, 2]`, `[4, 4, 2, 4, 0, 2, 4]`, `[2, 4, 7]`, `[27, 140, 52, 420, 7, 306]` |
| `BossLinks` | 1 | 4 wide, as `AnvilProduce`, `CaptainBonus`, `DreamChallenge` and 4 more | `[]`, `[]`, `[]`, `[]` |
| `ChatboxMapRandoms` | 1 | 58 wide | `IdleOn_is_out_on_Steam_and_Android,_and_you…`, `Blobulytes_LOVE_peanuts!_There's_an_extra_h…`, `The_book_on_success_was_written_by_someone_…`, `Future_updates_are_guaranteed_to_Late_2023.…`, `Idle_Skilling_is_another_Idle_Game_you_shou…`, `Remember_to_play_on_both_PC_and_Android_for…` |
| `NoReviveScreens` | 1 | values, not rows | `0` |
| `RecipeDescriptions` | 1 | values, not rows | `` |
| `areSoundsInaccessible` | 1 | values, not rows | `false` |
| `getError` | 1 | values, not rows | `0` |
| `get_allowScreenTimeout` | 1 | values, not rows | `true` |
| `get_cpuArchitecture` | 1 | values, not rows | `x86` |
| `get_internalEncoding` | 1 | values, not rows | `UTF-16` |
| `get_isSupported` | 1 | values, not rows | `false` |
| `get_numDisplays` | 1 | values, not rows | `1` |
| `get_pixelAspectRatio` | 1 | values, not rows | `1` |
| `get_platformName` | 1 | values, not rows | `HTML5` |
| `get_version` | 1 | values, not rows | `0` |
| `get_vmVersion` | 1 | values, not rows | `1.0.0` |
| `isAccessible` | 1 | values, not rows | `false` |
| `onMainThread` | 1 | values, not rows | `true` |
| `test` | 1 | values, not rows | `Test v2` |
