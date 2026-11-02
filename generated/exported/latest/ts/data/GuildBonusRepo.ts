import { GameText } from '../model/gameText';
import { GuildBonusModel } from '../model/guildBonusModel';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class GuildBonusBase { constructor(public index: number, public data: GuildBonusModel) { } }



export const initGuildBonusRepo = () => {
    return [    
        new GuildBonusBase(0, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 700,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Guild_Gifts"),
            "xPos": 194,
            "yPos": 401,
            "bonus": new GameText("+{%_chance_for_an_extra_Guild_Gift_to_be_added_to_your..."),
            "scaling": {
                "func": "decay",
                "x1": 700,
                "x2": 100
            },
            "maxLevel": 100,
            "reqIndex": 0,
            "reqLevel": 0,
            "gpBaseCost": 10,
            "gpIncrease": 40
        }),
        new GuildBonusBase(1, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Stat_Runes"),
            "xPos": 110,
            "yPos": 395,
            "bonus": new GameText("+{_Total_All_Stats"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60
        }),
        new GuildBonusBase(2, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Rucksack"),
            "xPos": 115,
            "yPos": 329,
            "bonus": new GameText("+{%_Total_Carry_Cap"),
            "scaling": {
                "func": "decay",
                "x1": 70,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 1,
            "reqLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70
        }),
        new GuildBonusBase(3, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Power_of_Pow"),
            "xPos": 90,
            "yPos": 265,
            "bonus": new GameText("+{_Weapon_Power"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 2,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80
        }),
        new GuildBonusBase(4, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("REM_Fighting"),
            "xPos": 98,
            "yPos": 201,
            "bonus": new GameText("+{%_Fight_AFK_gain_rate"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 3,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90
        }),
        new GuildBonusBase(5, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Make_or_Break"),
            "xPos": 98,
            "yPos": 137,
            "bonus": new GameText("+{%_Production_Rate_in_Town_Skills"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 4,
            "reqLevel": 10,
            "gpBaseCost": 30,
            "gpIncrease": 100
        }),
        new GuildBonusBase(6, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Multi_Tool"),
            "xPos": 160,
            "yPos": 265,
            "bonus": new GameText("+{%_Total_Skill_Efficiency"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 2,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80
        }),
        new GuildBonusBase(7, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sleepy_Skiller"),
            "xPos": 167,
            "yPos": 201,
            "bonus": new GameText("+{%_Skill_AFK_gain_rate"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 6,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90
        }),
        new GuildBonusBase(8, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Coin_Supercharger"),
            "xPos": 167,
            "yPos": 137,
            "bonus": new GameText("+{%_Cash_for_each_world_you've_reached"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 20
            },
            "maxLevel": 100,
            "reqIndex": 7,
            "reqLevel": 5,
            "gpBaseCost": 30,
            "gpIncrease": 120
        }),
        new GuildBonusBase(9, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bonus_GP_for_small_guilds"),
            "xPos": 194,
            "yPos": 335,
            "bonus": new GameText("+}%_GP_earned_if_your_guild_has_]_members_or_less..."),
            "scaling": {
                "func": "decay",
                "x1": 200,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 10,
            "gpIncrease": 10
        }),
        new GuildBonusBase(10, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Gold_Charm"),
            "xPos": 284,
            "yPos": 395,
            "bonus": new GameText("+{%_Total_Drop_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60
        }),
        new GuildBonusBase(11, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Star_Dazzle"),
            "xPos": 270,
            "yPos": 329,
            "bonus": new GameText("+{_Star_Talent_Points"),
            "scaling": {
                "func": "decay",
                "x1": 120,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 10,
            "reqLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70
        }),
        new GuildBonusBase(12, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("C2_Card_Spotter"),
            "xPos": 238,
            "yPos": 265,
            "bonus": new GameText("+{%_Card_Drop_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 11,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80
        }),
        new GuildBonusBase(13, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 16,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bestone"),
            "xPos": 232,
            "yPos": 201,
            "bonus": new GameText("+{%_Stone_Upgrade_Success_chance"),
            "scaling": {
                "func": "decay",
                "x1": 16,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 12,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90
        }),
        new GuildBonusBase(14, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 120,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Skilley_Skillet"),
            "xPos": 232,
            "yPos": 137,
            "bonus": new GameText("+{%_Skill_EXP_for_all_skills"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 120
            },
            "maxLevel": 200,
            "reqIndex": 13,
            "reqLevel": 5,
            "gpBaseCost": 40,
            "gpIncrease": 150
        }),
        new GuildBonusBase(15, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 28,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Craps"),
            "xPos": 305,
            "yPos": 265,
            "bonus": new GameText("+{%_chance_to_get_an_AFK_Reroll"),
            "scaling": {
                "func": "decay",
                "x1": 28,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 11,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80
        }),
        new GuildBonusBase(16, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 26,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Anotha_One"),
            "xPos": 296,
            "yPos": 201,
            "bonus": new GameText("+{%_chance_for_2x_EXP_when_claiming_AFK"),
            "scaling": {
                "func": "decay",
                "x1": 26,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 15,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90
        }),
        new GuildBonusBase(17, <GuildBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wait_A_Minute"),
            "xPos": 296,
            "yPos": 137,
            "bonus": new GameText("+{%_Nothing_Yet"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "maxLevel": 0,
            "reqIndex": 16,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80
        })    
]
}
