import { GameText } from '../model/gameText';
import { StarSignModel } from '../model/starSignModel';

export class StarSignBase { constructor(public index: number, public data: StarSignModel) { } }



export const initStarSignRepo = () => {
    return [    
        new StarSignBase(0, <StarSignModel>{
            "index": 0,
            "name": new GameText("The_Buff_Guy"),
            "bonuses": [
                new GameText("+1%_Total_Damage"),
                new GameText("+3_STR")
            ],
            "keys": [
                "PctDmg",
                "STR"
            ],
            "startsUnlocked": true,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 48,
            "y": 82,
            "interfaceRow": 0,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(1, <StarSignModel>{
            "index": 1,
            "name": new GameText("Flexo_Bendo"),
            "bonuses": [
                new GameText("+2%_Movement_Speed"),
                new GameText("+3_AGI")
            ],
            "keys": [
                "MoveSpd",
                "AGI"
            ],
            "startsUnlocked": true,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 177,
            "y": 114,
            "interfaceRow": 1,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(2, <StarSignModel>{
            "index": 2,
            "name": new GameText("The_Book_Worm"),
            "bonuses": [
                new GameText("+1%_Class_EXP_Gain"),
                new GameText("+3_WIS")
            ],
            "keys": [
                "MainXP",
                "WIS"
            ],
            "startsUnlocked": true,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 56,
            "y": 162,
            "interfaceRow": 2,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(3, <StarSignModel>{
            "index": 3,
            "name": new GameText("The_Fuzzy_Dice"),
            "bonuses": [
                new GameText("+3_Talent_Points"),
                new GameText("+3_LUK")
            ],
            "keys": [
                "TalPts1",
                "LUK"
            ],
            "startsUnlocked": true,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 135,
            "y": 161,
            "interfaceRow": 3,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(4, <StarSignModel>{
            "index": 4,
            "name": new GameText("Dwarfo_Beardus"),
            "bonuses": [
                new GameText("+5%_Mining_Efficency"),
                new GameText("+20%_Multi-Ore_Chance")
            ],
            "keys": [
                "MiningEff",
                "MultiOre"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 289,
            "y": 155,
            "interfaceRow": 4,
            "previousRequired": 0,
            "cost": 2
        }),
        new StarSignBase(5, <StarSignModel>{
            "index": 5,
            "name": new GameText("Hipster_Logger"),
            "bonuses": [
                new GameText("+5%_Chop_Efficiency"),
                new GameText("+20%_Multi-Log_Chance")
            ],
            "keys": [
                "ChopEff",
                "MultiLog"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 413,
            "y": 104,
            "interfaceRow": 5,
            "previousRequired": 4,
            "cost": 2
        }),
        new StarSignBase(6, <StarSignModel>{
            "index": 6,
            "name": new GameText("Pie_Seas"),
            "bonuses": [
                new GameText("+5%_Fishin_Efficency"),
                new GameText("+20%_Multi-Fish_Odds")
            ],
            "keys": [
                "FishEff",
                "MultiFish"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 386,
            "y": 185,
            "interfaceRow": 7,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(7, <StarSignModel>{
            "index": 7,
            "name": new GameText("Shoe_Fly"),
            "bonuses": [
                new GameText("+5%_Catch_Efficiency"),
                new GameText("+20%_Multi-Bug_Chance")
            ],
            "keys": [
                "CatchingEff",
                "MultiBug"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 465,
            "y": 160,
            "interfaceRow": 6,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(8, <StarSignModel>{
            "index": 8,
            "name": new GameText("Blue_Hedgehog"),
            "bonuses": [
                new GameText("+4%_Movement_Speed"),
                new GameText("+0.0001%_Ring_Drop")
            ],
            "keys": [
                "MoveSpd",
                "RingDrop"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": "EquipmentRings15",
            "dropOneIn": 1000000,
            "x": 749,
            "y": 302,
            "interfaceRow": 18,
            "previousRequired": 17,
            "cost": 3
        }),
        new StarSignBase(9, <StarSignModel>{
            "index": 9,
            "name": new GameText("Gum_Drop"),
            "bonuses": [
                new GameText("+15%_to_get_a_Time"),
                new GameText("Candy_when_claiming"),
                new GameText("8+_Hour_AFK_gains")
            ],
            "keys": [
                "TimeCandy"
            ],
            "startsUnlocked": false,
            "candyHours": 7.9,
            "candy": [
                "('Timecandy4', 0.5)",
                "('Timecandy3', 2.5)",
                "('Timecandy2', 17.0)",
                "('Timecandy1', 80.0)"
            ],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 556,
            "y": 379,
            "interfaceRow": 23,
            "previousRequired": 22,
            "cost": 2
        }),
        new StarSignBase(10, <StarSignModel>{
            "index": 10,
            "name": new GameText("Activelius"),
            "bonuses": [
                new GameText("+15%_Class_EXP_when"),
                new GameText("fighting_actively")
            ],
            "keys": [
                "ExpActive"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 642,
            "y": 276,
            "interfaceRow": 22,
            "previousRequired": 21,
            "cost": 2
        }),
        new StarSignBase(11, <StarSignModel>{
            "index": 11,
            "name": new GameText("Pack_Mule"),
            "bonuses": [
                new GameText("+10%_Carry_Cap")
            ],
            "keys": [
                "CarryCap"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 539,
            "y": 132,
            "interfaceRow": 9,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(12, <StarSignModel>{
            "index": 12,
            "name": new GameText("Ned_Kelly"),
            "bonuses": [
                new GameText("+6%_Defence"),
                new GameText("+2_Weapon_Power")
            ],
            "keys": [
                "DefPct",
                "WepPow"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 873,
            "y": 376,
            "interfaceRow": 19,
            "previousRequired": 17,
            "cost": 2
        }),
        new StarSignBase(13, <StarSignModel>{
            "index": 13,
            "name": new GameText("Robinhood"),
            "bonuses": [
                new GameText("+4%_Accuracy"),
                new GameText("+2%_Movement_Speed"),
                new GameText("+1_Cant_Trade_GME")
            ],
            "keys": [
                "AccPct",
                "MoveSpd"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 867,
            "y": 266,
            "interfaceRow": 17,
            "previousRequired": 16,
            "cost": 2
        }),
        new StarSignBase(14, <StarSignModel>{
            "index": 14,
            "name": new GameText("Pirate_Booty"),
            "bonuses": [
                new GameText("+5%_Drop_Rate")
            ],
            "keys": [
                "Drop"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 655,
            "y": 190,
            "interfaceRow": 10,
            "previousRequired": 9,
            "cost": 2
        }),
        new StarSignBase(15, <StarSignModel>{
            "index": 15,
            "name": new GameText("Muscle_Man"),
            "bonuses": [
                new GameText("+8_STR")
            ],
            "keys": [
                "STR"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 652,
            "y": 72,
            "interfaceRow": 12,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(16, <StarSignModel>{
            "index": 16,
            "name": new GameText("Fast_Frog"),
            "bonuses": [
                new GameText("+8_AGI")
            ],
            "keys": [
                "AGI"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 746,
            "y": 104,
            "interfaceRow": 13,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(17, <StarSignModel>{
            "index": 17,
            "name": new GameText("Smart_Stooge"),
            "bonuses": [
                new GameText("+8_WIS")
            ],
            "keys": [
                "WIS"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 835,
            "y": 69,
            "interfaceRow": 14,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(18, <StarSignModel>{
            "index": 18,
            "name": new GameText("Lucky_Larry"),
            "bonuses": [
                new GameText("+8_LUK")
            ],
            "keys": [
                "LUK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 877,
            "y": 143,
            "interfaceRow": 15,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(19, <StarSignModel>{
            "index": 19,
            "name": new GameText("Silly_Snoozer"),
            "bonuses": [
                new GameText("+2%_Fight_AFK_Gain")
            ],
            "keys": [
                "FightAFK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 371,
            "y": 362,
            "interfaceRow": 28,
            "previousRequired": 26,
            "cost": 3
        }),
        new StarSignBase(20, <StarSignModel>{
            "index": 20,
            "name": new GameText("The_Big_Comatose"),
            "bonuses": [
                new GameText("+2%_Skill_AFK_Gain")
            ],
            "keys": [
                "SkillAFK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 375,
            "y": 243,
            "interfaceRow": 26,
            "previousRequired": 25,
            "cost": 3
        }),
        new StarSignBase(21, <StarSignModel>{
            "index": 21,
            "name": new GameText("Miniature_Game"),
            "bonuses": [
                new GameText("+30%_minigame_reward")
            ],
            "keys": [
                "Minigame"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 322,
            "y": 76,
            "interfaceRow": 8,
            "previousRequired": 7,
            "cost": 2
        }),
        new StarSignBase(22, <StarSignModel>{
            "index": 22,
            "name": new GameText("Mount_Eaterest"),
            "bonuses": [
                new GameText("+10%_chance_to_not"),
                new GameText("consume_food"),
                new GameText("+15%_All_Food_Effect")
            ],
            "keys": [
                "NoConsumeFood",
                "FoodEffect"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 498,
            "y": 288,
            "interfaceRow": 24,
            "previousRequired": 22,
            "cost": 2
        }),
        new StarSignBase(23, <StarSignModel>{
            "index": 23,
            "name": new GameText("Bob_Build_Guy"),
            "bonuses": [
                new GameText("+10%_Speed_in_Town"),
                new GameText("Skills")
            ],
            "keys": [
                "TownSkillSpd"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 563,
            "y": 200,
            "interfaceRow": 25,
            "previousRequired": 24,
            "cost": 3
        }),
        new StarSignBase(24, <StarSignModel>{
            "index": 24,
            "name": new GameText("The_Big_Brain"),
            "bonuses": [
                new GameText("+3%_Class_EXP_gain")
            ],
            "keys": [
                "MainXP"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 146,
            "y": 374,
            "interfaceRow": 29,
            "previousRequired": 28,
            "cost": 3
        }),
        new StarSignBase(25, <StarSignModel>{
            "index": 25,
            "name": new GameText("The_OG_Skiller"),
            "bonuses": [
                new GameText("+5%_Carry_Cap"),
                new GameText("+1%_Skill_AFK_gain"),
                new GameText("+2%_All_Skill_Prowess")
            ],
            "keys": [
                "CarryCap",
                "SkillAFK",
                "SkillProw"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 163,
            "y": 326,
            "interfaceRow": 32,
            "previousRequired": 30,
            "cost": 4
        }),
        new StarSignBase(26, <StarSignModel>{
            "index": 26,
            "name": new GameText("Grim_Reaper"),
            "bonuses": [
                new GameText("+2%_Mob_Respawn_rate")
            ],
            "keys": [
                "MobRespawn"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 261,
            "y": 276,
            "interfaceRow": 30,
            "previousRequired": 28,
            "cost": 4
        }),
        new StarSignBase(27, <StarSignModel>{
            "index": 27,
            "name": new GameText("The_Fallen_Titan"),
            "bonuses": [
                new GameText("+3%_Boss_Damage"),
                new GameText("+4%_Crit_Chance")
            ],
            "keys": [
                "BossDamage",
                "CritChance"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 780,
            "y": 248,
            "interfaceRow": 20,
            "previousRequired": 19,
            "cost": 2
        }),
        new StarSignBase(28, <StarSignModel>{
            "index": 28,
            "name": new GameText("The_Forsaken"),
            "bonuses": [
                new GameText("-80%_Total_HP"),
                new GameText("-50%_Defence"),
                new GameText("+6%_Fight_AFK_Gain")
            ],
            "keys": [
                "TotalHP",
                "DefPct",
                "FightAFK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 223,
            "y": 200,
            "interfaceRow": 31,
            "previousRequired": 30,
            "cost": 4
        }),
        new StarSignBase(29, <StarSignModel>{
            "index": 29,
            "name": new GameText("Mr_No_Sleep"),
            "bonuses": [
                new GameText("-6%_AFK_Gain"),
                new GameText("+30%_Carry_Cap")
            ],
            "keys": [
                "FightAFK",
                "SkillAFK",
                "CarryCap"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 67,
            "y": 266,
            "interfaceRow": 33,
            "previousRequired": 32,
            "cost": 4
        }),
        new StarSignBase(30, <StarSignModel>{
            "index": 30,
            "name": new GameText("Sir_Savvy"),
            "bonuses": [
                new GameText("+3%_Skill_EXP_gain")
            ],
            "keys": [
                "SkillEXP"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 441,
            "y": 342,
            "interfaceRow": 27,
            "previousRequired": 26,
            "cost": 3
        }),
        new StarSignBase(31, <StarSignModel>{
            "index": 31,
            "name": new GameText("All_Rounder"),
            "bonuses": [
                new GameText("+4_All_Stats")
            ],
            "keys": [
                "STR",
                "AGI",
                "WIS",
                "LUK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 738,
            "y": 178,
            "interfaceRow": 11,
            "previousRequired": 10,
            "cost": 2
        }),
        new StarSignBase(32, <StarSignModel>{
            "index": 32,
            "name": new GameText("Fatty_Doodoo"),
            "bonuses": [
                new GameText("-3%_Movement_Speed"),
                new GameText("+5%_Defence"),
                new GameText("+2%_Total_Damage")
            ],
            "keys": [
                "MoveSpd",
                "DefPct",
                "PctDmg"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 818,
            "y": 206,
            "interfaceRow": 16,
            "previousRequired": 11,
            "cost": 2
        }),
        new StarSignBase(33, <StarSignModel>{
            "index": 33,
            "name": new GameText("Chronus_Cosmos"),
            "bonuses": [
                new GameText("All_characters_can"),
                new GameText("now_align_with_2"),
                new GameText("Star_Signs_at_once")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 707,
            "y": 356,
            "interfaceRow": 21,
            "previousRequired": 19,
            "cost": 3
        }),
        new StarSignBase(34, <StarSignModel>{
            "index": 34,
            "name": new GameText("All_Rounderi"),
            "bonuses": [
                new GameText("+1%_All_Stat"),
                new GameText("i.e._STR/AGI/WIS/LUK")
            ],
            "keys": [
                "pctSTR",
                "pctAGI",
                "pctWIS",
                "pctLUK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 445,
            "y": 384,
            "interfaceRow": 34,
            "previousRequired": 0,
            "cost": 1
        }),
        new StarSignBase(35, <StarSignModel>{
            "index": 35,
            "name": new GameText("Centaurii"),
            "bonuses": [
                new GameText("+10%_Accuracy")
            ],
            "keys": [
                "AccPct"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 258,
            "y": 374,
            "interfaceRow": 35,
            "previousRequired": 34,
            "cost": 1
        }),
        new StarSignBase(36, <StarSignModel>{
            "index": 36,
            "name": new GameText("Murmollio"),
            "bonuses": [
                new GameText("+10%_Defence")
            ],
            "keys": [
                "DefPct"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 129,
            "y": 307,
            "interfaceRow": 36,
            "previousRequired": 35,
            "cost": 2
        }),
        new StarSignBase(37, <StarSignModel>{
            "index": 37,
            "name": new GameText("Strandissi"),
            "bonuses": [
                new GameText("+3%_STR")
            ],
            "keys": [
                "pctSTR"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 71,
            "y": 220,
            "interfaceRow": 37,
            "previousRequired": 36,
            "cost": 2
        }),
        new StarSignBase(38, <StarSignModel>{
            "index": 38,
            "name": new GameText("Agitagi"),
            "bonuses": [
                new GameText("+3%_AGI")
            ],
            "keys": [
                "pctAGI"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 50,
            "y": 93,
            "interfaceRow": 38,
            "previousRequired": 37,
            "cost": 2
        }),
        new StarSignBase(39, <StarSignModel>{
            "index": 39,
            "name": new GameText("Wispommo"),
            "bonuses": [
                new GameText("+3%_WIS")
            ],
            "keys": [
                "pctWIS"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 97,
            "y": 136,
            "interfaceRow": 39,
            "previousRequired": 37,
            "cost": 2
        }),
        new StarSignBase(40, <StarSignModel>{
            "index": 40,
            "name": new GameText("Lukiris"),
            "bonuses": [
                new GameText("+3%_LUK")
            ],
            "keys": [
                "pctLUK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 121,
            "y": 89,
            "interfaceRow": 40,
            "previousRequired": 39,
            "cost": 2
        }),
        new StarSignBase(41, <StarSignModel>{
            "index": 41,
            "name": new GameText("Pokaminni"),
            "bonuses": [
                new GameText("+15%_Card_Drop"),
                new GameText("(Outside_of_Dungeons)")
            ],
            "keys": [
                "pctCardDrop"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 213,
            "y": 82,
            "interfaceRow": 41,
            "previousRequired": 39,
            "cost": 2
        }),
        new StarSignBase(42, <StarSignModel>{
            "index": 42,
            "name": new GameText("Gor_Bowzor"),
            "bonuses": [
                new GameText("+12%_Boss_Damage")
            ],
            "keys": [
                "BossDamage"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 582,
            "y": 58,
            "interfaceRow": 42,
            "previousRequired": 41,
            "cost": 2
        }),
        new StarSignBase(43, <StarSignModel>{
            "index": 43,
            "name": new GameText("Hydron_Cosmos"),
            "bonuses": [
                new GameText("All_characters_can"),
                new GameText("now_align_with_3"),
                new GameText("Star_Signs_at_once")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 748,
            "y": 70,
            "interfaceRow": 43,
            "previousRequired": 42,
            "cost": 2
        }),
        new StarSignBase(44, <StarSignModel>{
            "index": 44,
            "name": new GameText("Trapezoidburg"),
            "bonuses": [
                new GameText("+20%_Critters/Trap"),
                new GameText("+10%_Trap_Efficiency")
            ],
            "keys": [
                "pctCritter",
                "TrapEff"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 868,
            "y": 94,
            "interfaceRow": 44,
            "previousRequired": 43,
            "cost": 3
        }),
        new StarSignBase(45, <StarSignModel>{
            "index": 45,
            "name": new GameText("Sawsaw_Salala"),
            "bonuses": [
                new GameText("+25%_Construct_Exp")
            ],
            "keys": [
                "ConstExp"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 818,
            "y": 140,
            "interfaceRow": 45,
            "previousRequired": 43,
            "cost": 3
        }),
        new StarSignBase(46, <StarSignModel>{
            "index": 46,
            "name": new GameText("Preys_Bea"),
            "bonuses": [
                new GameText("+15%_Worship_Efficiency"),
                new GameText("+15%_Worship_EXP")
            ],
            "keys": [
                "WorshEff",
                "WorshExp"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 879,
            "y": 190,
            "interfaceRow": 46,
            "previousRequired": 45,
            "cost": 3
        }),
        new StarSignBase(47, <StarSignModel>{
            "index": 47,
            "name": new GameText("Cullingo"),
            "bonuses": [
                new GameText("+15%_Total_Multikill")
            ],
            "keys": [
                "MultiKill"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 835,
            "y": 231,
            "interfaceRow": 47,
            "previousRequired": 45,
            "cost": 3
        }),
        new StarSignBase(48, <StarSignModel>{
            "index": 48,
            "name": new GameText("Gum_Drop_Major"),
            "bonuses": [
                new GameText("+40%_to_get_a_Time"),
                new GameText("Candy_when_claiming"),
                new GameText("40+_Hour_AFK_gains")
            ],
            "keys": [
                "TC40p"
            ],
            "startsUnlocked": false,
            "candyHours": 39.8,
            "candy": [
                "('Timecandy4', 18.0)",
                "('Timecandy3', 22.0)",
                "('Timecandy2', 60.0)"
            ],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 834,
            "y": 367,
            "interfaceRow": 48,
            "previousRequired": 47,
            "cost": 3
        }),
        new StarSignBase(49, <StarSignModel>{
            "index": 49,
            "name": new GameText("Grim_Reaper_Major"),
            "bonuses": [
                new GameText("+4%_Mob_Respawn_rate"),
                new GameText("(If_Lv&60)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 805,
            "y": 322,
            "interfaceRow": 49,
            "previousRequired": 47,
            "cost": 3
        }),
        new StarSignBase(50, <StarSignModel>{
            "index": 50,
            "name": new GameText("Sir_Savvy_Major"),
            "bonuses": [
                new GameText("+6%_Skill_EXP_gain"),
                new GameText("(If_Lv&70)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 709,
            "y": 343,
            "interfaceRow": 50,
            "previousRequired": 49,
            "cost": 4
        }),
        new StarSignBase(51, <StarSignModel>{
            "index": 51,
            "name": new GameText("The_Bulwark"),
            "bonuses": [
                new GameText("+20%_Total_Damage"),
                new GameText("-12%_Movement_Speed")
            ],
            "keys": [
                "PctDmg",
                "MoveSpd"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 529,
            "y": 334,
            "interfaceRow": 51,
            "previousRequired": 50,
            "cost": 4
        }),
        new StarSignBase(52, <StarSignModel>{
            "index": 52,
            "name": new GameText("Big_Brain_Major"),
            "bonuses": [
                new GameText("+6%_Class_EXP_gain"),
                new GameText("(If_Lv&80)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 287,
            "y": 286,
            "interfaceRow": 52,
            "previousRequired": 51,
            "cost": 4
        }),
        new StarSignBase(53, <StarSignModel>{
            "index": 53,
            "name": new GameText("The_Fiesty"),
            "bonuses": [
                new GameText("+6%_Total_Damage")
            ],
            "keys": [
                "PctDmg"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 217,
            "y": 238,
            "interfaceRow": 53,
            "previousRequired": 52,
            "cost": 5
        }),
        new StarSignBase(54, <StarSignModel>{
            "index": 54,
            "name": new GameText("The_Overachiever"),
            "bonuses": [
                new GameText("+15%_Total_Damage"),
                new GameText("-7%_Fight_AFK_Gain")
            ],
            "keys": [
                "PctDmg",
                "FightAFK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 159,
            "y": 177,
            "interfaceRow": 54,
            "previousRequired": 53,
            "cost": 5
        }),
        new StarSignBase(55, <StarSignModel>{
            "index": 55,
            "name": new GameText("Comatose_Major"),
            "bonuses": [
                new GameText("+4%_Skill_AFK_Gain"),
                new GameText("(If_Lv&90)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 212,
            "y": 155,
            "interfaceRow": 55,
            "previousRequired": 53,
            "cost": 5
        }),
        new StarSignBase(56, <StarSignModel>{
            "index": 56,
            "name": new GameText("S._Snoozer_Major"),
            "bonuses": [
                new GameText("+4%_Fight_AFK_Gain"),
                new GameText("(If_Lv&100)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 347,
            "y": 105,
            "interfaceRow": 56,
            "previousRequired": 55,
            "cost": 5
        }),
        new StarSignBase(57, <StarSignModel>{
            "index": 57,
            "name": new GameText("Breedabilli"),
            "bonuses": [
                new GameText("+35%_Breedable_Spd"),
                new GameText("+15%_Shiny_Mob_LV_spd")
            ],
            "keys": [
                "57a",
                "57b"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 623,
            "y": 135,
            "interfaceRow": 57,
            "previousRequired": 56,
            "cost": 4
        }),
        new StarSignBase(58, <StarSignModel>{
            "index": 58,
            "name": new GameText("Gordonius_Major"),
            "bonuses": [
                new GameText("+15%_Cooking_SPD"),
                new GameText("(Multiplicative!)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 721,
            "y": 214,
            "interfaceRow": 58,
            "previousRequired": 57,
            "cost": 4
        }),
        new StarSignBase(59, <StarSignModel>{
            "index": 59,
            "name": new GameText("Power_Bowower"),
            "bonuses": [
                new GameText("+30%_Mob_DMG_for"),
                new GameText("Breeding_Skill")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 748,
            "y": 271,
            "interfaceRow": 59,
            "previousRequired": 58,
            "cost": 4
        }),
        new StarSignBase(60, <StarSignModel>{
            "index": 60,
            "name": new GameText("Scienscion"),
            "bonuses": [
                new GameText("+20%_Lab_EXP_Gain")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 685,
            "y": 297,
            "interfaceRow": 60,
            "previousRequired": 58,
            "cost": 4
        }),
        new StarSignBase(61, <StarSignModel>{
            "index": 61,
            "name": new GameText("Artifosho"),
            "bonuses": [
                new GameText("+15%_Artifact_Find"),
                new GameText("Chance"),
                new GameText("(Multiplicative)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 523,
            "y": 285,
            "interfaceRow": 61,
            "previousRequired": 60,
            "cost": 4
        }),
        new StarSignBase(62, <StarSignModel>{
            "index": 62,
            "name": new GameText("Divividov"),
            "bonuses": [
                new GameText("+30%_Divinity_EXP")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 349,
            "y": 208,
            "interfaceRow": 62,
            "previousRequired": 61,
            "cost": 4
        }),
        new StarSignBase(63, <StarSignModel>{
            "index": 63,
            "name": new GameText("C._Shanti_Minor"),
            "bonuses": [
                new GameText("+20%_Sailing_SPD")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 443,
            "y": 173,
            "interfaceRow": 63,
            "previousRequired": 62,
            "cost": 4
        }),
        new StarSignBase(64, <StarSignModel>{
            "index": 64,
            "name": new GameText("Muscle_Magnus"),
            "bonuses": [
                new GameText("+50_STR")
            ],
            "keys": [
                "STR"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 459,
            "y": 392,
            "interfaceRow": 64,
            "previousRequired": 0,
            "cost": 1
        }),
        new StarSignBase(65, <StarSignModel>{
            "index": 65,
            "name": new GameText("Cropiovo_Minor"),
            "bonuses": [
                new GameText("+3%_Crop_Evo"),
                new GameText("chance_per_Farming_LV")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 347,
            "y": 338,
            "interfaceRow": 65,
            "previousRequired": 64,
            "cost": 2
        }),
        new StarSignBase(66, <StarSignModel>{
            "index": 66,
            "name": new GameText("Fabarmi"),
            "bonuses": [
                new GameText("+20%_Farming_EXP")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 308,
            "y": 364,
            "interfaceRow": 66,
            "previousRequired": 65,
            "cost": 2
        }),
        new StarSignBase(67, <StarSignModel>{
            "index": 67,
            "name": new GameText("O.G._Signalais"),
            "bonuses": [
                new GameText("+15%_OG_Chance")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 183,
            "y": 353,
            "interfaceRow": 67,
            "previousRequired": 66,
            "cost": 2
        }),
        new StarSignBase(68, <StarSignModel>{
            "index": 68,
            "name": new GameText("Lightspeed_Frog"),
            "bonuses": [
                new GameText("+50_AGI")
            ],
            "keys": [
                "AGI"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 127,
            "y": 292,
            "interfaceRow": 68,
            "previousRequired": 67,
            "cost": 3
        }),
        new StarSignBase(69, <StarSignModel>{
            "index": 69,
            "name": new GameText("Beanbie_Major"),
            "bonuses": [
                new GameText("+20%_Golden_Food"),
                new GameText("bonuses")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 145,
            "y": 233,
            "interfaceRow": 69,
            "previousRequired": 68,
            "cost": 3
        }),
        new StarSignBase(70, <StarSignModel>{
            "index": 70,
            "name": new GameText("Damarian_Major"),
            "bonuses": [
                new GameText("+25%_Total_Damage")
            ],
            "keys": [
                "PctDmg"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 26,
            "y": 180,
            "interfaceRow": 70,
            "previousRequired": 69,
            "cost": 4
        }),
        new StarSignBase(71, <StarSignModel>{
            "index": 71,
            "name": new GameText("Lotto_Larrinald"),
            "bonuses": [
                new GameText("+50_LUK")
            ],
            "keys": [
                "LUK"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 109,
            "y": 107,
            "interfaceRow": 71,
            "previousRequired": 70,
            "cost": 5
        }),
        new StarSignBase(72, <StarSignModel>{
            "index": 72,
            "name": new GameText("Intellostooge"),
            "bonuses": [
                new GameText("+50_WIS")
            ],
            "keys": [
                "WIS"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 190,
            "y": 194,
            "interfaceRow": 72,
            "previousRequired": 69,
            "cost": 4
        }),
        new StarSignBase(73, <StarSignModel>{
            "index": 73,
            "name": new GameText("S._Tealio"),
            "bonuses": [
                new GameText("+12%_Ninja_Twin"),
                new GameText("Stealth")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 250,
            "y": 322,
            "interfaceRow": 73,
            "previousRequired": 65,
            "cost": 3
        }),
        new StarSignBase(74, <StarSignModel>{
            "index": 74,
            "name": new GameText("Sneekee_E._X."),
            "bonuses": [
                new GameText("+15%_Sneaking_EXP")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 293,
            "y": 269,
            "interfaceRow": 74,
            "previousRequired": 73,
            "cost": 3
        }),
        new StarSignBase(75, <StarSignModel>{
            "index": 75,
            "name": new GameText("Jadaciussi"),
            "bonuses": [
                new GameText("+10%_Jade_Gain"),
                new GameText("(Multiplicative!)")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 385,
            "y": 233,
            "interfaceRow": 75,
            "previousRequired": 74,
            "cost": 3
        }),
        new StarSignBase(76, <StarSignModel>{
            "index": 76,
            "name": new GameText("Druipi_Major"),
            "bonuses": [
                new GameText("+12%_Drop_Rate")
            ],
            "keys": [
                "Drop"
            ],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 283,
            "y": 207,
            "interfaceRow": 76,
            "previousRequired": 75,
            "cost": 4
        }),
        new StarSignBase(77, <StarSignModel>{
            "index": 77,
            "name": new GameText("Sumo_Magno"),
            "bonuses": [
                new GameText("+20%_Summoning_EXP")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 227,
            "y": 137,
            "interfaceRow": 77,
            "previousRequired": 76,
            "cost": 4
        }),
        new StarSignBase(78, <StarSignModel>{
            "index": 78,
            "name": new GameText("Killian_Maximus"),
            "bonuses": [
                new GameText("+3%_Multikill_Per_Tier")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 305,
            "y": 87,
            "interfaceRow": 78,
            "previousRequired": 77,
            "cost": 5
        }),
        new StarSignBase(79, <StarSignModel>{
            "index": 79,
            "name": new GameText("Seraph_Cosmos"),
            "bonuses": [
                new GameText("All_characters_now_get"),
                new GameText("1.10x_Star_Sign_bonuses"),
                new GameText("per_20_Summoning_LV")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 474,
            "y": 188,
            "interfaceRow": 79,
            "previousRequired": 75,
            "cost": 11
        }),
        new StarSignBase(80, <StarSignModel>{
            "index": 80,
            "name": new GameText("Glimmer_of_Beyond"),
            "bonuses": [
                new GameText("This_star_sign_is"),
                new GameText("unreachable_for_now...")
            ],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 679,
            "y": 344,
            "interfaceRow": 80,
            "previousRequired": 64,
            "cost": 999
        }),
        new StarSignBase(81, <StarSignModel>{
            "index": 81,
            "name": new GameText("Fillerz48"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 859,
            "y": 386,
            "interfaceRow": 81,
            "previousRequired": 80,
            "cost": 999
        }),
        new StarSignBase(82, <StarSignModel>{
            "index": 82,
            "name": new GameText("Fillerz49"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 891,
            "y": 290,
            "interfaceRow": 82,
            "previousRequired": 81,
            "cost": 999
        }),
        new StarSignBase(83, <StarSignModel>{
            "index": 83,
            "name": new GameText("Fillerz50"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 813,
            "y": 321,
            "interfaceRow": 83,
            "previousRequired": 84,
            "cost": 999
        }),
        new StarSignBase(84, <StarSignModel>{
            "index": 84,
            "name": new GameText("Fillerz51"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 749,
            "y": 276,
            "interfaceRow": 84,
            "previousRequired": 80,
            "cost": 999
        }),
        new StarSignBase(85, <StarSignModel>{
            "index": 85,
            "name": new GameText("Fillerz52"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 855,
            "y": 234,
            "interfaceRow": 85,
            "previousRequired": 84,
            "cost": 999
        }),
        new StarSignBase(86, <StarSignModel>{
            "index": 86,
            "name": new GameText("Fillerz53"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 898,
            "y": 133,
            "interfaceRow": 86,
            "previousRequired": 85,
            "cost": 999
        }),
        new StarSignBase(87, <StarSignModel>{
            "index": 87,
            "name": new GameText("Fillerz54"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 879,
            "y": 77,
            "interfaceRow": 87,
            "previousRequired": 86,
            "cost": 999
        }),
        new StarSignBase(88, <StarSignModel>{
            "index": 88,
            "name": new GameText("Fillerz55"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 813,
            "y": 108,
            "interfaceRow": 88,
            "previousRequired": 85,
            "cost": 999
        }),
        new StarSignBase(89, <StarSignModel>{
            "index": 89,
            "name": new GameText("Fillerz56"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 751,
            "y": 79,
            "interfaceRow": 89,
            "previousRequired": 88,
            "cost": 999
        }),
        new StarSignBase(90, <StarSignModel>{
            "index": 90,
            "name": new GameText("Fillerz57"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 709,
            "y": 160,
            "interfaceRow": 90,
            "previousRequired": 88,
            "cost": 999
        }),
        new StarSignBase(91, <StarSignModel>{
            "index": 91,
            "name": new GameText("Fillerz58"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 657,
            "y": 104,
            "interfaceRow": 91,
            "previousRequired": 90,
            "cost": 999
        }),
        new StarSignBase(92, <StarSignModel>{
            "index": 92,
            "name": new GameText("Fillerz59"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 701,
            "y": 235,
            "interfaceRow": 92,
            "previousRequired": 90,
            "cost": 999
        }),
        new StarSignBase(93, <StarSignModel>{
            "index": 93,
            "name": new GameText("Fillerz32"),
            "bonuses": [],
            "keys": [],
            "startsUnlocked": false,
            "candyHours": undefined,
            "candy": [],
            "dropItem": undefined,
            "dropOneIn": undefined,
            "x": 618,
            "y": 247,
            "interfaceRow": 93,
            "previousRequired": 92,
            "cost": 999
        })    
]
}
