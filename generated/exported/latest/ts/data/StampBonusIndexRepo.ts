import { StampBonusIndexModel } from '../model/stampBonusIndexModel';

export class StampBonusIndexBase { constructor(public index: number, public data: StampBonusIndexModel) { } }



export const initStampBonusIndexRepo = () => {
    return [    
        new StampBonusIndexBase(0, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 0,
            "bonus": "BaseDmg"
        }),
        new StampBonusIndexBase(1, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 1,
            "bonus": "PctDmg"
        }),
        new StampBonusIndexBase(2, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 2,
            "bonus": "BaseHP"
        }),
        new StampBonusIndexBase(3, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 3,
            "bonus": "BaseMP"
        }),
        new StampBonusIndexBase(4, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 4,
            "bonus": "BaseAcc"
        }),
        new StampBonusIndexBase(5, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 5,
            "bonus": "BaseDef"
        }),
        new StampBonusIndexBase(6, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 6,
            "bonus": "PctMoveSpd"
        }),
        new StampBonusIndexBase(7, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 7,
            "bonus": "CritDmg"
        }),
        new StampBonusIndexBase(8, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 8,
            "bonus": "BaseSTR"
        }),
        new StampBonusIndexBase(9, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 9,
            "bonus": "PctSTR"
        }),
        new StampBonusIndexBase(10, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 10,
            "bonus": "BaseAGI"
        }),
        new StampBonusIndexBase(11, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 11,
            "bonus": "PctAGI"
        }),
        new StampBonusIndexBase(12, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 12,
            "bonus": "BaseWIS"
        }),
        new StampBonusIndexBase(13, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 13,
            "bonus": "PctWIS"
        }),
        new StampBonusIndexBase(14, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 14,
            "bonus": "BaseLUK"
        }),
        new StampBonusIndexBase(15, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 15,
            "bonus": "PctLUK"
        }),
        new StampBonusIndexBase(16, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 16,
            "bonus": "Filler"
        }),
        new StampBonusIndexBase(17, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 17,
            "bonus": "BaseAllStat"
        }),
        new StampBonusIndexBase(18, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 18,
            "bonus": "BossDmg"
        }),
        new StampBonusIndexBase(19, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 19,
            "bonus": "DropRate"
        }),
        new StampBonusIndexBase(20, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 20,
            "bonus": "AllStatPct"
        }),
        new StampBonusIndexBase(21, <StampBonusIndexModel>{
            "book": "Combat Stamp",
            "index": 21,
            "bonus": "classxp"
        }),
        new StampBonusIndexBase(22, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 0,
            "bonus": "BaseMinEff"
        }),
        new StampBonusIndexBase(23, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 1,
            "bonus": "BaseChopEff"
        }),
        new StampBonusIndexBase(24, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 2,
            "bonus": "AnvilPAspd"
        }),
        new StampBonusIndexBase(25, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 3,
            "bonus": "MinCap"
        }),
        new StampBonusIndexBase(26, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 4,
            "bonus": "DoubleMin"
        }),
        new StampBonusIndexBase(27, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 5,
            "bonus": "ChopCap"
        }),
        new StampBonusIndexBase(28, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 6,
            "bonus": "DoubleChop"
        }),
        new StampBonusIndexBase(29, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 7,
            "bonus": "MatCap"
        }),
        new StampBonusIndexBase(30, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 8,
            "bonus": "MinExp"
        }),
        new StampBonusIndexBase(31, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 9,
            "bonus": "ChopExp"
        }),
        new StampBonusIndexBase(32, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 10,
            "bonus": "SmithExp"
        }),
        new StampBonusIndexBase(33, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 11,
            "bonus": "AlchSpd"
        }),
        new StampBonusIndexBase(34, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 12,
            "bonus": "AlchExp"
        }),
        new StampBonusIndexBase(35, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 13,
            "bonus": "LiquidSpd"
        }),
        new StampBonusIndexBase(36, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 14,
            "bonus": "LiquidCap"
        }),
        new StampBonusIndexBase(37, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 15,
            "bonus": "BaseFishEff"
        }),
        new StampBonusIndexBase(38, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 16,
            "bonus": "FishExp"
        }),
        new StampBonusIndexBase(39, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 17,
            "bonus": "BaseCatchEff"
        }),
        new StampBonusIndexBase(40, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 18,
            "bonus": "CatchExp"
        }),
        new StampBonusIndexBase(41, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 19,
            "bonus": "FishCap"
        }),
        new StampBonusIndexBase(42, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 20,
            "bonus": "DoubleFish"
        }),
        new StampBonusIndexBase(43, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 21,
            "bonus": "CatchCap"
        }),
        new StampBonusIndexBase(44, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 22,
            "bonus": "DoubleCatch"
        }),
        new StampBonusIndexBase(45, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 23,
            "bonus": "filler"
        }),
        new StampBonusIndexBase(46, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 24,
            "bonus": "TrappingEff"
        }),
        new StampBonusIndexBase(47, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 25,
            "bonus": "ShinyChance"
        }),
        new StampBonusIndexBase(48, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 26,
            "bonus": "TrappingExp"
        }),
        new StampBonusIndexBase(49, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 27,
            "bonus": "CogProd"
        }),
        new StampBonusIndexBase(50, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 28,
            "bonus": "SampleRate"
        }),
        new StampBonusIndexBase(51, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 29,
            "bonus": "ConstructionExp"
        }),
        new StampBonusIndexBase(52, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 30,
            "bonus": "WorshipEff"
        }),
        new StampBonusIndexBase(53, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 31,
            "bonus": "WorshipCharge"
        }),
        new StampBonusIndexBase(54, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 32,
            "bonus": "WorshipMax"
        }),
        new StampBonusIndexBase(55, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 33,
            "bonus": "WorshipPTS"
        }),
        new StampBonusIndexBase(56, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 34,
            "bonus": "MealCook"
        }),
        new StampBonusIndexBase(57, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 35,
            "bonus": "RecipeCook"
        }),
        new StampBonusIndexBase(58, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 36,
            "bonus": "CookingEff"
        }),
        new StampBonusIndexBase(59, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 37,
            "bonus": "BreedExp"
        }),
        new StampBonusIndexBase(60, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 38,
            "bonus": "NewPet"
        }),
        new StampBonusIndexBase(61, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 39,
            "bonus": "LabExp"
        }),
        new StampBonusIndexBase(62, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 40,
            "bonus": "SailSpd"
        }),
        new StampBonusIndexBase(63, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 41,
            "bonus": "GamingExp"
        }),
        new StampBonusIndexBase(64, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 42,
            "bonus": "DivineExp"
        }),
        new StampBonusIndexBase(65, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 43,
            "bonus": "BaseAllEff"
        }),
        new StampBonusIndexBase(66, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 44,
            "bonus": "FishEffPerLv"
        }),
        new StampBonusIndexBase(67, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 45,
            "bonus": "CropEvo"
        }),
        new StampBonusIndexBase(68, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 46,
            "bonus": "SneakExp"
        }),
        new StampBonusIndexBase(69, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 47,
            "bonus": "JadeCoin"
        }),
        new StampBonusIndexBase(70, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 48,
            "bonus": "SummonExp"
        }),
        new StampBonusIndexBase(71, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 49,
            "bonus": "WhiteEss"
        }),
        new StampBonusIndexBase(72, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 50,
            "bonus": "123Ess"
        }),
        new StampBonusIndexBase(73, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 51,
            "bonus": "456Ess"
        }),
        new StampBonusIndexBase(74, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 52,
            "bonus": "spelunkamb"
        }),
        new StampBonusIndexBase(75, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 53,
            "bonus": "spelunkxp"
        }),
        new StampBonusIndexBase(76, <StampBonusIndexModel>{
            "book": "Skills Stamp",
            "index": 54,
            "bonus": "spelunkeff"
        }),
        new StampBonusIndexBase(77, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 0,
            "bonus": "QuestExp"
        }),
        new StampBonusIndexBase(78, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 1,
            "bonus": "AllCarryCap"
        }),
        new StampBonusIndexBase(79, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 2,
            "bonus": "CrySpawn"
        }),
        new StampBonusIndexBase(80, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 3,
            "bonus": "BFood"
        }),
        new StampBonusIndexBase(81, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 4,
            "bonus": "HFood"
        }),
        new StampBonusIndexBase(82, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 5,
            "bonus": "CardDrop"
        }),
        new StampBonusIndexBase(83, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 6,
            "bonus": "Talent1"
        }),
        new StampBonusIndexBase(84, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 7,
            "bonus": "Talent2"
        }),
        new StampBonusIndexBase(85, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 8,
            "bonus": "Talent3"
        }),
        new StampBonusIndexBase(86, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 9,
            "bonus": "Talent4"
        }),
        new StampBonusIndexBase(87, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 10,
            "bonus": "Talent5"
        }),
        new StampBonusIndexBase(88, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 11,
            "bonus": "TalentS"
        }),
        new StampBonusIndexBase(89, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 12,
            "bonus": "GFood"
        }),
        new StampBonusIndexBase(90, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 13,
            "bonus": "Overkill"
        }),
        new StampBonusIndexBase(91, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 14,
            "bonus": "BookSpd"
        }),
        new StampBonusIndexBase(92, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 15,
            "bonus": "ArcadeTimeMax"
        }),
        new StampBonusIndexBase(93, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 16,
            "bonus": "ArcadeBallz"
        }),
        new StampBonusIndexBase(94, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 17,
            "bonus": "GoldBallz"
        }),
        new StampBonusIndexBase(95, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 18,
            "bonus": "DNAsplice"
        }),
        new StampBonusIndexBase(96, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 19,
            "bonus": "RefinerySpd"
        }),
        new StampBonusIndexBase(97, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 20,
            "bonus": "AtomCost"
        }),
        new StampBonusIndexBase(98, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 21,
            "bonus": "ForgeCap"
        }),
        new StampBonusIndexBase(99, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 22,
            "bonus": "ShopQty"
        }),
        new StampBonusIndexBase(100, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 23,
            "bonus": "SigilCharge"
        }),
        new StampBonusIndexBase(101, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 24,
            "bonus": "CavernRes"
        }),
        new StampBonusIndexBase(102, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 25,
            "bonus": "VillageStudy"
        }),
        new StampBonusIndexBase(103, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 26,
            "bonus": "krukd"
        }),
        new StampBonusIndexBase(104, <StampBonusIndexModel>{
            "book": "Misc Stamp",
            "index": 27,
            "bonus": "corale"
        })    
]
}
