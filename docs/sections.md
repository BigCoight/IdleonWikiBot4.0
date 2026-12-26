# Sections

Every section of 1.27a, the newest build extracted, with its raw shape, the declaration that fits it (`repos/_core/section_kinds.py` says which shapes each kind accepts) and the repositories already reading it. Written by `python -m idleonwikibot library`.

| Section | Shape | Declaration | Read by |
| --- | --- | --- | --- |
| `AFKdescriptions` | `map[list[text]]` | `Section(AFKdescriptionsRow, "AFKdescriptions", keyed=True)` | -- |
| `AFKicons` | `map[text]` | `Section(TextsByKey, "AFKicons", one=True)` | -- |
| `AccountWideQuests` | `map[list[text]]` | `Section(AccountWideQuestsRow, "AccountWideQuests", keyed=True)` | AccountWideQuestRepo |
| `AchBallzBonuses` | `list[list[number]]` | `Section(AchBallzBonusesRow, "AchBallzBonuses")` | AchievementRepo |
| `AchSteam2Reg` | `list[number]` | `Section(Figures, "AchSteam2Reg", one=True)` | AchievementRepo, SteamAchievementRepo |
| `AchieveOrderingz` | `list[list[number]]` | `Section(AchieveOrderingzRow, "AchieveOrderingz")` | AchievementRepo |
| `AchieveSpacing` | `list[list[number]]` | `Section(AchieveSpacingRow, "AchieveSpacing")` | -- |
| `AdvancedOptions` | `list[text]` | `Section(Texts, "AdvancedOptions", one=True)` | -- |
| `AlchemyCoords` | `list[list[list[number]]]` | `Section(AlchemyCoordsRow, "AlchemyCoords", grouped=True)` | -- |
| `AlchemyDescription` | `list[list[list[text]]]` | `Section(AlchemyDescriptionRow, "AlchemyDescription", grouped=True)` | AlchemyBubbleRepo, AlchemyLiquidShopCostRepo, AlchemyVialRepo, TextMarkReadoutRepo |
| `AlchemyShopsLANG` | `list[list[text]]` | `Section(AlchemyShopsLANGRow, "AlchemyShopsLANG")` | -- |
| `AlchemyVialItems` | `list[text]` | `Section(Texts, "AlchemyVialItems", one=True)` | AlchemyVialRepo |
| `AlchemyVialItemsPCT` | `list[text]` | `Section(Texts, "AlchemyVialItemsPCT", one=True)` | AlchemyBubbleRepo, AlchemyVialRepo |
| `AlchemyVialQTYreq` | `list[number]` | `Section(Figures, "AlchemyVialQTYreq", one=True)` | AlchemyBubbleRepo, AlchemyVialLevelRepo, AlchemyVialRepo |
| `AnimationOffsets` | `list[list[number]]` | `Section(AnimationOffsetsRow, "AnimationOffsets")` | -- |
| `AnvilProductionInfo` | `list[list[text]]` | `Section(AnvilProductionInfoRow, "AnvilProductionInfo")` | AnvilProductionRepo |
| `AnvilRecipeHints` | `list[list[text]]` | `Section(AnvilRecipeHintsRow, "AnvilRecipeHints")` | -- |
| `ArcadeRewardPossibilities` | `list[list[list[text]]]` | `Section(ArcadeRewardPossibilitiesRow, "ArcadeRewardPossibilities", grouped=True)` | ArcadeRewardRepo |
| `ArcadeShopInfo` | `list[list[text]]` | `Section(ArcadeShopInfoRow, "ArcadeShopInfo")` | ArcadeBonusRepo |
| `ArcaneUpg` | `list[list[text]]` | `Section(ArcaneUpgRow, "ArcaneUpg")` | TesseractUpgradeRepo, TextMarkReadoutRepo |
| `ArmoryUpg` | `list[list[text]]` | `Section(ArmoryUpgRow, "ArmoryUpg")` | ArmoryUpgradeRepo, TextMarkReadoutRepo |
| `ArrowBulletFrames` | `map[text]` | `Section(TextsByKey, "ArrowBulletFrames", one=True)` | -- |
| `ArtifactInfo` | `list[list[text]]` | `Section(ArtifactInfoRow, "ArtifactInfo")` | CookingMealLevelCostRepo, SailingArtifactRepo, TextMarkReadoutRepo |
| `AtomInfo` | `list[list[text]]` | `Section(AtomInfoRow, "AtomInfo")` | AtomColliderRepo, TextMarkReadoutRepo |
| `BGselectOrder` | `list[number]` | `Section(Figures, "BGselectOrder", one=True)` | -- |
| `BoatsInHarbor` | `list[list[number]]` | `Section(BoatsInHarborRow, "BoatsInHarbor")` | -- |
| `BossAttackSequences` | `list[list[list[number]]]` | `Section(BossAttackSequencesRow, "BossAttackSequences", grouped=True)` | -- |
| `BossDetails` | `list[list[list[number]]]` | `Section(BossDetailsRow, "BossDetails", grouped=True)` | BossDetailRepo |
| `BossLinks` | `list[list[list[]]]` | `Section(BossLinksRow, "BossLinks", grouped=True)` | -- |
| `BribeDescriptions` | `list[list[text]]` | `Section(BribeDescriptionsRow, "BribeDescriptions")` | BribeRepo |
| `BubbaUpg` | `list[list[text]]` | `Section(BubbaUpgRow, "BubbaUpg")` | BubbaUpgradeRepo, TextMarkReadoutRepo |
| `BubbleLANG` | `list[list[list[text]]]` | `Section(BubbleLANGRow, "BubbleLANG", grouped=True)` | -- |
| `BuffChanger` | `map[text]` | `Section(TextsByKey, "BuffChanger", one=True)` | -- |
| `BugNestCurrentMap` | `list[number]` | `Section(Figures, "BugNestCurrentMap", one=True)` | SkillingNodeRepo |
| `BugNestInfo` | `list[list[number]]` | `Section(BugNestInfoRow, "BugNestInfo")` | -- |
| `ButtonTasks` | `list[list[text]]` | `Section(ButtonTasksRow, "ButtonTasks")` | ButtonPressRepo, ButtonTaskRepo |
| `CaptainBonuses` | `list[list[text]]` | `Section(CaptainBonusesRow, "CaptainBonuses")` | SailingCaptainBonusRepo |
| `CardBonusDesc` | `list[list[text]]` | `Section(CardBonusDescRow, "CardBonusDesc")` | -- |
| `CardSets` | `list[list[text]]` | `Section(CardSetsRow, "CardSets")` | CardSetRepo |
| `CardStuff` | `list[list[list[text]]]` | `Section(CardStuffRow, "CardStuff", grouped=True)` | CardRepo, DisplayNameRepo |
| `CardsHideStats` | `list[text]` | `Section(Texts, "CardsHideStats", one=True)` | -- |
| `CarryCapItemNames` | `list[list[text]]` | `Section(CarryCapItemNamesRow, "CarryCapItemNames")` | CarryCapacityRepo |
| `CauldronP2Wbonuses` | `list[list[list[text]]]` | `Section(CauldronP2WbonusesRow, "CauldronP2Wbonuses", grouped=True)` | -- |
| `Censorship` | `map[list[text]]` | `Section(CensorshipRow, "Censorship", keyed=True)` | -- |
| `CharFamInfo` | `list[list[number]]` | `Section(CharFamInfoRow, "CharFamInfo")` | -- |
| `ChatboxMapRandoms` | `list[list[text]]` | `Section(ChatboxMapRandomsRow, "ChatboxMapRandoms")` | -- |
| `ChipDesc` | `list[list[text]]` | `Section(ChipDescRow, "ChipDesc")` | LabChipRepo |
| `ClassAccountBonus` | `list[list[text]]` | `Section(ClassAccountBonusRow, "ClassAccountBonus")` | GameClassRepo |
| `ClassFamilyBonusDISPorder` | `list[number]` | `Section(Figures, "ClassFamilyBonusDISPorder", one=True)` | GameClassRepo |
| `ClassFamilyBonuses` | `list[list[text]]` | `Section(ClassFamilyBonusesRow, "ClassFamilyBonuses")` | GameClassRepo |
| `ClassNames` | `list[text]` | `Section(Texts, "ClassNames", one=True)` | GameClassRepo, NpcAppearanceFacts, TalentTreeRepo |
| `ClassNamesLANG` | `list[list[text]]` | `Section(ClassNamesLANGRow, "ClassNamesLANG")` | -- |
| `ClassPromotionChoices` | `list[list[text]]` | `Section(ClassPromotionChoicesRow, "ClassPromotionChoices")` | GameClassRepo |
| `ClassSpecializeSkills` | `list[text]` | `Section(Texts, "ClassSpecializeSkills", one=True)` | -- |
| `ClassStatTypes` | `map[list[text]]` | `Section(ClassStatTypesRow, "ClassStatTypes", keyed=True)` | -- |
| `CloudsMap` | `list[list[number]]` | `Section(CloudsMapRow, "CloudsMap")` | -- |
| `CogMapKeys` | `map[text]` | `Section(TextsByKey, "CogMapKeys", one=True)` | BoostCogTierRepo |
| `CogMapSurroundDisp` | `map[text]` | `Section(TextsByKey, "CogMapSurroundDisp", one=True)` | -- |
| `CogMatrices` | `list[list[list[number]]]` | `Section(CogMatricesRow, "CogMatrices", grouped=True)` | ConstructionCogBoostAreaRepo |
| `CoinStrings` | `list[text]` | `Section(Texts, "CoinStrings", one=True)` | -- |
| `ColosseumInfo` | `list[list[number]]` | `Section(ColosseumInfoRow, "ColosseumInfo")` | ColosseumChestRepo, ColosseumRepo |
| `ColosseumWaves` | `list[list[list[list[...]]]]` | `Section(ColosseumWavesRow, "ColosseumWaves", grouped=True)` | ColosseumRepo |
| `CompanionDB` | `list[list[text]]` | `Section(CompanionDBRow, "CompanionDB")` | CompanionRepo, TournamentLevelUpHistoryRepo, TournamentLevelUpRepo, TournamentRaidLineupHistoryRepo, TournamentRaidLineupRepo, TournamentRaidLootHistoryRepo, TournamentRaidLootRepo, TournamentShopHistoryRepo, TournamentShopItemRepo |
| `CompanionDefLANG` | `list[list[text]]` | `Section(CompanionDefLANGRow, "CompanionDefLANG")` | -- |
| `CompanionSetsInfo` | `list[list[]\|list[text]]` | `Section(CompanionSetsInfoRow, "CompanionSetsInfo")` | CompanionPoolRepo |
| `CompassIconz` | `map[text]` | `Section(TextsByKey, "CompassIconz", one=True)` | -- |
| `CompassUpg` | `list[list[text]]` | `Section(CompassUpgRow, "CompassUpg")` | CompassUpgradeFillRepo, CompassUpgradeRepo, TextMarkReadoutRepo |
| `CoralReef` | `list[list[text]]` | `Section(CoralReefRow, "CoralReef")` | CoralReefUpgradeRepo, TextMarkReadoutRepo |
| `CosmoUpgrades` | `list[list[list[text]]]` | `Section(CosmoUpgradesRow, "CosmoUpgrades", grouped=True)` | CosmoUpgradeRepo, TextMarkReadoutRepo |
| `DeathNoteMobs` | `list[list[text]]` | `Section(DeathNoteMobsRow, "DeathNoteMobs")` | DeathNoteMonsterRepo, SummoningStoneRepo |
| `DesertBossLimbs` | `map[list[number]]` | `Section(DesertBossLimbsRow, "DesertBossLimbs", keyed=True)` | -- |
| `DivStyle` | `list[list[text]]` | `Section(DivStyleRow, "DivStyle")` | DivinityStyleRepo |
| `DreamChallenge` | `list[list[text]]` | `Section(DreamChallengeRow, "DreamChallenge")` | EquinoxChallengeRepo |
| `DreamUpg` | `list[list[text]]` | `Section(DreamUpgRow, "DreamUpg")` | EquinoxUpgradeRepo, TextMarkReadoutRepo |
| `DropTables` | `map[list[list[text]]]` | `Section(DropTablesRow, "DropTables", keyed=True)` | DropTableRepo |
| `DungEnhanceINFO` | `list[list[list[text]]]` | `Section(DungEnhanceINFORow, "DungEnhanceINFO", grouped=True)` | DungeonEnhancementRepo |
| `DungEquipClassReq` | `list[list[text]]` | `Section(DungEquipClassReqRow, "DungEquipClassReq")` | -- |
| `DungFlurboShop` | `list[list[text]]` | `Section(DungFlurboShopRow, "DungFlurboShop")` | DungeonFlurboShopRepo |
| `DungItems` | `map[list[text]]` | `Section(DungItemsRow, "DungItems", keyed=True)` | DungeonItemRepo |
| `DungKEYCHAINS` | `list[list[text]]` | `Section(DungKEYCHAINSRow, "DungKEYCHAINS")` | DungeonKeychainBonusRepo |
| `DungMobs` | `map[list[number]]` | `Section(DungMobsRow, "DungMobs", keyed=True)` | CardDropChanceRepo, DungeonEnemyRepo |
| `DungPassiveStats` | `list[list[text]]` | `Section(DungPassiveStatsRow, "DungPassiveStats")` | DungeonPassiveRepo |
| `DungPassiveStats2` | `list[list[text]]` | `Section(DungPassiveStats2Row, "DungPassiveStats2")` | DungeonPassiveRepo |
| `DungPlatforms` | `list[list[text]]` | `Section(DungPlatformsRow, "DungPlatforms")` | DungeonRoomRepo |
| `Dungeon3Jobs` | `list[list[text]]` | `Section(Dungeon3JobsRow, "Dungeon3Jobs")` | DungeonJobRepo |
| `EmperorBon` | `list[list[text]]` | `Section(EmperorBonRow, "EmperorBon")` | EmperorBonusRepo, TextMarkReadoutRepo |
| `EquipmentBonusMISC` | `list[list[text]]` | `Section(EquipmentBonusMISCRow, "EquipmentBonusMISC")` | -- |
| `EquipmentSets` | `map[list[list[text]]]` | `Section(EquipmentSetsRow, "EquipmentSets", keyed=True)` | EquipmentSetMemberRepo, EquipmentSetRepo |
| `EquipmentTypeReq` | `list[list[text]]` | `Section(EquipmentTypeReqRow, "EquipmentTypeReq")` | EquipSlotRepo |
| `EquiptypeGens` | `list[list[text]]` | `Section(EquiptypeGensRow, "EquiptypeGens")` | -- |
| `EvolvingBundles` | `list[list[text]]` | `Section(EvolvingBundlesRow, "EvolvingBundles")` | GemShopEvolvingBundleRepo |
| `ExpBarHues` | `list[number]` | `Section(Figures, "ExpBarHues", one=True)` | -- |
| `ExtraLetters4Chat` | `map[text]` | `Section(TextsByKey, "ExtraLetters4Chat", one=True)` | -- |
| `FishItemXYcoords` | `list[list[text]]` | `Section(FishItemXYcoordsRow, "FishItemXYcoords")` | -- |
| `FishPools` | `map[list[list[text]]]` | `Section(FishPoolsRow, "FishPools", keyed=True)` | CardDropChanceRepo, FishingPoolRepo |
| `FishToolkitInfo` | `list[list[list[text]]]` | `Section(FishToolkitInfoRow, "FishToolkitInfo", grouped=True)` | FishingToolkitRepo |
| `FlagReqs` | `list[number]` | `Section(Figures, "FlagReqs", one=True)` | ConstructionFlagRequirementRepo |
| `GamingBoxes` | `list[list[text]]` | `Section(GamingBoxesRow, "GamingBoxes")` | GamingBoxRepo, GamingImportRepo |
| `GamingPalette` | `list[list[text]]` | `Section(GamingPaletteRow, "GamingPalette")` | GamingPaletteRepo, TextMarkReadoutRepo |
| `GamingUpg` | `list[list[text]]` | `Section(GamingUpgRow, "GamingUpg")` | GamingSuperbitRepo, TextMarkReadoutRepo |
| `GamingUpgrades` | `list[list[text]]` | `Section(GamingUpgradesRow, "GamingUpgrades")` | GamingUpgradeRepo |
| `GemPopupBundleMessages` | `map[text]` | `Section(TextsByKey, "GemPopupBundleMessages", one=True)` | -- |
| `GemShopExtraDisplay` | `map[list[text]]` | `Section(GemShopExtraDisplayRow, "GemShopExtraDisplay", keyed=True)` | -- |
| `GemshopEtcLANG` | `list[list[list[text]]]` | `Section(GemshopEtcLANGRow, "GemshopEtcLANG", grouped=True)` | -- |
| `Genders` | `list[text]` | `Section(Texts, "Genders", one=True)` | -- |
| `GiftCodes` | `list[list[text]]` | `Section(GiftCodesRow, "GiftCodes")` | DailyGiftCodeHistoryRepo, DailyGiftCodeRepo |
| `GiftsPlushies` | `list[list[text]]` | `Section(GiftsPlushiesRow, "GiftsPlushies")` | DailyGiftPlushieRepo |
| `GiftsSets` | `list[list[text]]` | `Section(GiftsSetsRow, "GiftsSets")` | DailyGiftSetRepo |
| `GodsInfo` | `list[list[text]]` | `Section(GodsInfoRow, "GodsInfo")` | DivinityGodRepo, TextMarkReadoutRepo |
| `GrassBossLimbs` | `map[list[number]]` | `Section(GrassBossLimbsRow, "GrassBossLimbs", keyed=True)` | -- |
| `GrimoireUpg` | `list[list[text]]` | `Section(GrimoireUpgRow, "GrimoireUpg")` | GrimoireUpgradeRepo, TextMarkReadoutRepo |
| `GuildBonuses` | `list[list[text]]` | `Section(GuildBonusesRow, "GuildBonuses")` | GuildBonusRepo, GuildBonusScreenRepo, TextMarkReadoutRepo |
| `GuildGPtasks` | `list[list[text]]` | `Section(GuildGPtasksRow, "GuildGPtasks")` | GuildTaskRepo |
| `GuildIcons` | `list[list[text]]` | `Section(GuildIconsRow, "GuildIcons")` | GuildIconRepo |
| `Hints` | `list[list[list[text]]]` | `Section(HintsRow, "Hints", grouped=True)` | HintRepo |
| `HoleFountUPG` | `list[list[list[text]]]` | `Section(HoleFountUPGRow, "HoleFountUPG", grouped=True)` | FountainUpgradeRepo |
| `HolesBuildings` | `list[list[text]]` | `Section(HolesBuildingsRow, "HolesBuildings")` | HoleBuildingRepo, TextMarkReadoutRepo |
| `HolesInfo` | `list[list[text]]` | `Section(HolesInfoRow, "HolesInfo")` | BellBonusRepo, BellMethodRepo, BolaiaStudyRepo, BraveryEnemyRepo, BraveryScriptRepo, CosmoUpgradeRepo, DenAmplifierRepo, GambitBonusRepo, HarpStringRepo, HoleMeasurementRepo, HoleRulesRepo, JarCollectibleRepo, JarTypeRepo, JusticeCaseRepo, JusticeSpeakerRepo, LayeredCavernRepo, MeasurementStatRepo, MonumentRepo, MonumentRewardRepo, MonumentUnlockRepo, SchematicSlotRepo, VillagerRepo, WellSedimentRepo |
| `IDforCardBonus` | `map[text]` | `Section(TextsByKey, "IDforCardBonus", one=True)` | CardBonusRepo |
| `IDforCardSETbonus` | `map[text]` | `Section(TextsByKey, "IDforCardSETbonus", one=True)` | CardSetBonusRepo |
| `IDforETCbonus` | `map[text]` | `Section(TextsByKey, "IDforETCbonus", one=True)` | EtcBonusRepo |
| `ImgInstCards` | `map[list[number]]` | `Section(ImgInstCardsRow, "ImgInstCards", keyed=True)` | -- |
| `IslandInfo` | `list[list[text]]` | `Section(IslandInfoRow, "IslandInfo")` | SailingIslandRepo |
| `IslandInfobox` | `list[list[number]]` | `Section(IslandInfoboxRow, "IslandInfobox")` | SailingIslandRepo |
| `IslandPlatformsInfo` | `list[list[text]]` | `Section(IslandPlatformsInfoRow, "IslandPlatformsInfo")` | -- |
| `ItemEquipDesc` | `map[text]` | `Section(TextsByKey, "ItemEquipDesc", one=True)` | ItemEquipNoteRepo |
| `ItemNamesLANG` | `list[list[text]]` | `Section(ItemNamesLANGRow, "ItemNamesLANG")` | -- |
| `ItemToCraftCostTYPE` | `list[list[list[list[...]]]]` | `Section(ItemToCraftCostTYPERow, "ItemToCraftCostTYPE", grouped=True)` | AnvilRecipeRepo |
| `ItemToCraftEXP` | `list[list[list[text]]]` | `Section(ItemToCraftEXPRow, "ItemToCraftEXP", grouped=True)` | AnvilRecipeRepo |
| `ItemToCraftNAME` | `list[list[text]]` | `Section(ItemToCraftNAMERow, "ItemToCraftNAME")` | AnvilRecipeRepo |
| `JadeUpg` | `list[list[text]]` | `Section(JadeUpgRow, "JadeUpg")` | JadeEmporiumUpgradeRepo |
| `JellyUPG` | `list[list[text]]` | `Section(JellyUPGRow, "JellyUPG")` | JellyUpgradeFillRepo, JellyUpgradeRepo |
| `JewelDesc` | `list[list[text]]` | `Section(JewelDescRow, "JewelDesc")` | LabJewelRepo, TextMarkReadoutRepo |
| `LabMainBonus` | `list[list[text]]` | `Section(LabMainBonusRow, "LabMainBonus")` | LabBonusRepo |
| `LabMainBonusDESC` | `list[text]` | `Section(Texts, "LabMainBonusDESC", one=True)` | BreedingArenaBonusRepo |
| `LampWishes` | `list[list[text]]` | `Section(LampWishesRow, "LampWishes")` | LampWishRepo, TextMarkReadoutRepo |
| `LangMapName` | `list[list[text]]` | `Section(LangMapNameRow, "LangMapName")` | -- |
| `LegendTalents` | `list[list[text]]` | `Section(LegendTalentsRow, "LegendTalents")` | LegendTalentFillRepo, LegendTalentRepo, TextMarkReadoutRepo |
| `MTXdescriptions` | `list[list[text]]` | `Section(MTXdescriptionsRow, "MTXdescriptions")` | -- |
| `MTXinfo` | `list[list[list[list[...]]]]` | `Section(MTXinfoRow, "MTXinfo", grouped=True)` | GemShopItemRepo, LimitedSpecialsHistoryRepo |
| `MainQuests` | `map[list[list[number]]]` | `Section(MainQuestsRow, "MainQuests", keyed=True)` | MainQuestRepo |
| `MapAFKtarget` | `list[text]` | `Section(Texts, "MapAFKtarget", one=True)` | MapRepo, MonsterMapRepo |
| `MapAFKtargetSide` | `list[list[text]]` | `Section(MapAFKtargetSideRow, "MapAFKtargetSide")` | MapSceneRepo |
| `MapDetails` | `list[list[list[number]]]` | `Section(MapDetailsRow, "MapDetails", grouped=True)` | MapPortalRepo, RoyalOutpostRepo |
| `MapDispName` | `list[text]` | `Section(Texts, "MapDispName", one=True)` | MapNameRepo |
| `MapMainNPC` | `list[text]` | `Section(Texts, "MapMainNPC", one=True)` | MapSceneRepo |
| `MapMulticharReq` | `map[number]` | `Section(FiguresByKey, "MapMulticharReq", one=True)` | MapCharacterLockRepo |
| `MapName` | `list[text]` | `Section(Texts, "MapName", one=True)` | MapNameRepo |
| `MapType` | `list[list[number]]` | `Section(MapTypeRow, "MapType")` | -- |
| `MarketExoticInfo` | `list[list[text]]` | `Section(MarketExoticInfoRow, "MarketExoticInfo")` | ExoticMarketUpgradeRepo, TextMarkReadoutRepo |
| `MarketInfo` | `list[list[text]]` | `Section(MarketInfoRow, "MarketInfo")` | FarmingMarketUpgradeRepo, TextMarkReadoutRepo |
| `MealINFO` | `list[list[text]]` | `Section(MealINFORow, "MealINFO")` | CookingMealRepo |
| `MineheadUPG` | `list[list[text]]` | `Section(MineheadUPGRow, "MineheadUPG")` | MineheadUpgradeFillRepo, MineheadUpgradeRepo, TextMarkReadoutRepo |
| `MinigameANItoHS` | `map[number]` | `Section(FiguresByKey, "MinigameANItoHS", one=True)` | -- |
| `MobNamesLANG` | `list[list[text]]` | `Section(MobNamesLANGRow, "MobNamesLANG")` | -- |
| `MonsterDrops` | `map[list[list[text]]]` | `Section(MonsterDropsRow, "MonsterDrops", keyed=True)` | MonsterDropRepo |
| `MusicTracks` | `map[list[number]]` | `Section(MusicTracksRow, "MusicTracks", keyed=True)` | -- |
| `NPCdialogue0` | `map[list[text]]` | `Section(NPCdialogue0Row, "NPCdialogue0", keyed=True)` | -- |
| `NPCdialogueChina` | `map[list[text]]` | `Section(NPCdialogueChinaRow, "NPCdialogueChina", keyed=True)` | -- |
| `NPCdialogueFillerLang` | `map[list[text]]` | `Section(NPCdialogueFillerLangRow, "NPCdialogueFillerLang", keyed=True)` | -- |
| `NPCdialogueGer` | `map[list[text]]` | `Section(NPCdialogueGerRow, "NPCdialogueGer", keyed=True)` | -- |
| `NPCdialogueJapan` | `map[list[text]]` | `Section(NPCdialogueJapanRow, "NPCdialogueJapan", keyed=True)` | -- |
| `NPCdialogueKorea` | `map[list[text]]` | `Section(NPCdialogueKoreaRow, "NPCdialogueKorea", keyed=True)` | -- |
| `NestActorNum` | `map[number]` | `Section(FiguresByKey, "NestActorNum", one=True)` | -- |
| `NewCharLvReq` | `list[number]` | `Section(Figures, "NewCharLvReq", one=True)` | CharacterSlotRepo |
| `NinjaInfo` | `list[list[text]]` | `Section(NinjaInfoRow, "NinjaInfo")` | BallotBonusRepo, BeanstalkFoodRepo, EmporiumUnlockFacts, EventShopHistoryRepo, EventShopUpgradeRepo, FarmingCropScientistRepo, FarmingLandRankUpgradeRepo, JadeEmporiumOrderRepo, JadeEmporiumRulesRepo, LabBonusRepo, MeritocracyBonusRepo, SneakingFloorRepo, SneakingTwinRepo, TesseractRulesRepo, TextMarkReadoutRepo, TomeBonusRepo, TomeLineRepo |
| `NinjaUpg` | `list[list[text]]` | `Section(NinjaUpgRow, "NinjaUpg")` | SneakingUpgradeRepo, TextMarkReadoutRepo |
| `NjEQ` | `map[list[text]]` | `Section(NjEQRow, "NjEQ", keyed=True)` | SneakingItemRepo |
| `NoReviveScreens` | `map[number]` | `Section(FiguresByKey, "NoReviveScreens", one=True)` | -- |
| `NonAFKmonsters` | `list[text]` | `Section(Texts, "NonAFKmonsters", one=True)` | -- |
| `NonAFKscreens` | `map[number]` | `Section(FiguresByKey, "NonAFKscreens", one=True)` | RoyalOutpostRepo |
| `NonDMGLinemonsterTypes` | `list[text]` | `Section(Texts, "NonDMGLinemonsterTypes", one=True)` | -- |
| `Num` | `list[text]` | `Section(Texts, "Num", one=True)` | -- |
| `NumberOfWeaponsMAP` | `map[number]` | `Section(FiguresByKey, "NumberOfWeaponsMAP", one=True)` | WeaponTypeFrameRepo |
| `ObolRarities` | `list[text]` | `Section(Texts, "ObolRarities", one=True)` | ObolRarityRepo |
| `ObolShapes` | `list[text]` | `Section(Texts, "ObolShapes", one=True)` | ObolShapeRepo |
| `ObolXYcoords` | `list[list[list[number]]]` | `Section(ObolXYcoordsRow, "ObolXYcoords", grouped=True)` | ObolSlotRepo |
| `Occurrences` | `list[list[text]]` | `Section(OccurrencesRow, "Occurrences")` | OccurrenceRepo |
| `OptionsTogglesData` | `list[list[number]]` | `Section(OptionsTogglesDataRow, "OptionsTogglesData")` | -- |
| `OrbletMarket` | `list[list[text]]` | `Section(OrbletMarketRow, "OrbletMarket")` | OrbletMarketPriceRepo, OrbletMarketUpgradeRepo, TextMarkReadoutRepo |
| `OreMunch` | `list[list[list[text]]]` | `Section(OreMunchRow, "OreMunch", grouped=True)` | OreMunchFoodRepo |
| `Owlz` | `list[list[text]]` | `Section(OwlzRow, "Owlz")` | OrionBonusRepo, OrionFeatherRepo, OrionUpgradeRepo, PoppyBonusRepo, PoppyUpgradeRepo, TextMarkReadoutRepo |
| `PatchNotesInfo` | `list[list[text]]` | `Section(PatchNotesInfoRow, "PatchNotesInfo")` | -- |
| `PetGenes` | `list[list[text]]` | `Section(PetGenesRow, "PetGenes")` | BreedingGeneRepo |
| `PetIDtoBundle` | `map[text]` | `Section(TextsByKey, "PetIDtoBundle", one=True)` | CompanionBundleRepo |
| `PetStats` | `list[list[list[text]]]` | `Section(PetStatsRow, "PetStats", grouped=True)` | BreedingPetStatRepo |
| `PetUpgradeINFO` | `list[list[text]]` | `Section(PetUpgradeINFORow, "PetUpgradeINFO")` | BreedingUpgradeRepo, TextMarkReadoutRepo |
| `PlayerCapacities` | `list[list[list[text]]]` | `Section(PlayerCapacitiesRow, "PlayerCapacities", grouped=True)` | StorageOrderRepo |
| `PlayerInfoStatsLANG` | `list[list[text]]` | `Section(PlayerInfoStatsLANGRow, "PlayerInfoStatsLANG")` | -- |
| `PlayerSelectBG` | `list[list[text]]` | `Section(PlayerSelectBGRow, "PlayerSelectBG")` | -- |
| `PostOffUpgradeInfo` | `list[list[text]]` | `Section(PostOffUpgradeInfoRow, "PostOffUpgradeInfo")` | PostOfficeBoxCapRepo, PostOfficeBoxUpgradeRepo |
| `PostOfficePossibleOrders` | `list[list[list[list[...]]]]` | `Section(PostOfficePossibleOrdersRow, "PostOfficePossibleOrders", grouped=True)` | PostOfficeOrderRepo, PostOfficeRewardRepo |
| `PowerSuffixes` | `list[text]` | `Section(Texts, "PowerSuffixes", one=True)` | EquipSlotRepo, WornItemRepo |
| `PrayerInfo` | `list[list[text]]` | `Section(PrayerInfoRow, "PrayerInfo")` | WorshipPrayerRepo |
| `QuestsToRECLAIM` | `list[text]` | `Section(Texts, "QuestsToRECLAIM", one=True)` | QuestNameRepo |
| `RANDOlist` | `list[list[text]]` | `Section(RANDOlistRow, "RANDOlist")` | CompassRulesRepo, ConstructionRulesRepo, CookingRulesRepo, DungeonRulesRepo, ForgeCardDropRepo, ItemCouponRepo, NpcHeadRepo, ObolStackRepo, RandoListRepo, RandomEventRulesRepo, RefineryRulesRepo, RefinerySaltRankRepo, SlabRulesRepo, WorshipRulesRepo |
| `RG_KillReq` | `map[number]` | `Section(FiguresByKey, "RG_KillReq", one=True)` | RoyalOutpostRepo |
| `RandoListo2` | `list[list[text]]` | `Section(RandoListo2Row, "RandoListo2")` | CookingMasteryRepo, CoveUpgradeRepo, RandoListo2Repo |
| `RandoMap` | `map[number]` | `Section(FiguresByKey, "RandoMap", one=True)` | RandomEventRewardRepo |
| `RandostuffLANG` | `list[list[text]]` | `Section(RandostuffLANGRow, "RandostuffLANG")` | -- |
| `RecipeDescriptions` | `list[text]` | `Section(Texts, "RecipeDescriptions", one=True)` | -- |
| `RefineryInfo` | `list[list[text]]` | `Section(RefineryInfoRow, "RefineryInfo")` | RefineryCostRepo |
| `RegAchieves` | `list[list[text]]` | `Section(RegAchievesRow, "RegAchieves")` | AchievementRepo, AnvilRecipeSourceRepo |
| `ResGridSquares` | `list[list[text]]` | `Section(ResGridSquaresRow, "ResGridSquares")` | ResearchGridBonusRepo, TextMarkReadoutRepo |
| `Research` | `list[list[text]]` | `Section(ResearchRow, "Research")` | ArmoryUpgradeRepo, ButtonPressRepo, ButtonTaskRepo, DoublableUpgradesRepo, FarmingStickerRepo, JellyCellRepo, JellyObstructionRepo, JellyPlotRepo, JellyUpgradeRepo, MenagerieBoostRepo, MenagerieMissionRepo, MenagerieUnlockRepo, MineheadGlimboTradeRepo, MineheadOpponentRepo, MineheadRulesRepo, MineheadUpgradeFillRepo, ResearchLensFillRepo, ResearchMagnifierRepo, ResearchPostyNoteRepo, ResearchShapeRepo, RoyalStatueRepo, SushiKnowledgeBonusRepo, SushiRepo, SushiStationUpgradeRepo, TextMarkReadoutRepo, VaultMostUpgradeRepo |
| `ResourceFund` | `list[list[list[text]]]` | `Section(ResourceFundRow, "ResourceFund", grouped=True)` | ResourceFundInvestmentRepo |
| `ResourceFundInfo` | `list[list[text]]` | `Section(ResourceFundInfoRow, "ResourceFundInfo")` | ResourceFundBonusLineRepo, ResourceFundCostRepo |
| `RiftStuff` | `list[list[text]]` | `Section(RiftStuffRow, "RiftStuff")` | RiftBonusDetailRepo, RiftBonusRepo, RiftLevelRepo, RiftMonsterRepo, RiftTaskRepo |
| `RoyalResources` | `list[list[number]]` | `Section(RoyalResourcesRow, "RoyalResources")` | RoyalResourceRepo |
| `SSignInfoUI` | `list[list[text]]` | `Section(SSignInfoUIRow, "SSignInfoUI")` | StarSignRepo |
| `SailingMapPaths` | `list[list[list[number]]]` | `Section(SailingMapPathsRow, "SailingMapPaths", grouped=True)` | SailingIslandRepo |
| `SaltLicks` | `list[list[text]]` | `Section(SaltLicksRow, "SaltLicks")` | SaltLickRepo |
| `SceneNPCnodes` | `list[list[text]]` | `Section(SceneNPCnodesRow, "SceneNPCnodes")` | MapSceneRepo |
| `SceneNPCquestInfo` | `list[list[text]]` | `Section(SceneNPCquestInfoRow, "SceneNPCquestInfo")` | QuestNameRepo |
| `SceneNPCquestOrder` | `list[text]` | `Section(Texts, "SceneNPCquestOrder", one=True)` | QuestNameRepo |
| `SceneTransitions` | `list[list[list[text]]]` | `Section(SceneTransitionsRow, "SceneTransitions", grouped=True)` | MapSceneRepo |
| `SeedInfo` | `list[list[text]]` | `Section(SeedInfoRow, "SeedInfo")` | FarmingCropRepo, FarmingSeedRepo |
| `ShopLocations` | `list[number]` | `Section(Figures, "ShopLocations", one=True)` | VendorRepo |
| `ShopNames` | `list[list[text]]` | `Section(ShopNamesRow, "ShopNames")` | VendorRepo |
| `ShopQTY` | `list[list[text]]` | `Section(ShopQTYRow, "ShopQTY")` | VendorRepo |
| `ShrineInfo` | `list[list[text]]` | `Section(ShrineInfoRow, "ShrineInfo")` | ConstructionShrineRepo, TextMarkReadoutRepo |
| `SigilDesc` | `list[list[text]]` | `Section(SigilDescRow, "SigilDesc")` | AlchemySigilRepo |
| `SkillDescNumber1` | `list[number]` | `Section(Figures, "SkillDescNumber1", one=True)` | -- |
| `SkillDescriptions` | `list[list[text]]` | `Section(SkillDescriptionsRow, "SkillDescriptions")` | SkillRepo |
| `SkillInfoDesc` | `list[list[]]` | `Section(SkillInfoDescRow, "SkillInfoDesc")` | -- |
| `SkillLvReqSymbol` | `list[text]` | `Section(Texts, "SkillLvReqSymbol", one=True)` | -- |
| `SkillNames` | `list[text]` | `Section(Texts, "SkillNames", one=True)` | SkillRepo |
| `SkullShopDesc` | `list[list[text]]` | `Section(SkullShopDescRow, "SkullShopDesc")` | KillroySkullShopRepo |
| `SlabItemSort` | `list[text]` | `Section(Texts, "SlabItemSort", one=True)` | SlabItemOrderRepo |
| `SnowBossLimbs` | `map[list[number]]` | `Section(SnowBossLimbsRow, "SnowBossLimbs", keyed=True)` | -- |
| `SpecLetters` | `map[text]` | `Section(TextsByKey, "SpecLetters", one=True)` | -- |
| `SpecLetters2` | `map[text]` | `Section(TextsByKey, "SpecLetters2", one=True)` | -- |
| `SpeedNames` | `list[text]` | `Section(Texts, "SpeedNames", one=True)` | -- |
| `SpelunkChapters` | `list[list[list[text]]]` | `Section(SpelunkChaptersRow, "SpelunkChapters", grouped=True)` | SpelunkingChapterRepo, TextMarkReadoutRepo |
| `SpelunkRocks` | `list[list[list[text]]]` | `Section(SpelunkRocksRow, "SpelunkRocks", grouped=True)` | SpelunkingDiscoveryRepo |
| `SpelunkUpg` | `list[list[text]]` | `Section(SpelunkUpgRow, "SpelunkUpg")` | ArmoryUpgradeRepo, SpelunkingAmberRepo, SpelunkingUpgradeRepo, TextMarkReadoutRepo |
| `SpelunkingOverworldZones` | `map[text]` | `Section(TextsByKey, "SpelunkingOverworldZones", one=True)` | -- |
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
| `TalentDescLANG` | `list[list[list[list[...]]]]` | `Section(TalentDescLANGRow, "TalentDescLANG", grouped=True)` | -- |
| `TalentDescriptions` | `list[list[list[text]]]` | `Section(TalentDescriptionsRow, "TalentDescriptions", grouped=True)` | TalentDetailRepo, TextMarkReadoutRepo |
| `TalentEnhDisp` | `map[text]` | `Section(TextsByKey, "TalentEnhDisp", one=True)` | TalentEnhancementRepo |
| `TalentIconNames` | `list[text]` | `Section(Texts, "TalentIconNames", one=True)` | TalentDetailRepo, TalentLibraryVipRepo |
| `TalentMultiDisp` | `map[text]` | `Section(TextsByKey, "TalentMultiDisp", one=True)` | -- |
| `TalentNamesLANG` | `list[list[text]]` | `Section(TalentNamesLANGRow, "TalentNamesLANG")` | -- |
| `TalentOrder` | `list[number]` | `Section(Figures, "TalentOrder", one=True)` | TalentBookRepo, TalentLibraryVipRepo, TalentTreeRepo, WeeklyBossShopRepo |
| `TalentPow10Disp` | `map[text]` | `Section(TextsByKey, "TalentPow10Disp", one=True)` | -- |
| `TaskDescriptions` | `list[list[list[text]]]` | `Section(TaskDescriptionsRow, "TaskDescriptions", grouped=True)` | TaskRepo |
| `TaskShopDesc` | `list[list[list[text]]]` | `Section(TaskShopDescRow, "TaskShopDesc", grouped=True)` | TaskShopUpgradeRepo, TextMarkReadoutRepo |
| `TaskUnlocks` | `list[list[list[list[...]]]]` | `Section(TaskUnlocksRow, "TaskUnlocks", grouped=True)` | TaskUnlockRepo |
| `TerritoryINF` | `list[list[text]]` | `Section(TerritoryINFRow, "TerritoryINF")` | BreedingInfiniteTerritoryRepo |
| `TerritoryInfo` | `list[list[text]]` | `Section(TerritoryInfoRow, "TerritoryInfo")` | BreedingTerritoryFightRepo |
| `Titans` | `list[list[text]]` | `Section(TitansRow, "Titans")` | CompassTitanRepo |
| `Tome` | `list[list[text]]` | `Section(TomeRow, "Tome")` | TomeLineRepo |
| `TotalFramesPerSpriteForAnimationABC` | `map[text]` | `Section(TextsByKey, "TotalFramesPerSpriteForAnimationABC", one=True)` | AttackFramesRepo |
| `TournyRewards` | `list[list[text]]` | `Section(TournyRewardsRow, "TournyRewards")` | -- |
| `TournyStuff` | `list[list[text]]` | `Section(TournyStuffRow, "TournyStuff")` | TournamentDivisionRepo |
| `TowerInfo` | `list[list[text]]` | `Section(TowerInfoRow, "TowerInfo")` | ConstructionBuildingRepo, DancingCoralUpgradeRepo, TextMarkReadoutRepo |
| `TraitDescriptions` | `list[text]` | `Section(Texts, "TraitDescriptions", one=True)` | DungeonTraitRepo, TextMarkReadoutRepo |
| `TrapBoxInfo` | `list[list[list[number]]]` | `Section(TrapBoxInfoRow, "TrapBoxInfo", grouped=True)` | TrappingTrapBoxRepo |
| `TrappingInfo` | `list[list[text]]` | `Section(TrappingInfoRow, "TrappingInfo")` | TrappingCritterRepo |
| `UnlockinRNGitems` | `list[number]` | `Section(Figures, "UnlockinRNGitems", one=True)` | DungeonItemRepo |
| `UpgradeVault` | `list[list[text]]` | `Section(UpgradeVaultRow, "UpgradeVault")` | TextMarkReadoutRepo, VaultUpgradeRepo |
| `VialsLANG` | `list[list[text]]` | `Section(VialsLANGRow, "VialsLANG")` | -- |
| `WeeklyACTION` | `list[list[text]]` | `Section(WeeklyACTIONRow, "WeeklyACTION")` | WeeklyBossActionRepo |
| `WeeklyBOSS` | `list[list[text]]` | `Section(WeeklyBOSSRow, "WeeklyBOSS")` | WeeklyBossRepo |
| `WeeklySHOP` | `list[list[list[text]]]` | `Section(WeeklySHOPRow, "WeeklySHOP", grouped=True)` | WeeklyBossShopRepo |
| `WeeklyTASK` | `list[list[text]]` | `Section(WeeklyTASKRow, "WeeklyTASK")` | WeeklyTaskRepo |
| `WorldServerNames` | `list[text]` | `Section(Texts, "WorldServerNames", one=True)` | -- |
| `WorshipBASEinfos` | `list[list[text]]` | `Section(WorshipBASEinfosRow, "WorshipBASEinfos")` | WorshipTotemRepo |
| `WorshipInfo` | `list[list[list[number]]]` | `Section(WorshipInfoRow, "WorshipInfo", grouped=True)` | WorshipWaveRepo |
| `WorshipMapType` | `map[number]` | `Section(FiguresByKey, "WorshipMapType", one=True)` | WorshipTotemRepo |
| `WorshipNODESnETC` | `list[list[list[number]]]` | `Section(WorshipNODESnETCRow, "WorshipNODESnETC", grouped=True)` | WorshipTrialRepo |
| `XYoffsetCape` | `map[list[number]]` | `Section(XYoffsetCapeRow, "XYoffsetCape", keyed=True)` | -- |
| `YoutubeVideos` | `list[list[text]]` | `Section(YoutubeVideosRow, "YoutubeVideos")` | -- |
| `ZenithMarket` | `list[list[text]]` | `Section(ZenithMarketRow, "ZenithMarket")` | TextMarkReadoutRepo, ZenithMarketUpgradeRepo |
| `_assets` | `list[map[flag\|list[text]\|nothing\|number\|text]\|map[flag\|number\|text]]` | `Section(assetsRow, "_assets")` | AssetRepo, HarpNoteRepo, OreMuncherNameRepo |
| `_behaviours` | `list[map[flag\|list[]\|list[map[...]]\|number\|text]\|map[flag\|list[map[...]]\|number\|text]]` | `Section(behavioursRow, "_behaviours")` | BehaviourRepo |
| `_customblocks` | `map[map[flag\|list[map[...]]\|number]\|map[flag\|list[number]\|number]\|map[flag\|map[text]\|number]\|map[list[]\|map[list[...]]]\|map[list[list[...]]\|list[number]\|map[list[...]\|number]\|map[number]\|map[number\|text]\|number]\|map[list[list[...]]\|list[number]\|map[map[...]]\|number]\|map[list[list[...]]\|list[number]\|number\|text]\|map[list[list[...]]\|list[text]]\|map[list[list[...]]\|number]\|map[list[map[...]]]\|map[list[map[...]]\|list[number]\|list[text]\|map[number]\|map[text]\|number\|text]\|map[list[map[...]]\|list[number]\|list[text]\|number]\|map[list[map[...]]\|list[number]\|number]\|map[list[map[...]]\|list[number]\|number\|text]\|map[list[map[...]]\|list[text]]\|map[list[map[...]]\|list[text]\|map[list[...]]]\|map[list[map[...]]\|list[text]\|map[list[...]\|number]\|map[map[...]\|number]\|map[number]\|number\|text]\|map[list[map[...]]\|list[text]\|nothing\|number\|text]\|map[list[map[...]]\|list[text]\|number\|text]\|map[list[map[...]]\|map[list[...]\|map[...]\|number]\|map[map[...]\|number]\|number]\|map[list[map[...]]\|map[list[...]\|number]\|map[list[...]\|number\|text]\|map[number]\|map[number\|text]]\|map[list[map[...]]\|map[list[...]\|number]\|map[list[...]\|text]\|map[map[...]]\|map[number]]\|map[list[map[...]]\|map[list[...]\|number]\|number]\|map[list[map[...]]\|map[list[...]\|number\|text]\|map[number]\|number]\|map[list[map[...]]\|map[list[...]\|text]\|map[number\|text]\|text]\|map[list[map[...]]\|map[map[...]]]\|map[list[map[...]]\|map[map[...]]\|map[number\|text]]\|map[list[map[...]]\|map[number]]\|map[list[map[...]]\|map[number]\|map[number\|text]\|number]\|map[list[map[...]]\|map[number]\|nothing\|text]\|map[list[map[...]]\|map[number]\|number]\|map[list[map[...]]\|map[number\|text]\|number\|text]\|map[list[map[...]]\|map[text]]\|map[list[map[...]]\|map[text]\|number]\|map[list[map[...]]\|number]\|map[list[map[...]]\|number\|text]\|map[list[map[...]]\|text]\|map[list[number]]\|map[list[number]\|list[text]]\|map[list[number]\|list[text]\|map[map[...]]]\|map[list[number]\|map[map[...]]\|number]\|map[list[number]\|number]\|map[list[text]]\|map[list[text]\|map[list[...]]\|map[map[...]]]\|map[list[text]\|map[list[...]\|text]]\|map[list[text]\|map[map[...]]]\|map[list[text]\|map[map[...]]\|text]\|map[list[text]\|map[number\|text]\|number]\|map[list[text]\|map[text]]\|map[list[text]\|number]\|map[list[text]\|number\|text]\|map[list[text]\|text]\|map[map[]\|map[map[...]]]\|map[map[list[...]]]\|map[map[list[...]]\|map[list[...]\|number]\|map[number]\|map[number\|text]\|number]\|map[map[list[...]]\|map[list[...]\|text]]\|map[map[list[...]]\|map[map[...]]]\|map[map[list[...]]\|text]\|map[map[list[...]\|map[...]\|nothing\|number\|text]\|map[list[...]\|map[...]\|number\|text]\|map[list[...]\|number\|text]\|number\|text]\|map[map[list[...]\|map[...]\|text]]\|map[map[list[...]\|number]\|map[list[...]\|number\|text]\|map[number]]\|map[map[list[...]\|text]\|map[text]\|number]\|map[map[map[...]]]\|map[map[map[...]]\|map[text]]\|map[map[map[...]]\|number\|text]\|map[map[map[...]]\|text]\|map[map[nothing\|text]]\|map[map[nothing\|text]\|number]\|map[map[number]]\|map[map[number]\|map[number\|text]\|number]\|map[map[number]\|map[text]\|number]\|map[map[number]\|map[text]\|text]\|map[map[number]\|number]\|map[map[text]]\|map[map[text]\|number]\|map[map[text]\|number\|text]\|map[number]\|map[number\|text]\|map[text]]` | `Section(customblocksRow, "_customblocks", keyed=True)` | AchievementTaskFacts, AlchemyBubbleFillFacts, AlchemyBubbleRepo, AlchemyLevelUpGiftFacts, AlchemyLiquidShopCostRepo, AlchemyRulesFacts, AlchemyShopRewardFacts, AmpDebuffFacts, AmpMultiRepo, AmplifierMaxLevel, AnvilPointCostFacts, AnvilRecipeSourceRepo, ArcadeBonusCostToMax, ArcadeBonusCostToMaxReduced, ArcadeCompanionAlone, ArcadeCompanionInputRepo, ArcadeCompanionOwnedValue, ArcadeCompanionUpgradedValue, ArcadeDrawRepo, ArcadeLevelCounterRepo, ArcadeOddsRepo, ArcadeShopCost, ArcadeShopCostToMax, ArcadeShopCostToMaxReduced, ArcadeShopMaxBonus, ArcadeShopMaxBonusOwned, ArcadeShopStepValue, ArcadeShopStepWithBoth, ArcadeShopStepWithCompanion, ArcadeShopStepWithOmegaCompanion, ArcadeShopTopBonus, ArcaneCrystalStepFacts, ArmoryFillsFacts, AtomRulesFacts, BasicCogBodyFacts, BasicCogTierRepo, BeanstalkFoodRepo, BellActionRepo, BellMethodOddsRecordFacts, BellPingCostRepo, BirthdayCardRepo, BirthdayGiftDropFacts, BonusCapsFacts, BonusTermRepo, BoostCogTierRepo, BossRulesFacts, BraveryOverflowNameFacts, BraverySwordRepo, BraveryWaveHpRepo, BreedingEggRarityFacts, BreedingHeartFacts, BreedingInfiniteTerritoryRepo, BreedingUpgradeEffectFacts, BubbaFillsRepo, ButtonBonusFacts, ButtonPressRepo, CapeVineRulesFacts, CardDropRulesRepo, CardPackFacts, CardRollRepo, CardSetTierRepo, CelestialSkullBonusRepo, CelestialSkullCalculatorRepo, CelestialSkullFindsRepo, CelestialSkullKillsRepo, CelestialSkullOddsRepo, CelestialSkullRepo, ClamworksClassExpFacts, ClamworksFillRepo, ClamworksScurgeUpgradeRepo, ClamworksUpgradeRepo, ClassDropsFacts, ColosseumChestRepo, CompanionFoodFacts, CompanionLegacyOddsFacts, CompanionOddsFacts, CompanionRepo, CompassUpgradeFillRepo, ConstructionFlagSlotRepo, CookingKitchenFacts, CookingMasteryRepo, CookingMealLevelCostRepo, CookingRecipeRepo, CookingRibbonRepo, CookingSpiceRepo, CoralKidSwapFacts, CoralKidUpgradeRepo, CoralReefFillFacts, CoralRulesFacts, CostRuleRepo, CoveCost, CoveCostTimes, CrossoverRewardFacts, DailyDigFacts, DailyGiftBoxRepo, DailyGiftCalendarFacts, DailyGiftLevelCopiesRepo, DailyGiftMiscRewardRepo, DailyGiftOddsCapeOwnedRepo, DailyGiftOddsHatOwnedRepo, DailyGiftOddsNametagOwnedRepo, DailyGiftOddsRepo, DailyGiftQuantityRepo, DailyGiftSetsOpenRepo, DailyGiftTopLevelRepo, DartsPlayRepo, DartsRingFacts, DartsShopCost, DartsStreakFacts, DartsUpgradeRepo, DartsWindFacts, DisplayNameRepo, DivinityGodRepo, DivinityLinkSourceRepo, DivinityOfferingCostRepo, DivinityStyleRepo, DropAverageRepo, DropCountFacts, DungeonCurrencyMultiplierRepo, DungeonKillFacts, DungeonPartyDropFacts, DungeonPassiveRepo, DungeonRankFacts, EnemyRulesFacts, EquinoxBarFacts, EquipSlotRepo, EventBoxDropRepo, EventBoxFacts, EventMinigamePrizeFacts, EventPetHistoryRepo, EventShopHistoryRepo, EventShopLineupRepo, FarmingCropRepo, FarmingEventStickerRepo, FontGlyphRepo, ForgeCardDropRepo, ForgeUpgradeRepo, FountainBarNeedsRepo, FountainBarRepo, FountainBarSpeedRepo, FountainCost, FountainMarbleCost, FountainUpgradeFillRepo, FractalIslandBonusFacts, FrameRulesFacts, FriendBonusHistoryRepo, FrogCauldronStageFacts, FrogChopSummonFacts, FrogPartFacts, GallerySlotGradeFacts, GambitNeedRepo, GambitPointsRepo, GamingCrownFacts, GamingFertilizerRepo, GamingPalettePlaceRepo, GamingPaletteRuleFacts, GamingSeashellRankFacts, GamingShopUpgradeRepo, GamingSnailRankFacts, GamingSuperbitPlaceRepo, GamingUpgradeRepo, GiantMonsterChanceRepo, GlimboShopCost, GloomieKillsRepo, GodRankTermRepo, GuildBonusScreenRepo, GuildGiftboxFacts, HarpNoteCostRepo, HarpRulesRecordFacts, HatRackRulesFacts, HoopsShopCost, HoopsUpgradeRepo, HoundOpalScoreRepo, IslandExpeditionFacts, ItemUsageRepo, ItemUseOutcomeRepo, JarCollectiblePageRepo, JarCostRepo, JellyCellRepo, JellyFeverFacts, JellyFreeSlotRepo, JellyPlotRepo, JellyRulesFacts, JellySlotPurchaseRepo, JellyUpgradeFillRepo, JewelCogTierFacts, JewelRulesFacts, JusticeEndingFacts, JusticeRuleFacts, KillTimeFacts, KillroyPrimeFacts, KillroyRoomUpgradeFacts, KillroyShopLimitRecordFacts, LabBoardFacts, LabBoardSpotRepo, LabBubbleLevelsRecordFacts, LabRotationFacts, LampBonuses, LampWishCostStepRepo, LayerEfficiencyRepo, LayerResourceRepo, LegendTalentFillRepo, LegendTalentRepo, MajikBonus, MapExitRepo, MapRepo, MapStationRepo, MarbleDropsFacts, MasterClassTaskFacts, MaxLevelRulesFacts, MeasurementCost, MeasurementRulesFacts, MedalSeedsFacts, MegaRewardFacts, MenagerieBoostRepo, MenagerieCostGrowthFacts, MenagerieJellyPanelRepo, MenagerieJellyRepo, MenagerieLadlesFacts, MenagerieMaxLevelsFacts, MenagerieRankRepo, MenagerieUnlockRepo, MineheadOpponentFightRepo, MineheadRulesRepo, MineheadUpgradeFillRepo, MinigameUpgradeFacts, MinorLinkRepo, MonarchHpRepo, MonsterDropRepo, MonumentChestRepo, MonumentRewardWaveFacts, MsaBonusFacts, NametagDepositFacts, ObolRerollStepFacts, ObolRuleRepo, ObservationColourRepo, OmegaBallDropFacts, OrbletGlorificationRepo, OrbletMarketPriceRepo, OrbletShopCost, OrbletShopCostToMax, OreMunchCostItemRepo, OreMunchCostTypeRepo, OreMunchPriceRepo, OreMunchRankRepo, OreMuncherExpCalculatorRepo, OreMuncherExpRepo, OrganicLabelsFacts, OrionFillsFacts, OrionUpgradeRepo, OutpostCommandRankFacts, PackMuleResetsRecordFacts, PaletteEffectRepo, PetMartGemHistoryRepo, PetMartRulesRecordFacts, PolytheismRepo, PortalAnimationRepo, PostOfficeBoxCapRepo, PostOfficeRewardRepo, PostOfficeStreakFacts, RedJellyRereadFacts, RefinerySaltRankRepo, RefineryUnlockFacts, ResearchGridFillsFacts, ResearchLensFillRepo, ResearchLensSourceRepo, ResearchShapeRepo, ResourceFundTabsFacts, RiftBonusDetailRepo, RiftConstructMasteryFacts, RiftLevelRepo, RiftSkillMasteryFacts, RoyalOutpostRepo, RoyalParchmentDropsFacts, RoyalStatueRepo, RoyalStatueShopOdds, RunningEventFacts, SailingArtifactRepo, SailingChestTierFacts, SailingShipFrameFacts, SailingSlotCostFacts, SceneMonsterRepo, ScenePictureRepo, SceneSpawnFacts, SchematicCost, SchematicsOfferedRepo, ScurgeKillFacts, ShimmerChallengeFacts, ShopTaskPurchaseFacts, SkillExpMultiplierRepo, SkillIconsFacts, SkillingNodeRepo, SneakingItemRepo, SneakingMasteryLootRepo, SneakingMasteryScalingFacts, SneakingRulesFacts, SpelunkingAutoModeRepo, SpelunkingMiscDropRepo, SpelunkingPageReadFacts, StatBonusRepo, StatueFlairRepo, StudyBonusRepo, SuperTalentBanRepo, SuperTalentLockRepo, SuperTalentUnlockRepo, SushiKnowledgeBonusRepo, SushiUpgradeFillsRepo, TalentBookLevelFacts, TalentCapBoosterFacts, TalentEnhancementThresholdFacts, TaskBoardMerits, TaskUnlockTrophiesTrophies, TempestDropsFacts, TempestGearRepo, TesseractRulesRepo, TinyCogBonusFacts, TinyCogRollFacts, TomeListingPoints, TomeOpeningUnlockLevel, TomeRulesFacts, TomeTierRepo, TomeWishChanceRepo, TournamentRaidNamesRecordFacts, VaultMostFacts, VaultShopCost, VaultShopTotalCost, VendorPriceFacts, VillagerExpRepo, WeeklyBossShopRepo, WeeklyDigitTasksFacts, WeeklyShopPickFacts, WeeklyTrophiesFacts, WellOpalCostRepo, WindwalkerRulesFacts, WornItemRepo, WorshipEnemyRepo, WorshipScreenFacts, ZenithMarketCostFacts |
| `_fonts` | `list[map[list[map[...]]\|number\|text]]` | `Section(fontsRow, "_fonts")` | FontGlyphRepo |
| `_gameattributes` | `list[map[list[]\|number\|text]\|map[list[map[...]]\|number\|text]\|map[list[number]\|number\|text]\|map[list[text]\|number\|text]\|map[number\|text]\|map[text]]` | `Section(gameattributesRow, "_gameattributes")` | GameAttributeRepo |
| `_grants` | `list[map[flag\|nothing\|number\|text]\|map[flag\|nothing\|text]]` | `Section(grantsRow, "_grants")` | ItemCodeGrantRepo |
| `_maps` | `map[list[map[list[...]\|map[...]\|nothing\|number\|text]\|map[list[...]\|map[...]\|number\|text]]\|map[]]` | `Section(mapsRow, "_maps", keyed=True)` | MapLayoutRepo, NpcRepo |
| `_resources` | `list[map[list[map[...]]\|number\|text]\|map[number\|text]]` | `Section(resourcesRow, "_resources")` | -- |
| `_savekeys` | `list[map[text]]` | `Section(savekeysRow, "_savekeys")` | -- |
| `_scenes` | `list[map[number\|text]]` | `Section(scenesRow, "_scenes")` | -- |
| `_server_leaderboard_history` | `map[list[map[list[...]\|number\|text]]\|map[text]]` | `Section(server_leaderboard_historyRow, "_server_leaderboard_history", keyed=True)` | LeaderboardHistoryRepo |
| `_server_tournament` | `map[map[flag\|list[number]\|list[text]\|number]\|text]` | `Section(Document, "_server_tournament", one=True)` | TournamentDivisionPointsRepo, TournamentLevelUpRepo, TournamentRaidLineupRepo, TournamentRaidLootRepo, TournamentShopItemRepo |
| `_server_tournament_history` | `map[list[map[list[...]\|number\|text]]]` | `Section(server_tournament_historyRow, "_server_tournament_history", keyed=True)` | PetMartGemHistoryRepo, TournamentLevelUpHistoryRepo, TournamentRaidLineupHistoryRepo, TournamentRaidLootHistoryRepo, TournamentSeasonRepo, TournamentShopHistoryRepo |
| `_server_vars` | `map[map[list[number]\|list[text]\|number\|text]\|text]` | `Section(Document, "_server_vars", one=True)` | DivinityOfferingCostRepo, GamingFertilizerRepo, MineheadOpponentFightRepo, ServerVarRepo |
| `_server_vars_history` | `map[list[map[map[...]\|text]]]` | `Section(server_vars_historyRow, "_server_vars_history", keyed=True)` | ServerVarHistoryRepo |
| `areSoundsInaccessible` | `flag` | `Section(Single, "areSoundsInaccessible", one=True)` | -- |
| `fillerzz4` | `list[list[]]` | `Section(fillerzz4Row, "fillerzz4")` | -- |
| `fillerzz4~2` | `list[list[]]` | `Section(fillerzz4~2Row, "fillerzz4~2")` | -- |
| `gemshopDescLANG` | `list[list[list[list[...]]]]` | `Section(gemshopDescLANGRow, "gemshopDescLANG", grouped=True)` | -- |
| `getError` | `number` | `Section(Single, "getError", one=True)` | -- |
| `get_allowScreenTimeout` | `flag` | `Section(Single, "get_allowScreenTimeout", one=True)` | -- |
| `get_cpuArchitecture` | `text` | `Section(Single, "get_cpuArchitecture", one=True)` | -- |
| `get_internalEncoding` | `text` | `Section(Single, "get_internalEncoding", one=True)` | -- |
| `get_isSupported` | `flag` | `Section(Single, "get_isSupported", one=True)` | -- |
| `get_numDisplays` | `number` | `Section(Single, "get_numDisplays", one=True)` | -- |
| `get_pixelAspectRatio` | `number` | `Section(Single, "get_pixelAspectRatio", one=True)` | -- |
| `get_platformName` | `text` | `Section(Single, "get_platformName", one=True)` | -- |
| `get_version` | `number` | `Section(Single, "get_version", one=True)` | -- |
| `get_vertices` | `list[number]` | `Section(Figures, "get_vertices", one=True)` | -- |
| `get_vmVersion` | `text` | `Section(Single, "get_vmVersion", one=True)` | -- |
| `isAccessible` | `flag` | `Section(Single, "isAccessible", one=True)` | -- |
| `makeClipPointVector` | `list[map[]]` | `Section(makeClipPointVectorRow, "makeClipPointVector")` | -- |
| `onMainThread` | `flag` | `Section(Single, "onMainThread", one=True)` | -- |
| `scripts.CustomMaps` | `map[map[number\|text]]` | `Section(scriptsCustomMapsRow, "scripts.CustomMaps", keyed=True)` | ActiveTalentRepo |
| `scripts.DialogueDefinitions` | `map[list[map[list[...]\|text]]]` | `Section(scriptsDialogueDefinitionsRow, "scripts.DialogueDefinitions", keyed=True)` | NpcRepo |
| `scripts.DialogueDefinitions2` | `map[list[map[list[...]\|text]]]` | `Section(scriptsDialogueDefinitions2Row, "scripts.DialogueDefinitions2", keyed=True)` | NpcRepo |
| `scripts.ItemDefinitions` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitionsRow, "scripts.ItemDefinitions", keyed=True)` | -- |
| `scripts.ItemDefinitions2` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitions2Row, "scripts.ItemDefinitions2", keyed=True)` | -- |
| `scripts.ItemDefinitions3` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitions3Row, "scripts.ItemDefinitions3", keyed=True)` | -- |
| `scripts.ItemDefinitions4` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitions4Row, "scripts.ItemDefinitions4", keyed=True)` | -- |
| `scripts.ItemDefinitions5` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitions5Row, "scripts.ItemDefinitions5", keyed=True)` | -- |
| `scripts.ItemDefinitions6` | `map[map[map[number\|text]\|map[text]\|text]\|map[map[number\|text]\|text]]` | `Section(scriptsItemDefinitions6Row, "scripts.ItemDefinitions6", keyed=True)` | -- |
| `scripts.MonsterDefinitions` | `map[map[list[number]\|number\|text]]` | `Section(scriptsMonsterDefinitionsRow, "scripts.MonsterDefinitions", keyed=True)` | MonsterRepo |
| `test` | `text` | `Section(Single, "test", one=True)` | -- |
