# Sections

Every section of 1.26, the newest build extracted, with its raw shape, the declaration that fits it (`repos/_core/section_kinds.py` says which shapes each kind accepts) and the repositories already reading it. Written by `python -m idleonwikibot library`.

| Section | Shape | Declaration | Read by |
| --- | --- | --- | --- |
| `AFKdescriptions` | `map[list[text]]` | `KeyedSection(AFKdescriptionsRow, "AFKdescriptions")` | -- |
| `AFKicons` | `map[text]` | `Value(TextsByKey, "AFKicons")` | -- |
| `AccountWideQuests` | `map[list[text]]` | `KeyedSection(AccountWideQuestsRow, "AccountWideQuests")` | AccountWideQuestRepo |
| `AchBallzBonuses` | `list[list[number]]` | `Section(AchBallzBonusesRow, "AchBallzBonuses")` | AchievementRepo |
| `AchSteam2Reg` | `list[number]` | `Value(Figures, "AchSteam2Reg")` | AchievementRepo, SteamAchievementRepo |
| `AchieveOrderingz` | `list[list[number]]` | `Section(AchieveOrderingzRow, "AchieveOrderingz")` | AchievementRepo |
| `AchieveSpacing` | `list[list[number]]` | `Section(AchieveSpacingRow, "AchieveSpacing")` | -- |
| `AdvancedOptions` | `list[text]` | `Value(Texts, "AdvancedOptions")` | -- |
| `AlchemyCoords` | `list[list[list[number]]]` | `GroupedSection(AlchemyCoordsRow, "AlchemyCoords")` | -- |
| `AlchemyDescription` | `list[list[list[text]]]` | `GroupedSection(AlchemyDescriptionRow, "AlchemyDescription")` | AlchemyBubbleRepo, AlchemyLiquidShopCostRepo, AlchemyVialRepo, TextMarkReadoutRepo |
| `AlchemyShopsLANG` | `list[list[text]]` | `Section(AlchemyShopsLANGRow, "AlchemyShopsLANG")` | -- |
| `AlchemyVialItems` | `list[text]` | `Value(Texts, "AlchemyVialItems")` | AlchemyVialRepo |
| `AlchemyVialItemsPCT` | `list[text]` | `Value(Texts, "AlchemyVialItemsPCT")` | AlchemyBubbleRepo, AlchemyVialRepo |
| `AlchemyVialQTYreq` | `list[number]` | `Value(Figures, "AlchemyVialQTYreq")` | AlchemyBubbleRepo, AlchemyVialLevelRepo, AlchemyVialRepo |
| `AnimationOffsets` | `list[list[number]]` | `Section(AnimationOffsetsRow, "AnimationOffsets")` | -- |
| `AnvilProductionInfo` | `list[list[text]]` | `Section(AnvilProductionInfoRow, "AnvilProductionInfo")` | AnvilProductionRepo |
| `AnvilRecipeHints` | `list[list[text]]` | `Section(AnvilRecipeHintsRow, "AnvilRecipeHints")` | -- |
| `ArcadeRewardPossibilities` | `list[list[list[text]]]` | `GroupedSection(ArcadeRewardPossibilitiesRow, "ArcadeRewardPossibilities")` | ArcadeRewardRepo |
| `ArcadeShopInfo` | `list[list[text]]` | `Section(ArcadeShopInfoRow, "ArcadeShopInfo")` | ArcadeBonusRepo, ArcadeLevelStepRepo |
| `ArcaneUpg` | `list[list[text]]` | `Section(ArcaneUpgRow, "ArcaneUpg")` | TesseractUpgradeRepo, TextMarkReadoutRepo |
| `ArmoryUpg` | `list[list[text]]` | `Section(ArmoryUpgRow, "ArmoryUpg")` | ArmoryUpgradeRepo, TextMarkReadoutRepo |
| `ArrowBulletFrames` | `map[text]` | `Value(TextsByKey, "ArrowBulletFrames")` | -- |
| `ArtifactInfo` | `list[list[text]]` | `Section(ArtifactInfoRow, "ArtifactInfo")` | CookingMealLevelCostRepo, SailingArtifactRepo, TextMarkReadoutRepo |
| `AtomInfo` | `list[list[text]]` | `Section(AtomInfoRow, "AtomInfo")` | AtomColliderRepo, TextMarkReadoutRepo |
| `BGselectOrder` | `list[number]` | `Value(Figures, "BGselectOrder")` | -- |
| `BoatsInHarbor` | `list[list[number]]` | `Section(BoatsInHarborRow, "BoatsInHarbor")` | -- |
| `BossAttackSequences` | `list[list[list[number]]]` | `GroupedSection(BossAttackSequencesRow, "BossAttackSequences")` | -- |
| `BossDetails` | `list[list[list[number]]]` | `GroupedSection(BossDetailsRow, "BossDetails")` | BossDetailRepo |
| `BossLinks` | `list[list[list[]]]` | `GroupedSection(BossLinksRow, "BossLinks")` | -- |
| `BribeDescriptions` | `list[list[text]]` | `Section(BribeDescriptionsRow, "BribeDescriptions")` | BribeRepo |
| `BubbaUpg` | `list[list[text]]` | `Section(BubbaUpgRow, "BubbaUpg")` | BubbaUpgradeRepo, TextMarkReadoutRepo |
| `BubbleLANG` | `list[list[list[text]]]` | `GroupedSection(BubbleLANGRow, "BubbleLANG")` | -- |
| `BuffChanger` | `map[text]` | `Value(TextsByKey, "BuffChanger")` | -- |
| `BugNestCurrentMap` | `list[number]` | `Value(Figures, "BugNestCurrentMap")` | SkillingNodeRepo |
| `BugNestInfo` | `list[list[number]]` | `Section(BugNestInfoRow, "BugNestInfo")` | -- |
| `ButtonTasks` | `list[list[text]]` | `Section(ButtonTasksRow, "ButtonTasks")` | ButtonPressRepo, ButtonTaskRepo |
| `CaptainBonuses` | `list[list[text]]` | `Section(CaptainBonusesRow, "CaptainBonuses")` | SailingCaptainBonusRepo |
| `CardBonusDesc` | `list[list[text]]` | `Section(CardBonusDescRow, "CardBonusDesc")` | -- |
| `CardSets` | `list[list[text]]` | `Section(CardSetsRow, "CardSets")` | CardSetRepo |
| `CardStuff` | `list[list[list[text]]]` | `GroupedSection(CardStuffRow, "CardStuff")` | CardRepo, DisplayNameRepo |
| `CardsHideStats` | `list[text]` | `Value(Texts, "CardsHideStats")` | -- |
| `CarryCapItemNames` | `list[list[text]]` | `Section(CarryCapItemNamesRow, "CarryCapItemNames")` | CarryCapacityRepo |
| `CauldronP2Wbonuses` | `list[list[list[text]]]` | `GroupedSection(CauldronP2WbonusesRow, "CauldronP2Wbonuses")` | -- |
| `Censorship` | `map[list[text]]` | `KeyedSection(CensorshipRow, "Censorship")` | -- |
| `CharFamInfo` | `list[list[number]]` | `Section(CharFamInfoRow, "CharFamInfo")` | -- |
| `ChatboxMapRandoms` | `list[list[text]]` | `Section(ChatboxMapRandomsRow, "ChatboxMapRandoms")` | -- |
| `ChipDesc` | `list[list[text]]` | `Section(ChipDescRow, "ChipDesc")` | LabChipRepo |
| `ClassAccountBonus` | `list[list[text]]` | `Section(ClassAccountBonusRow, "ClassAccountBonus")` | GameClassRepo |
| `ClassFamilyBonusDISPorder` | `list[number]` | `Value(Figures, "ClassFamilyBonusDISPorder")` | GameClassRepo |
| `ClassFamilyBonuses` | `list[list[text]]` | `Section(ClassFamilyBonusesRow, "ClassFamilyBonuses")` | GameClassRepo |
| `ClassNames` | `list[text]` | `Value(Texts, "ClassNames")` | GameClassRepo, NpcAppearanceFacts, TalentTreeRepo |
| `ClassNamesLANG` | `list[list[text]]` | `Section(ClassNamesLANGRow, "ClassNamesLANG")` | -- |
| `ClassPromotionChoices` | `list[list[text]]` | `Section(ClassPromotionChoicesRow, "ClassPromotionChoices")` | GameClassRepo |
| `ClassSpecializeSkills` | `list[text]` | `Value(Texts, "ClassSpecializeSkills")` | -- |
| `ClassStatTypes` | `map[list[text]]` | `KeyedSection(ClassStatTypesRow, "ClassStatTypes")` | -- |
| `CloudsMap` | `list[list[number]]` | `Section(CloudsMapRow, "CloudsMap")` | -- |
| `CogMapKeys` | `map[text]` | `Value(TextsByKey, "CogMapKeys")` | BoostCogTierRepo |
| `CogMapSurroundDisp` | `map[text]` | `Value(TextsByKey, "CogMapSurroundDisp")` | -- |
| `CogMatrices` | `list[list[list[number]]]` | `GroupedSection(CogMatricesRow, "CogMatrices")` | ConstructionCogBoostAreaRepo |
| `CoinStrings` | `list[text]` | `Value(Texts, "CoinStrings")` | -- |
| `ColosseumInfo` | `list[list[number]]` | `Section(ColosseumInfoRow, "ColosseumInfo")` | ColosseumChestRepo, ColosseumRepo |
| `ColosseumWaves` | `list[list[list[list[...]]]]` | `GroupedSection(ColosseumWavesRow, "ColosseumWaves")` | ColosseumRepo |
| `CompanionDB` | `list[list[text]]` | `Section(CompanionDBRow, "CompanionDB")` | CompanionRepo, TournamentLevelUpHistoryRepo, TournamentLevelUpRepo, TournamentRaidLineupHistoryRepo, TournamentRaidLineupRepo, TournamentRaidLootHistoryRepo, TournamentRaidLootRepo, TournamentShopHistoryRepo, TournamentShopItemRepo |
| `CompanionDefLANG` | `list[list[text]]` | `Section(CompanionDefLANGRow, "CompanionDefLANG")` | -- |
| `CompanionSetsInfo` | `list[list[]\|list[text]]` | `Section(CompanionSetsInfoRow, "CompanionSetsInfo")` | CompanionPoolRepo |
| `CompassIconz` | `map[text]` | `Value(TextsByKey, "CompassIconz")` | -- |
| `CompassUpg` | `list[list[text]]` | `Section(CompassUpgRow, "CompassUpg")` | CompassUpgradeFillRepo, CompassUpgradeRepo, TextMarkReadoutRepo |
| `CoralReef` | `list[list[text]]` | `Section(CoralReefRow, "CoralReef")` | CoralReefUpgradeRepo, TextMarkReadoutRepo |
| `CosmoUpgrades` | `list[list[list[text]]]` | `GroupedSection(CosmoUpgradesRow, "CosmoUpgrades")` | CosmoUpgradeRepo, TextMarkReadoutRepo |
| `DeathNoteMobs` | `list[list[text]]` | `Section(DeathNoteMobsRow, "DeathNoteMobs")` | DeathNoteMonsterRepo, SummoningStoneRepo |
| `DesertBossLimbs` | `map[list[number]]` | `KeyedSection(DesertBossLimbsRow, "DesertBossLimbs")` | -- |
| `DivStyle` | `list[list[text]]` | `Section(DivStyleRow, "DivStyle")` | DivinityStyleRepo |
| `DreamChallenge` | `list[list[text]]` | `Section(DreamChallengeRow, "DreamChallenge")` | EquinoxChallengeRepo |
| `DreamUpg` | `list[list[text]]` | `Section(DreamUpgRow, "DreamUpg")` | EquinoxUpgradeRepo, TextMarkReadoutRepo |
| `DropTables` | `map[list[list[text]]]` | `KeyedSection(DropTablesRow, "DropTables")` | DropTableRepo |
| `DungEnhanceINFO` | `list[list[list[text]]]` | `GroupedSection(DungEnhanceINFORow, "DungEnhanceINFO")` | DungeonEnhancementRepo |
| `DungEquipClassReq` | `list[list[text]]` | `Section(DungEquipClassReqRow, "DungEquipClassReq")` | -- |
| `DungFlurboShop` | `list[list[text]]` | `Section(DungFlurboShopRow, "DungFlurboShop")` | DungeonFlurboShopRepo |
| `DungItems` | `map[list[text]]` | `KeyedSection(DungItemsRow, "DungItems")` | DungeonItemRepo |
| `DungKEYCHAINS` | `list[list[text]]` | `Section(DungKEYCHAINSRow, "DungKEYCHAINS")` | DungeonKeychainBonusRepo |
| `DungMobs` | `map[list[number]]` | `KeyedSection(DungMobsRow, "DungMobs")` | CardDropChanceRepo, DungeonEnemyRepo |
| `DungPassiveStats` | `list[list[text]]` | `Section(DungPassiveStatsRow, "DungPassiveStats")` | DungeonPassiveRepo |
| `DungPassiveStats2` | `list[list[text]]` | `Section(DungPassiveStats2Row, "DungPassiveStats2")` | DungeonPassiveRepo |
| `DungPlatforms` | `list[list[text]]` | `Section(DungPlatformsRow, "DungPlatforms")` | DungeonRoomRepo |
| `Dungeon3Jobs` | `list[list[text]]` | `Section(Dungeon3JobsRow, "Dungeon3Jobs")` | DungeonJobRepo |
| `EmperorBon` | `list[list[text]]` | `Section(EmperorBonRow, "EmperorBon")` | EmperorBonusRepo, TextMarkReadoutRepo |
| `EquipmentBonusMISC` | `list[list[text]]` | `Section(EquipmentBonusMISCRow, "EquipmentBonusMISC")` | -- |
| `EquipmentSets` | `map[list[list[text]]]` | `KeyedSection(EquipmentSetsRow, "EquipmentSets")` | EquipmentSetMemberRepo, EquipmentSetRepo |
| `EquipmentTypeReq` | `list[list[text]]` | `Section(EquipmentTypeReqRow, "EquipmentTypeReq")` | -- |
| `EquiptypeGens` | `list[list[text]]` | `Section(EquiptypeGensRow, "EquiptypeGens")` | -- |
| `EvolvingBundles` | `list[list[text]]` | `Section(EvolvingBundlesRow, "EvolvingBundles")` | GemShopEvolvingBundleRepo |
| `ExpBarHues` | `list[number]` | `Value(Figures, "ExpBarHues")` | -- |
| `ExtraLetters4Chat` | `map[text]` | `Value(TextsByKey, "ExtraLetters4Chat")` | -- |
| `FishItemXYcoords` | `list[list[text]]` | `Section(FishItemXYcoordsRow, "FishItemXYcoords")` | -- |
| `FishPools` | `map[list[list[text]]]` | `KeyedSection(FishPoolsRow, "FishPools")` | CardDropChanceRepo, FishingPoolRepo |
| `FishToolkitInfo` | `list[list[list[text]]]` | `GroupedSection(FishToolkitInfoRow, "FishToolkitInfo")` | FishingToolkitRepo |
| `FlagReqs` | `list[number]` | `Value(Figures, "FlagReqs")` | ConstructionFlagRequirementRepo |
| `GamingBoxes` | `list[list[text]]` | `Section(GamingBoxesRow, "GamingBoxes")` | GamingBoxRepo, GamingImportRepo |
| `GamingPalette` | `list[list[text]]` | `Section(GamingPaletteRow, "GamingPalette")` | GamingPaletteRepo, TextMarkReadoutRepo |
| `GamingUpg` | `list[list[text]]` | `Section(GamingUpgRow, "GamingUpg")` | GamingSuperbitRepo, TextMarkReadoutRepo |
| `GamingUpgrades` | `list[list[text]]` | `Section(GamingUpgradesRow, "GamingUpgrades")` | GamingUpgradeRepo |
| `GemPopupBundleMessages` | `map[text]` | `Value(TextsByKey, "GemPopupBundleMessages")` | -- |
| `GemShopExtraDisplay` | `map[list[text]]` | `KeyedSection(GemShopExtraDisplayRow, "GemShopExtraDisplay")` | -- |
| `GemshopEtcLANG` | `list[list[list[text]]]` | `GroupedSection(GemshopEtcLANGRow, "GemshopEtcLANG")` | -- |
| `Genders` | `list[text]` | `Value(Texts, "Genders")` | -- |
| `GiftCodes` | `list[list[text]]` | `Section(GiftCodesRow, "GiftCodes")` | DailyGiftCodeRepo |
| `GiftsPlushies` | `list[list[text]]` | `Section(GiftsPlushiesRow, "GiftsPlushies")` | DailyGiftPlushieRepo |
| `GiftsSets` | `list[list[text]]` | `Section(GiftsSetsRow, "GiftsSets")` | DailyGiftSetRepo |
| `GodsInfo` | `list[list[text]]` | `Section(GodsInfoRow, "GodsInfo")` | DivinityGodRepo, TextMarkReadoutRepo |
| `GrassBossLimbs` | `map[list[number]]` | `KeyedSection(GrassBossLimbsRow, "GrassBossLimbs")` | -- |
| `GrimoireUpg` | `list[list[text]]` | `Section(GrimoireUpgRow, "GrimoireUpg")` | GrimoireUpgradeRepo, TextMarkReadoutRepo |
| `GuildBonuses` | `list[list[text]]` | `Section(GuildBonusesRow, "GuildBonuses")` | GuildBonusRepo, GuildBonusScreenRepo, TextMarkReadoutRepo |
| `GuildGPtasks` | `list[list[text]]` | `Section(GuildGPtasksRow, "GuildGPtasks")` | GuildTaskRepo |
| `GuildIcons` | `list[list[text]]` | `Section(GuildIconsRow, "GuildIcons")` | GuildIconRepo |
| `Hints` | `list[list[list[text]]]` | `GroupedSection(HintsRow, "Hints")` | HintRepo |
| `HoleFountUPG` | `list[list[list[text]]]` | `GroupedSection(HoleFountUPGRow, "HoleFountUPG")` | FountainUpgradeRepo |
| `HolesBuildings` | `list[list[text]]` | `Section(HolesBuildingsRow, "HolesBuildings")` | HoleBuildingRepo, TextMarkReadoutRepo |
| `HolesInfo` | `list[list[text]]` | `Section(HolesInfoRow, "HolesInfo")` | BellBonusRepo, BellMethodRepo, BolaiaStudyRepo, BraveryEnemyRepo, BraveryLineRepo, CosmoUpgradeRepo, DenAmplifierRepo, FountainUpgradeRepo, GambitBonusRepo, HarpStringRepo, HoleBuildingRepo, HoleMeasurementRepo, HoleRulesRepo, JarCollectibleRepo, JarTypeRepo, JusticeCaseRepo, MonumentRepo, MonumentRewardRepo, MonumentUnlockRepo, WellSedimentRepo |
| `IDforCardBonus` | `map[text]` | `Value(TextsByKey, "IDforCardBonus")` | CardBonusRepo |
| `IDforCardSETbonus` | `map[text]` | `Value(TextsByKey, "IDforCardSETbonus")` | CardSetBonusRepo |
| `IDforETCbonus` | `map[text]` | `Value(TextsByKey, "IDforETCbonus")` | EtcBonusRepo |
| `ImgInstCards` | `map[list[number]]` | `KeyedSection(ImgInstCardsRow, "ImgInstCards")` | -- |
| `IslandInfo` | `list[list[text]]` | `Section(IslandInfoRow, "IslandInfo")` | SailingIslandRepo |
| `IslandInfobox` | `list[list[number]]` | `Section(IslandInfoboxRow, "IslandInfobox")` | SailingIslandRepo |
| `IslandPlatformsInfo` | `list[list[text]]` | `Section(IslandPlatformsInfoRow, "IslandPlatformsInfo")` | -- |
| `ItemEquipDesc` | `map[text]` | `Value(TextsByKey, "ItemEquipDesc")` | ItemEquipNoteRepo |
| `ItemNamesLANG` | `list[list[text]]` | `Section(ItemNamesLANGRow, "ItemNamesLANG")` | -- |
| `ItemToCraftCostTYPE` | `list[list[list[list[...]]]]` | `GroupedSection(ItemToCraftCostTYPERow, "ItemToCraftCostTYPE")` | AnvilRecipeRepo |
| `ItemToCraftEXP` | `list[list[list[text]]]` | `GroupedSection(ItemToCraftEXPRow, "ItemToCraftEXP")` | AnvilRecipeRepo |
| `ItemToCraftNAME` | `list[list[text]]` | `Section(ItemToCraftNAMERow, "ItemToCraftNAME")` | AnvilRecipeRepo |
| `JadeUpg` | `list[list[text]]` | `Section(JadeUpgRow, "JadeUpg")` | JadeEmporiumUpgradeRepo |
| `JellyUPG` | `list[list[text]]` | `Section(JellyUPGRow, "JellyUPG")` | JellyUpgradeFillRepo, JellyUpgradeRepo |
| `JewelDesc` | `list[list[text]]` | `Section(JewelDescRow, "JewelDesc")` | LabJewelRepo, TextMarkReadoutRepo |
| `LabMainBonus` | `list[list[text]]` | `Section(LabMainBonusRow, "LabMainBonus")` | LabBonusRepo |
| `LabMainBonusDESC` | `list[text]` | `Value(Texts, "LabMainBonusDESC")` | BreedingArenaBonusRepo |
| `LampWishes` | `list[list[text]]` | `Section(LampWishesRow, "LampWishes")` | LampWishRepo, TextMarkReadoutRepo |
| `LangMapName` | `list[list[text]]` | `Section(LangMapNameRow, "LangMapName")` | -- |
| `LegendTalents` | `list[list[text]]` | `Section(LegendTalentsRow, "LegendTalents")` | LegendTalentFillRepo, LegendTalentRepo, TextMarkReadoutRepo |
| `MTXdescriptions` | `list[list[text]]` | `Section(MTXdescriptionsRow, "MTXdescriptions")` | -- |
| `MTXinfo` | `list[list[list[list[...]]]]` | `GroupedSection(MTXinfoRow, "MTXinfo")` | GemShopItemRepo, LimitedSpecialsHistoryRepo |
| `MainQuests` | `map[list[list[number]]]` | `KeyedSection(MainQuestsRow, "MainQuests")` | MainQuestRepo |
| `MapAFKtarget` | `list[text]` | `Value(Texts, "MapAFKtarget")` | MapRepo, MonsterMapRepo |
| `MapAFKtargetSide` | `list[list[text]]` | `Section(MapAFKtargetSideRow, "MapAFKtargetSide")` | MapSceneRepo |
| `MapDetails` | `list[list[list[number]]]` | `GroupedSection(MapDetailsRow, "MapDetails")` | MapPortalRepo, RoyalOutpostRepo |
| `MapDispName` | `list[text]` | `Value(Texts, "MapDispName")` | MapNameRepo |
| `MapMainNPC` | `list[text]` | `Value(Texts, "MapMainNPC")` | MapSceneRepo |
| `MapMulticharReq` | `map[number]` | `Value(FiguresByKey, "MapMulticharReq")` | MapCharacterLockRepo |
| `MapName` | `list[text]` | `Value(Texts, "MapName")` | MapNameRepo |
| `MapType` | `list[list[number]]` | `Section(MapTypeRow, "MapType")` | -- |
| `MarketExoticInfo` | `list[list[text]]` | `Section(MarketExoticInfoRow, "MarketExoticInfo")` | ExoticMarketUpgradeRepo, TextMarkReadoutRepo |
| `MarketInfo` | `list[list[text]]` | `Section(MarketInfoRow, "MarketInfo")` | FarmingMarketUpgradeRepo, TextMarkReadoutRepo |
| `MealINFO` | `list[list[text]]` | `Section(MealINFORow, "MealINFO")` | CookingMealRepo |
| `MineheadUPG` | `list[list[text]]` | `Section(MineheadUPGRow, "MineheadUPG")` | MineheadUpgradeFillRepo, MineheadUpgradeRepo, TextMarkReadoutRepo |
| `MinigameANItoHS` | `map[number]` | `Value(FiguresByKey, "MinigameANItoHS")` | -- |
| `MobNamesLANG` | `list[list[text]]` | `Section(MobNamesLANGRow, "MobNamesLANG")` | -- |
| `MonsterDrops` | `map[list[list[text]]]` | `KeyedSection(MonsterDropsRow, "MonsterDrops")` | MonsterDropRepo |
| `MusicTracks` | `map[list[number]]` | `KeyedSection(MusicTracksRow, "MusicTracks")` | -- |
| `NPCdialogue0` | `map[list[text]]` | `KeyedSection(NPCdialogue0Row, "NPCdialogue0")` | -- |
| `NPCdialogueChina` | `map[list[text]]` | `KeyedSection(NPCdialogueChinaRow, "NPCdialogueChina")` | -- |
| `NPCdialogueFillerLang` | `map[list[text]]` | `KeyedSection(NPCdialogueFillerLangRow, "NPCdialogueFillerLang")` | -- |
| `NPCdialogueGer` | `map[list[text]]` | `KeyedSection(NPCdialogueGerRow, "NPCdialogueGer")` | -- |
| `NPCdialogueJapan` | `map[list[text]]` | `KeyedSection(NPCdialogueJapanRow, "NPCdialogueJapan")` | -- |
| `NPCdialogueKorea` | `map[list[text]]` | `KeyedSection(NPCdialogueKoreaRow, "NPCdialogueKorea")` | -- |
| `NestActorNum` | `map[number]` | `Value(FiguresByKey, "NestActorNum")` | -- |
| `NewCharLvReq` | `list[number]` | `Value(Figures, "NewCharLvReq")` | CharacterSlotRepo |
| `NinjaInfo` | `list[list[text]]` | `Section(NinjaInfoRow, "NinjaInfo")` | BallotBonusRepo, BeanstalkFoodRepo, EmporiumUnlockFacts, EventShopHistoryRepo, EventShopUpgradeRepo, FarmingCropScientistRepo, FarmingLandRankUpgradeRepo, JadeEmporiumOrderRepo, JadeEmporiumRulesRepo, LabBonusRepo, MeritocracyBonusRepo, SneakingFloorRepo, SneakingTwinRepo, TesseractRulesRepo, TextMarkReadoutRepo, TomeBonusRepo, TomeLineRepo |
| `NinjaUpg` | `list[list[text]]` | `Section(NinjaUpgRow, "NinjaUpg")` | SneakingUpgradeRepo, TextMarkReadoutRepo |
| `NjEQ` | `map[list[text]]` | `KeyedSection(NjEQRow, "NjEQ")` | SneakingItemRepo |
| `NoReviveScreens` | `map[number]` | `Value(FiguresByKey, "NoReviveScreens")` | -- |
| `NonAFKmonsters` | `list[text]` | `Value(Texts, "NonAFKmonsters")` | -- |
| `NonAFKscreens` | `map[number]` | `Value(FiguresByKey, "NonAFKscreens")` | RoyalOutpostRepo |
| `NonDMGLinemonsterTypes` | `list[text]` | `Value(Texts, "NonDMGLinemonsterTypes")` | -- |
| `Num` | `list[text]` | `Value(Texts, "Num")` | -- |
| `NumberOfWeaponsMAP` | `map[number]` | `Value(FiguresByKey, "NumberOfWeaponsMAP")` | -- |
| `ObolRarities` | `list[text]` | `Value(Texts, "ObolRarities")` | ObolRarityRepo |
| `ObolShapes` | `list[text]` | `Value(Texts, "ObolShapes")` | ObolShapeRepo |
| `ObolXYcoords` | `list[list[list[number]]]` | `GroupedSection(ObolXYcoordsRow, "ObolXYcoords")` | ObolSlotRepo |
| `Occurrences` | `list[list[text]]` | `Section(OccurrencesRow, "Occurrences")` | OccurrenceRepo |
| `OptionsTogglesData` | `list[list[number]]` | `Section(OptionsTogglesDataRow, "OptionsTogglesData")` | -- |
| `OrbletMarket` | `list[list[text]]` | `Section(OrbletMarketRow, "OrbletMarket")` | OrbletMarketPriceRepo, OrbletMarketUpgradeRepo, TextMarkReadoutRepo |
| `OreMunch` | `list[list[list[text]]]` | `GroupedSection(OreMunchRow, "OreMunch")` | OreMunchFoodRepo |
| `Owlz` | `list[list[text]]` | `Section(OwlzRow, "Owlz")` | OrionBonusRepo, OrionFeatherRepo, OrionUpgradeRepo, PoppyBonusRepo, PoppyUpgradeRepo, TextMarkReadoutRepo |
| `PatchNotesInfo` | `list[list[text]]` | `Section(PatchNotesInfoRow, "PatchNotesInfo")` | -- |
| `PetGenes` | `list[list[text]]` | `Section(PetGenesRow, "PetGenes")` | BreedingGeneRepo |
| `PetIDtoBundle` | `map[text]` | `Value(TextsByKey, "PetIDtoBundle")` | CompanionBundleRepo |
| `PetStats` | `list[list[list[text]]]` | `GroupedSection(PetStatsRow, "PetStats")` | BreedingPetStatRepo |
| `PetUpgradeINFO` | `list[list[text]]` | `Section(PetUpgradeINFORow, "PetUpgradeINFO")` | BreedingUpgradeRepo, TextMarkReadoutRepo |
| `PlayerCapacities` | `list[list[list[text]]]` | `GroupedSection(PlayerCapacitiesRow, "PlayerCapacities")` | StorageOrderRepo |
| `PlayerInfoStatsLANG` | `list[list[text]]` | `Section(PlayerInfoStatsLANGRow, "PlayerInfoStatsLANG")` | -- |
| `PlayerSelectBG` | `list[list[text]]` | `Section(PlayerSelectBGRow, "PlayerSelectBG")` | -- |
| `PostOffUpgradeInfo` | `list[list[text]]` | `Section(PostOffUpgradeInfoRow, "PostOffUpgradeInfo")` | PostOfficeBoxCapRepo, PostOfficeBoxUpgradeRepo |
| `PostOfficePossibleOrders` | `list[list[list[list[...]]]]` | `GroupedSection(PostOfficePossibleOrdersRow, "PostOfficePossibleOrders")` | PostOfficeOrderRepo, PostOfficeRewardRepo |
| `PowerSuffixes` | `list[text]` | `Value(Texts, "PowerSuffixes")` | -- |
| `PrayerInfo` | `list[list[text]]` | `Section(PrayerInfoRow, "PrayerInfo")` | WorshipPrayerRepo |
| `QuestsToRECLAIM` | `list[text]` | `Value(Texts, "QuestsToRECLAIM")` | QuestNameRepo |
| `RANDOlist` | `list[list[text]]` | `Section(RANDOlistRow, "RANDOlist")` | CompassRulesRepo, ConstructionRulesRepo, CookingRulesRepo, DungeonRulesRepo, ForgeCardDropRepo, ItemCouponRepo, NpcHeadRepo, ObolStackRepo, RandoListRepo, RandomEventRulesRepo, RefineryRulesRepo, RefinerySaltRankRepo, SlabRulesRepo, WorshipRulesRepo |
| `RG_KillReq` | `map[number]` | `Value(FiguresByKey, "RG_KillReq")` | RoyalOutpostRepo |
| `RandoListo2` | `list[list[text]]` | `Section(RandoListo2Row, "RandoListo2")` | CookingMasteryRepo, CoveUpgradeRepo, RandoListo2Repo |
| `RandoMap` | `map[number]` | `Value(FiguresByKey, "RandoMap")` | RandomEventRewardRepo |
| `RandostuffLANG` | `list[list[text]]` | `Section(RandostuffLANGRow, "RandostuffLANG")` | -- |
| `RecipeDescriptions` | `list[text]` | `Value(Texts, "RecipeDescriptions")` | -- |
| `RefineryInfo` | `list[list[text]]` | `Section(RefineryInfoRow, "RefineryInfo")` | RefineryCostRepo |
| `RegAchieves` | `list[list[text]]` | `Section(RegAchievesRow, "RegAchieves")` | AchievementRepo, AnvilRecipeSourceRepo |
| `ResGridSquares` | `list[list[text]]` | `Section(ResGridSquaresRow, "ResGridSquares")` | ResearchGridBonusRepo, TextMarkReadoutRepo |
| `Research` | `list[list[text]]` | `Section(ResearchRow, "Research")` | ArmoryUpgradeRepo, ButtonPressRepo, ButtonTaskRepo, FarmingStickerRepo, JellyCellRepo, JellyObstructionRepo, JellyPlotRepo, JellyUpgradeRepo, MenagerieBoostRepo, MenagerieMissionRepo, MenagerieUnlockRepo, MineheadGlimboTradeRepo, MineheadOpponentRepo, MineheadRulesRepo, MineheadUpgradeFillRepo, ResearchLensFillRepo, ResearchMagnifierRepo, ResearchPostyNoteRepo, ResearchShapeRepo, RoyalStatueRepo, SushiKnowledgeBonusRepo, SushiRepo, SushiStationUpgradeRepo, TextMarkReadoutRepo, VaultMostUpgradeRepo |
| `ResourceFund` | `list[list[list[text]]]` | `GroupedSection(ResourceFundRow, "ResourceFund")` | ResourceFundInvestmentRepo |
| `ResourceFundInfo` | `list[list[text]]` | `Section(ResourceFundInfoRow, "ResourceFundInfo")` | ResourceFundBonusLineRepo, ResourceFundCostRepo |
| `RiftStuff` | `list[list[text]]` | `Section(RiftStuffRow, "RiftStuff")` | RiftBonusDetailRepo, RiftBonusRepo, RiftLevelRepo, RiftMonsterRepo, RiftTaskRepo |
| `RoyalResources` | `list[list[number]]` | `Section(RoyalResourcesRow, "RoyalResources")` | RoyalResourceRepo |
| `SSignInfoUI` | `list[list[text]]` | `Section(SSignInfoUIRow, "SSignInfoUI")` | StarSignRepo |
| `SailingMapPaths` | `list[list[list[number]]]` | `GroupedSection(SailingMapPathsRow, "SailingMapPaths")` | SailingIslandRepo |
| `SaltLicks` | `list[list[text]]` | `Section(SaltLicksRow, "SaltLicks")` | SaltLickRepo |
| `SceneNPCnodes` | `list[list[text]]` | `Section(SceneNPCnodesRow, "SceneNPCnodes")` | MapSceneRepo |
| `SceneNPCquestInfo` | `list[list[text]]` | `Section(SceneNPCquestInfoRow, "SceneNPCquestInfo")` | QuestNameRepo |
| `SceneNPCquestOrder` | `list[text]` | `Value(Texts, "SceneNPCquestOrder")` | QuestNameRepo |
| `SceneTransitions` | `list[list[list[text]]]` | `GroupedSection(SceneTransitionsRow, "SceneTransitions")` | MapSceneRepo |
| `SeedInfo` | `list[list[text]]` | `Section(SeedInfoRow, "SeedInfo")` | FarmingCropRepo, FarmingSeedRepo |
| `ShopLocations` | `list[number]` | `Value(Figures, "ShopLocations")` | VendorRepo |
| `ShopNames` | `list[list[text]]` | `Section(ShopNamesRow, "ShopNames")` | VendorRepo |
| `ShopQTY` | `list[list[text]]` | `Section(ShopQTYRow, "ShopQTY")` | VendorRepo |
| `ShrineInfo` | `list[list[text]]` | `Section(ShrineInfoRow, "ShrineInfo")` | ConstructionShrineRepo, TextMarkReadoutRepo |
| `SigilDesc` | `list[list[text]]` | `Section(SigilDescRow, "SigilDesc")` | AlchemySigilRepo |
| `SkillDescNumber1` | `list[number]` | `Value(Figures, "SkillDescNumber1")` | -- |
| `SkillDescriptions` | `list[list[text]]` | `Section(SkillDescriptionsRow, "SkillDescriptions")` | SkillRepo |
| `SkillInfoDesc` | `list[list[]]` | `Section(SkillInfoDescRow, "SkillInfoDesc")` | -- |
| `SkillLvReqSymbol` | `list[text]` | `Value(Texts, "SkillLvReqSymbol")` | -- |
| `SkillNames` | `list[text]` | `Value(Texts, "SkillNames")` | SkillRepo |
| `SkullShopDesc` | `list[list[text]]` | `Section(SkullShopDescRow, "SkullShopDesc")` | KillroySkullShopRepo |
| `SlabItemSort` | `list[text]` | `Value(Texts, "SlabItemSort")` | SlabItemOrderRepo |
| `SnowBossLimbs` | `map[list[number]]` | `KeyedSection(SnowBossLimbsRow, "SnowBossLimbs")` | -- |
| `SpecLetters` | `map[text]` | `Value(TextsByKey, "SpecLetters")` | -- |
| `SpecLetters2` | `map[text]` | `Value(TextsByKey, "SpecLetters2")` | -- |
| `SpeedNames` | `list[text]` | `Value(Texts, "SpeedNames")` | -- |
| `SpelunkChapters` | `list[list[list[text]]]` | `GroupedSection(SpelunkChaptersRow, "SpelunkChapters")` | SpelunkingChapterRepo, TextMarkReadoutRepo |
| `SpelunkRocks` | `list[list[list[text]]]` | `GroupedSection(SpelunkRocksRow, "SpelunkRocks")` | SpelunkingDiscoveryRepo |
| `SpelunkUpg` | `list[list[text]]` | `Section(SpelunkUpgRow, "SpelunkUpg")` | ArmoryUpgradeRepo, SpelunkingAmberRepo, SpelunkingUpgradeRepo, TextMarkReadoutRepo |
| `SpelunkingOverworldZones` | `map[text]` | `Value(TextsByKey, "SpelunkingOverworldZones")` | -- |
| `Spelunky` | `list[list[text]]` | `Section(SpelunkyRow, "Spelunky")` | BigFishBonusRepo, BubbaBonusRepo, BubbaCharismaRepo, BubbaFillsRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksFillRepo, ClamworksPromotionRepo, ClamworksScurgeUpgradeRepo, ClamworksUpgradeRepo, CoralKidUpgradeRepo, CoralReefFishRepo, DancingCoralUpgradeRepo, GamingPaletteTipRepo, LegendTalentRepo, SpelunkingElixirRepo, SpelunkingHaulRepo, SpelunkingRulesRepo, SpelunkingToolRepo, SpelunkingTunnelRepo, TextMarkReadoutRepo, TomeEpilogueBonusRepo |
| `StampBonusIndex` | `list[list[text]]` | `Section(StampBonusIndexRow, "StampBonusIndex")` | StampBonusIndexRepo |
| `StampDescriptions` | `list[list[text]]` | `Section(StampDescriptionsRow, "StampDescriptions")` | StampDescriptionRepo |
| `StarQuests` | `list[list[text]]` | `Section(StarQuestsRow, "StarQuests")` | StarChartConstellationRepo, TextMarkReadoutRepo |
| `StarSigns` | `list[list[text]]` | `Section(StarSignsRow, "StarSigns")` | StarSignRepo |
| `StartingHat` | `list[list[text]]` | `Section(StartingHatRow, "StartingHat")` | -- |
| `StartupImgInst` | `list[list[number]]` | `Section(StartupImgInstRow, "StartupImgInst")` | -- |
| `StatueInfo` | `list[list[text]]` | `Section(StatueInfoRow, "StatueInfo")` | StatueRepo |
| `SteamAchieves` | `list[list[number]]` | `Section(SteamAchievesRow, "SteamAchieves")` | SteamAchievementRewardRepo |
| `SummonEnemies` | `list[list[text]]` | `Section(SummonEnemiesRow, "SummonEnemies")` | SummoningBattleRepo, SummoningEndlessRoundRepo, SummoningStoneRepo, SummoningWinBonusRepo |
| `SummonUPG` | `list[list[text]]` | `Section(SummonUPGRow, "SummonUPG")` | SummoningUpgradeRepo, TextMarkReadoutRepo |
| `SummonUnits` | `list[list[text]]` | `Section(SummonUnitsRow, "SummonUnits")` | SummoningUnitRepo |
| `SushiUPG` | `list[list[text]]` | `Section(SushiUPGRow, "SushiUPG")` | SushiStationUpgradeRepo, SushiUpgradeFillsRepo, TextMarkReadoutRepo |
| `TDtraits` | `list[list[text]]` | `Section(TDtraitsRow, "TDtraits")` | WorshipTowerTraitRepo |
| `TalentDescLANG` | `list[list[list[list[...]]]]` | `GroupedSection(TalentDescLANGRow, "TalentDescLANG")` | -- |
| `TalentDescriptions` | `list[list[list[text]]]` | `GroupedSection(TalentDescriptionsRow, "TalentDescriptions")` | TalentDetailRepo, TextMarkReadoutRepo |
| `TalentEnhDisp` | `map[text]` | `Value(TextsByKey, "TalentEnhDisp")` | TalentEnhancementRepo |
| `TalentIconNames` | `list[text]` | `Value(Texts, "TalentIconNames")` | TalentDetailRepo, TalentLibraryVipRepo |
| `TalentMultiDisp` | `map[text]` | `Value(TextsByKey, "TalentMultiDisp")` | -- |
| `TalentNamesLANG` | `list[list[text]]` | `Section(TalentNamesLANGRow, "TalentNamesLANG")` | -- |
| `TalentOrder` | `list[number]` | `Value(Figures, "TalentOrder")` | TalentBookRepo, TalentLibraryVipRepo, TalentTreeRepo, WeeklyBossShopRepo |
| `TalentPow10Disp` | `map[text]` | `Value(TextsByKey, "TalentPow10Disp")` | -- |
| `TaskDescriptions` | `list[list[list[text]]]` | `GroupedSection(TaskDescriptionsRow, "TaskDescriptions")` | TaskRepo |
| `TaskShopDesc` | `list[list[list[text]]]` | `GroupedSection(TaskShopDescRow, "TaskShopDesc")` | TaskShopUpgradeRepo, TextMarkReadoutRepo |
| `TaskUnlocks` | `list[list[list[list[...]]]]` | `GroupedSection(TaskUnlocksRow, "TaskUnlocks")` | TaskUnlockRepo |
| `TerritoryINF` | `list[list[text]]` | `Section(TerritoryINFRow, "TerritoryINF")` | BreedingInfiniteTerritoryRepo |
| `TerritoryInfo` | `list[list[text]]` | `Section(TerritoryInfoRow, "TerritoryInfo")` | BreedingTerritoryFightRepo |
| `Titans` | `list[list[text]]` | `Section(TitansRow, "Titans")` | CompassTitanRepo |
| `Tome` | `list[list[text]]` | `Section(TomeRow, "Tome")` | TomeLineRepo |
| `TotalFramesPerSpriteForAnimationABC` | `map[text]` | `Value(TextsByKey, "TotalFramesPerSpriteForAnimationABC")` | -- |
| `TournyRewards` | `list[list[text]]` | `Section(TournyRewardsRow, "TournyRewards")` | -- |
| `TournyStuff` | `list[list[text]]` | `Section(TournyStuffRow, "TournyStuff")` | TournamentDivisionRepo |
| `TowerInfo` | `list[list[text]]` | `Section(TowerInfoRow, "TowerInfo")` | ConstructionBuildingRepo, DancingCoralUpgradeRepo, TextMarkReadoutRepo |
| `TraitDescriptions` | `list[text]` | `Value(Texts, "TraitDescriptions")` | DungeonTraitRepo, TextMarkReadoutRepo |
| `TrapBoxInfo` | `list[list[list[number]]]` | `GroupedSection(TrapBoxInfoRow, "TrapBoxInfo")` | TrappingTrapBoxRepo |
| `TrappingInfo` | `list[list[text]]` | `Section(TrappingInfoRow, "TrappingInfo")` | TrappingCritterRepo |
| `UnlockinRNGitems` | `list[number]` | `Value(Figures, "UnlockinRNGitems")` | DungeonItemRepo |
| `UpgradeVault` | `list[list[text]]` | `Section(UpgradeVaultRow, "UpgradeVault")` | TextMarkReadoutRepo, VaultUpgradeRepo |
| `VialsLANG` | `list[list[text]]` | `Section(VialsLANGRow, "VialsLANG")` | -- |
| `WeeklyACTION` | `list[list[text]]` | `Section(WeeklyACTIONRow, "WeeklyACTION")` | WeeklyBossActionRepo |
| `WeeklyBOSS` | `list[list[text]]` | `Section(WeeklyBOSSRow, "WeeklyBOSS")` | WeeklyBossRepo |
| `WeeklySHOP` | `list[list[list[text]]]` | `GroupedSection(WeeklySHOPRow, "WeeklySHOP")` | WeeklyBossShopRepo |
| `WeeklyTASK` | `list[list[text]]` | `Section(WeeklyTASKRow, "WeeklyTASK")` | WeeklyTaskRepo |
| `WorldServerNames` | `list[text]` | `Value(Texts, "WorldServerNames")` | -- |
| `WorshipBASEinfos` | `list[list[text]]` | `Section(WorshipBASEinfosRow, "WorshipBASEinfos")` | WorshipTotemRepo |
| `WorshipInfo` | `list[list[list[number]]]` | `GroupedSection(WorshipInfoRow, "WorshipInfo")` | WorshipWaveRepo |
| `WorshipMapType` | `map[number]` | `Value(FiguresByKey, "WorshipMapType")` | WorshipTotemRepo |
| `WorshipNODESnETC` | `list[list[list[number]]]` | `GroupedSection(WorshipNODESnETCRow, "WorshipNODESnETC")` | WorshipTrialRepo |
| `XYoffsetCape` | `map[list[number]]` | `KeyedSection(XYoffsetCapeRow, "XYoffsetCape")` | -- |
| `YoutubeVideos` | `list[list[text]]` | `Section(YoutubeVideosRow, "YoutubeVideos")` | -- |
| `ZenithMarket` | `list[list[text]]` | `Section(ZenithMarketRow, "ZenithMarket")` | TextMarkReadoutRepo, ZenithMarketUpgradeRepo |
| `_assets` | `list[map[flag\|list[text]\|nothing\|number\|text]\|map[flag\|number\|text]]` | `Section(assetsRow, "_assets")` | AssetRepo, HarpNoteRepo, OreMuncherNameRepo |
| `_behaviours` | `list[map[flag\|list[]\|list[map[...]]\|number\|text]\|map[flag\|list[map[...]]\|number\|text]]` | `Section(behavioursRow, "_behaviours")` | BehaviourRepo |
| `_customblocks` | `map[map[flag\|list[map[...]]\|number]\|map[flag\|list[number]\|number]\|map[flag\|map[text]\|number]\|map[list[]\|map[list[...]]]\|map[list[list[...]]\|list[number]\|map[list[...]\|number]\|map[number]\|map[number\|text]\|number]\|map[list[list[...]]\|list[number]\|map[map[...]]\|number]\|map[list[list[...]]\|list[number]\|number\|text]\|map[list[list[...]]\|list[text]]\|map[list[list[...]]\|number]\|map[list[map[...]]]\|map[list[map[...]]\|list[number]\|list[text]\|number]\|map[list[map[...]]\|list[number]\|number]\|map[list[map[...]]\|list[number]\|number\|text]\|map[list[map[...]]\|list[text]]\|map[list[map[...]]\|list[text]\|map[list[...]]]\|map[list[map[...]]\|list[text]\|map[list[...]\|number]\|map[map[...]\|number]\|map[number]\|number\|text]\|map[list[map[...]]\|list[text]\|number\|text]\|map[list[map[...]]\|map[list[...]\|map[...]\|number]\|map[map[...]\|number]\|number]\|map[list[map[...]]\|map[list[...]\|number]\|map[list[...]\|number\|text]\|map[number]\|map[number\|text]]\|map[list[map[...]]\|map[list[...]\|number]\|map[list[...]\|text]\|map[map[...]]\|map[number]]\|map[list[map[...]]\|map[list[...]\|number]\|number]\|map[list[map[...]]\|map[list[...]\|number\|text]\|map[number]\|number]\|map[list[map[...]]\|map[list[...]\|text]\|map[number\|text]\|text]\|map[list[map[...]]\|map[map[...]]]\|map[list[map[...]]\|map[map[...]]\|map[number\|text]]\|map[list[map[...]]\|map[number]]\|map[list[map[...]]\|map[number]\|map[number\|text]\|number]\|map[list[map[...]]\|map[number]\|nothing\|text]\|map[list[map[...]]\|map[number]\|number]\|map[list[map[...]]\|map[number\|text]\|number\|text]\|map[list[map[...]]\|map[text]]\|map[list[map[...]]\|map[text]\|number]\|map[list[map[...]]\|number]\|map[list[map[...]]\|number\|text]\|map[list[map[...]]\|text]\|map[list[number]]\|map[list[number]\|list[text]]\|map[list[number]\|list[text]\|map[map[...]]]\|map[list[number]\|map[map[...]]\|number]\|map[list[number]\|number]\|map[list[text]]\|map[list[text]\|map[list[...]]\|map[map[...]]]\|map[list[text]\|map[list[...]\|text]]\|map[list[text]\|map[map[...]]]\|map[list[text]\|map[map[...]]\|text]\|map[list[text]\|map[number\|text]\|number]\|map[list[text]\|map[text]]\|map[list[text]\|number]\|map[list[text]\|number\|text]\|map[list[text]\|text]\|map[map[]\|map[map[...]]]\|map[map[list[...]]]\|map[map[list[...]]\|map[list[...]\|number]\|map[number]\|map[number\|text]\|number]\|map[map[list[...]]\|map[list[...]\|text]]\|map[map[list[...]]\|map[map[...]]]\|map[map[list[...]]\|text]\|map[map[list[...]\|map[...]\|nothing\|number\|text]\|map[list[...]\|map[...]\|number\|text]\|map[list[...]\|number\|text]\|number\|text]\|map[map[list[...]\|map[...]\|text]]\|map[map[list[...]\|number]\|map[list[...]\|number\|text]\|map[number]]\|map[map[list[...]\|text]\|map[text]\|number]\|map[map[map[...]]]\|map[map[map[...]]\|map[text]]\|map[map[map[...]]\|number\|text]\|map[map[map[...]]\|text]\|map[map[nothing\|text]]\|map[map[nothing\|text]\|number]\|map[map[number]]\|map[map[number]\|map[number\|text]\|number]\|map[map[number]\|map[text]\|number]\|map[map[number]\|map[text]\|text]\|map[map[number]\|number]\|map[map[text]]\|map[map[text]\|number]\|map[map[text]\|number\|text]\|map[number]\|map[number\|text]\|map[text]]` | `KeyedSection(customblocksRow, "_customblocks")` | AchievementTaskFacts, AlchemyBubbleFillFacts, AlchemyBubbleRepo, AlchemyLevelUpGiftFacts, AlchemyLiquidShopCostRepo, AlchemyRulesFacts, AlchemyShopRewardFacts, AmpDebuffFacts, AnvilPointCostFacts, AnvilRecipeSourceRepo, ArcadeBonusCostRepo, ArcadeBucketDrawRepo, ArcadeGrantFacts, ArcadeLevelStepRepo, ArcadeOddsRepo, ArcaneCrystalStepFacts, ArmoryFillsFacts, AtomRulesFacts, BasicCogBodyFacts, BasicCogTierRepo, BeanstalkFoodRepo, BellActionRepo, BellMethodOddsRecordFacts, BirthdayCardRepo, BirthdayGiftDropFacts, BoostCogTierRepo, BossRulesFacts, BraveryOverflowNameFacts, BraverySwordRepo, BreedingEggRarityFacts, BreedingHeartFacts, BreedingInfiniteTerritoryRepo, BreedingUpgradeEffectFacts, BubbaFillsRepo, BubbleCapFacts, ButtonBonusFacts, ButtonPressRepo, CapeVineRulesFacts, CardDropRulesRepo, CardPackFacts, CardRollRepo, CelestialSkullCalculatorRepo, CelestialSkullRepo, ClamworksClassExpFacts, ClamworksFillRepo, ClamworksScurgeUpgradeRepo, ClamworksUpgradeRepo, ClassDropsFacts, ColosseumChestRepo, CompanionFoodFacts, CompanionLegacyOddsFacts, CompanionOddsFacts, CompanionRepo, CompassUpgradeFillRepo, ConstructionFlagSlotRepo, CookingKitchenFacts, CookingMasteryRepo, CookingMealLevelCostRepo, CookingRecipeRepo, CookingRibbonRepo, CookingSpiceRepo, CoralKidSwapFacts, CoralKidUpgradeRepo, CoralReefFillFacts, CoralRulesFacts, CostRuleRepo, CrossoverRewardFacts, DailyDigFacts, DailyGiftBoxRepo, DailyGiftCalendarFacts, DailyGiftMiscRewardRepo, DartsRingFacts, DartsStreakFacts, DartsWindFacts, DisplayNameRepo, DivinityGodRepo, DivinityOfferingCostRepo, DivinityStyleRepo, DropCountFacts, DungeonCurrencyMultiplierRepo, DungeonKillFacts, DungeonPartyDropFacts, DungeonPassiveRepo, DungeonRankFacts, EnemyRulesFacts, EquinoxBarFacts, EventBoxDropRepo, EventBoxFacts, EventMinigamePrizeFacts, EventPetHistoryRepo, EventShopHistoryRepo, EventShopLineupRepo, FarmingCropRepo, FarmingEventStickerRepo, FontGlyphRepo, ForgeCardDropRepo, ForgeUpgradeRepo, FountainBarRepo, FountainUpgradeFillRepo, FractalIslandBonusFacts, FrameRulesFacts, FriendBonusHistoryRepo, FrogCauldronStageFacts, FrogChopSummonFacts, FrogPartFacts, GallerySlotGradeFacts, GamingCrownFacts, GamingFertilizerRepo, GamingPalettePlaceRepo, GamingPaletteRuleFacts, GamingSeashellRankFacts, GamingShopUpgradeRepo, GamingSnailRankFacts, GamingSuperbitPlaceRepo, GamingUpgradeRepo, GiantMonsterChanceRepo, GodRankTermRepo, GuildBonusScreenRepo, GuildGiftboxFacts, HarpRulesRecordFacts, HatRackRulesFacts, IslandExpeditionFacts, ItemUsageRepo, ItemUseOutcomeRepo, JarCollectiblePageRepo, JellyCellRepo, JellyFeverFacts, JellyFreeSlotRepo, JellyPlotRepo, JellyRulesFacts, JellySlotPurchaseRepo, JellyUpgradeFillRepo, JewelCogTierFacts, JewelRulesFacts, JusticeEndingFacts, JusticeRuleFacts, KillTimeFacts, KillroyPrimeFacts, KillroyRoomUpgradeFacts, KillroyShopLimitRecordFacts, LabBoardFacts, LabBoardSpotRepo, LabBubbleLevelsRecordFacts, LabRotationFacts, LampWishCostFacts, LegendTalentFillRepo, LegendTalentRepo, MapExitRepo, MapRepo, MapStationRepo, MarbleDropsFacts, MasterClassTaskFacts, MaxLevelRulesFacts, MeasurementRulesFacts, MedalSeedsFacts, MegaRewardFacts, MenagerieBoostRepo, MenagerieCostGrowthFacts, MenagerieJellyPanelRepo, MenagerieJellyRepo, MenagerieLadlesFacts, MenagerieMaxLevelsFacts, MenagerieRankRepo, MenagerieUnlockRepo, MineheadOpponentFightRepo, MineheadRulesRepo, MineheadUpgradeFillRepo, MinigameUpgradeFacts, MinorLinkRepo, MonsterDropRepo, MonumentChestRepo, MonumentRewardWaveFacts, MsaBonusFacts, NametagDepositFacts, ObolRerollStepFacts, ObolRuleRepo, ObservationColourRepo, OmegaBallDropFacts, OrbletGlorificationRepo, OrbletMarketPriceRepo, OreMunchCostItemRepo, OreMuncherExpCalculatorRepo, OreMuncherExpRepo, OrganicLabelsFacts, OrionFillsFacts, OrionUpgradeRepo, OutpostCommandRankFacts, PackMuleResetsRecordFacts, PaletteEffectRepo, PetMartGemHistoryRepo, PetMartRulesRecordFacts, PolytheismRepo, PostOfficeBoxCapRepo, PostOfficeRewardRepo, PostOfficeStreakFacts, RedJellyRereadFacts, RefinerySaltRankRepo, RefineryUnlockFacts, ResearchGridFillsFacts, ResearchLensFillRepo, ResearchShapeRepo, ResourceFundTabsFacts, RiftBonusDetailRepo, RiftConstructMasteryFacts, RiftLevelRepo, RiftSkillMasteryFacts, RoyalOutpostRepo, RoyalParchmentDropsFacts, RoyalStatueRepo, RunningEventFacts, SailingArtifactRepo, SailingChestTierFacts, SailingShipFrameFacts, SailingSlotCostFacts, SceneMonsterRepo, ScenePictureRepo, SceneSpawnFacts, ScurgeKillFacts, ShimmerChallengeFacts, ShopTaskPurchaseFacts, SkillIconsFacts, SkillingNodeRepo, SneakingItemRepo, SneakingMasteryLootRepo, SneakingMasteryScalingFacts, SneakingRulesFacts, SpelunkingAutoModeRepo, SpelunkingMiscDropRepo, SpelunkingPageReadFacts, StatBonusRepo, StatueFlairRepo, SuperTalentUnlockRepo, SushiKnowledgeBonusRepo, SushiUpgradeFillsRepo, TalentBookLevelFacts, TalentCapBoosterFacts, TalentEnhancementThresholdFacts, TempestDropsFacts, TempestGearRepo, TesseractRulesRepo, TinyCogBonusFacts, TinyCogRollFacts, TomeRulesFacts, TomeTierRepo, TournamentRaidNamesRecordFacts, UpgradeCapsFacts, VaultMostFacts, VendorPriceFacts, VillagerExpRepo, WeeklyBossShopRepo, WeeklyDigitTasksFacts, WeeklyShopPickFacts, WeeklyTrophiesFacts, WellOpalCostRepo, WindwalkerRulesFacts, WorshipEnemyRepo, WorshipScreenFacts, ZenithMarketCostFacts |
| `_fonts` | `list[map[list[map[...]]\|number\|text]]` | `Section(fontsRow, "_fonts")` | FontGlyphRepo |
| `_gameattributes` | `list[map[list[]\|number\|text]\|map[list[map[...]]\|number\|text]\|map[list[number]\|number\|text]\|map[list[text]\|number\|text]\|map[number\|text]\|map[text]]` | `Section(gameattributesRow, "_gameattributes")` | GameAttributeRepo |
| `_grants` | `list[map[flag\|nothing\|number\|text]\|map[flag\|nothing\|text]]` | `Section(grantsRow, "_grants")` | ItemCodeGrantRepo |
| `_maps` | `map[list[map[list[...]\|map[...]\|nothing\|number\|text]\|map[list[...]\|map[...]\|number\|text]]\|map[]]` | `KeyedSection(mapsRow, "_maps")` | MapLayoutRepo, NpcRepo |
| `_resources` | `list[map[list[map[...]]\|number\|text]\|map[number\|text]]` | `Section(resourcesRow, "_resources")` | -- |
| `_savekeys` | `list[map[text]]` | `Section(savekeysRow, "_savekeys")` | -- |
| `_scenes` | `list[map[number\|text]]` | `Section(scenesRow, "_scenes")` | -- |
| `_server_leaderboard_history` | `map[list[map[list[...]\|number\|text]]\|map[text]]` | `KeyedSection(server_leaderboard_historyRow, "_server_leaderboard_history")` | LeaderboardHistoryRepo |
| `_server_tournament` | `map[map[flag\|list[number]\|list[text]\|number]\|text]` | `Value(Document, "_server_tournament")` | TournamentDivisionPointsRepo, TournamentLevelUpRepo, TournamentRaidLineupRepo, TournamentRaidLootRepo, TournamentShopItemRepo |
| `_server_tournament_history` | `map[list[map[list[...]\|number\|text]]]` | `KeyedSection(server_tournament_historyRow, "_server_tournament_history")` | PetMartGemHistoryRepo, TournamentLevelUpHistoryRepo, TournamentRaidLineupHistoryRepo, TournamentRaidLootHistoryRepo, TournamentSeasonRepo, TournamentShopHistoryRepo |
| `_server_vars` | `map[map[list[number]\|list[text]\|number\|text]\|text]` | `Value(Document, "_server_vars")` | DivinityOfferingCostRepo, GamingFertilizerRepo, MineheadOpponentFightRepo, ServerVarRepo |
| `_server_vars_history` | `map[list[map[map[...]\|text]]]` | `KeyedSection(server_vars_historyRow, "_server_vars_history")` | ServerVarHistoryRepo |
| `areSoundsInaccessible` | `flag` | `Value(Single, "areSoundsInaccessible")` | -- |
| `fillerzz4` | `list[list[]]` | `Section(fillerzz4Row, "fillerzz4")` | -- |
| `fillerzz4~2` | `list[list[]]` | `Section(fillerzz4~2Row, "fillerzz4~2")` | -- |
| `gemshopDescLANG` | `list[list[list[list[...]]]]` | `GroupedSection(gemshopDescLANGRow, "gemshopDescLANG")` | -- |
| `getError` | `number` | `Value(Single, "getError")` | -- |
| `get_allowScreenTimeout` | `flag` | `Value(Single, "get_allowScreenTimeout")` | -- |
| `get_cpuArchitecture` | `text` | `Value(Single, "get_cpuArchitecture")` | -- |
| `get_internalEncoding` | `text` | `Value(Single, "get_internalEncoding")` | -- |
| `get_isSupported` | `flag` | `Value(Single, "get_isSupported")` | -- |
| `get_numDisplays` | `number` | `Value(Single, "get_numDisplays")` | -- |
| `get_pixelAspectRatio` | `number` | `Value(Single, "get_pixelAspectRatio")` | -- |
| `get_platformName` | `text` | `Value(Single, "get_platformName")` | -- |
| `get_version` | `number` | `Value(Single, "get_version")` | -- |
| `get_vertices` | `list[number]` | `Value(Figures, "get_vertices")` | -- |
| `get_vmVersion` | `text` | `Value(Single, "get_vmVersion")` | -- |
| `isAccessible` | `flag` | `Value(Single, "isAccessible")` | -- |
| `makeClipPointVector` | `list[map[]]` | `Section(makeClipPointVectorRow, "makeClipPointVector")` | -- |
| `onMainThread` | `flag` | `Value(Single, "onMainThread")` | -- |
| `scripts.CustomMaps` | `map[map[number\|text]]` | `KeyedSection(scriptsCustomMapsRow, "scripts.CustomMaps")` | ActiveTalentRepo |
| `scripts.DialogueDefinitions` | `map[list[map[list[...]\|text]]]` | `KeyedSection(scriptsDialogueDefinitionsRow, "scripts.DialogueDefinitions")` | NpcRepo |
| `scripts.DialogueDefinitions2` | `map[list[map[list[...]\|text]]]` | `KeyedSection(scriptsDialogueDefinitions2Row, "scripts.DialogueDefinitions2")` | NpcRepo |
| `scripts.ItemDefinitions` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitionsRow, "scripts.ItemDefinitions")` | -- |
| `scripts.ItemDefinitions2` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitions2Row, "scripts.ItemDefinitions2")` | -- |
| `scripts.ItemDefinitions3` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitions3Row, "scripts.ItemDefinitions3")` | -- |
| `scripts.ItemDefinitions4` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitions4Row, "scripts.ItemDefinitions4")` | -- |
| `scripts.ItemDefinitions5` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitions5Row, "scripts.ItemDefinitions5")` | -- |
| `scripts.ItemDefinitions6` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `KeyedSection(scriptsItemDefinitions6Row, "scripts.ItemDefinitions6")` | -- |
| `scripts.MonsterDefinitions` | `map[map[list[number]\|number\|text]]` | `KeyedSection(scriptsMonsterDefinitionsRow, "scripts.MonsterDefinitions")` | MonsterRepo |
| `test` | `text` | `Value(Single, "test")` | -- |
