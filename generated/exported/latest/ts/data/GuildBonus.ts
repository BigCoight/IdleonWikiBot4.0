import { GameText } from '../model/gameText';
import { GuildBonusRowModel } from '../model/guildBonusRowModel';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class GuildBonusRowBase { constructor(public index: number, public data: GuildBonusRowModel) { } }



export const initGuildBonus = () => {
    return [    
        new GuildBonusRowBase(0, <GuildBonusRowModel>{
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
            "name": new GameText("Guild Gifts"),
            "xPos": 194,
            "yPos": 401,
            "bonus": new GameText("+{% chance for an extra Guild Gift to be added to your..."),
            "scaling": {
                "func": "decay",
                "x1": 700,
                "x2": 100
            },
            "maxLevel": 100,
            "reqIndex": 0,
            "reqLevel": 0,
            "gpBaseCost": 10,
            "gpIncrease": 40,
            "continued": "...Storage Chest every week.",
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(1, <GuildBonusRowModel>{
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
            "name": new GameText("Stat Runes"),
            "xPos": 110,
            "yPos": 395,
            "bonus": new GameText("+{ Total All Stats"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(2, <GuildBonusRowModel>{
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
            "bonus": new GameText("+{% Total Carry Cap"),
            "scaling": {
                "func": "decay",
                "x1": 70,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 1,
            "reqLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(3, <GuildBonusRowModel>{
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
            "name": new GameText("Power of Pow"),
            "xPos": 90,
            "yPos": 265,
            "bonus": new GameText("+{ Weapon Power"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 2,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(4, <GuildBonusRowModel>{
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
            "name": new GameText("REM Fighting"),
            "xPos": 98,
            "yPos": 201,
            "bonus": new GameText("+{% Fight AFK gain rate"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 3,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(5, <GuildBonusRowModel>{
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
            "name": new GameText("Make or Break"),
            "xPos": 98,
            "yPos": 137,
            "bonus": new GameText("+{% Production Rate in Town Skills"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 4,
            "reqLevel": 10,
            "gpBaseCost": 30,
            "gpIncrease": 100,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(6, <GuildBonusRowModel>{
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
            "name": new GameText("Multi Tool"),
            "xPos": 160,
            "yPos": 265,
            "bonus": new GameText("+{% Total Skill Efficiency"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 2,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(7, <GuildBonusRowModel>{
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
            "name": new GameText("Sleepy Skiller"),
            "xPos": 167,
            "yPos": 201,
            "bonus": new GameText("+{% Skill AFK gain rate"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 6,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(8, <GuildBonusRowModel>{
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
            "name": new GameText("Coin Supercharger"),
            "xPos": 167,
            "yPos": 137,
            "bonus": new GameText("+{% Cash for each world you've reached"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 20
            },
            "maxLevel": 100,
            "reqIndex": 7,
            "reqLevel": 5,
            "gpBaseCost": 30,
            "gpIncrease": 120,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(9, <GuildBonusRowModel>{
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
            "name": new GameText("Bonus GP for small guilds"),
            "xPos": 194,
            "yPos": 335,
            "bonus": new GameText("+}% GP earned if your guild has ] members or less..."),
            "scaling": {
                "func": "decay",
                "x1": 200,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 10,
            "gpIncrease": 10,
            "continued": "...Upgrading this DECREASES the bonus % GP, but raises the Cap",
            "inverseOf": 100,
            "membersFrom": 10
        }),
        new GuildBonusRowBase(10, <GuildBonusRowModel>{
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
            "name": new GameText("Gold Charm"),
            "xPos": 284,
            "yPos": 395,
            "bonus": new GameText("+{% Total Drop Rate"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 0,
            "reqLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(11, <GuildBonusRowModel>{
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
            "name": new GameText("Star Dazzle"),
            "xPos": 270,
            "yPos": 329,
            "bonus": new GameText("+{ Star Talent Points"),
            "scaling": {
                "func": "decay",
                "x1": 120,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 10,
            "reqLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(12, <GuildBonusRowModel>{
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
            "name": new GameText("C2 Card Spotter"),
            "xPos": 238,
            "yPos": 265,
            "bonus": new GameText("+{% Card Drop Rate"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 11,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(13, <GuildBonusRowModel>{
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
            "bonus": new GameText("+{% Stone Upgrade Success chance"),
            "scaling": {
                "func": "decay",
                "x1": 16,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 12,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(14, <GuildBonusRowModel>{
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
            "name": new GameText("Skilley Skillet"),
            "xPos": 232,
            "yPos": 137,
            "bonus": new GameText("+{% Skill EXP for all skills"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 120
            },
            "maxLevel": 200,
            "reqIndex": 13,
            "reqLevel": 5,
            "gpBaseCost": 40,
            "gpIncrease": 150,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(15, <GuildBonusRowModel>{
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
            "bonus": new GameText("+{% chance to get an AFK Reroll"),
            "scaling": {
                "func": "decay",
                "x1": 28,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 11,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(16, <GuildBonusRowModel>{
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
            "name": new GameText("Anotha One"),
            "xPos": 296,
            "yPos": 201,
            "bonus": new GameText("+{% chance for 2x EXP when claiming AFK"),
            "scaling": {
                "func": "decay",
                "x1": 26,
                "x2": 50
            },
            "maxLevel": 50,
            "reqIndex": 15,
            "reqLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusRowBase(17, <GuildBonusRowModel>{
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
            "name": new GameText("Wait A Minute"),
            "xPos": 296,
            "yPos": 137,
            "bonus": new GameText("+{% Nothing Yet"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "maxLevel": 0,
            "reqIndex": 16,
            "reqLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        })    
]
}
