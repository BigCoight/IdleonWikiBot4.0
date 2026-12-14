import { ArcadeBonusRowModel } from '../model/arcadeBonusRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class ArcadeBonusRowBase { constructor(public index: number, public data: ArcadeBonusRowModel) { } }



export const initArcadeBonus = () => {
    return [    
        new ArcadeBonusRowBase(0, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Base Damage"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ Dmg"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(1, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{ Base Defence"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ Def"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(2, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Total Accuracy"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{% Acc"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(3, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Mining EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Min EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(4, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Fishing EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Fish EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(5, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Sample Size"),
            "scaling": {
                "func": "decay",
                "x1": 4,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Size"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(6, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% AFK Gains Rate"),
            "scaling": {
                "func": "decay",
                "x1": 4,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Rate"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(7, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{ Cap for all Liquids"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{ Cap"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(8, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Multikill per Tier"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Multikill"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(9, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Catching EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Catch EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(10, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Cash from Mobs"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Cash"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(11, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Cash from Mobs"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Cash"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(12, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Class EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(13, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Shiny Chance"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Chance"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(14, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Trapping EXP"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Trap EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(15, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Starting TD Pts"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ Worship Pts"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(16, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 10,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{ Tab 1 Talent Pt"),
            "scaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 10
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+1 Pt per 10 LVs"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(17, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.07,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{ Weapon Power"),
            "scaling": {
                "func": "add",
                "x1": 0.07,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ Wep POW"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(18, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Skill EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(19, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Base STR"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ STR"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(20, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Base AGI"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ AGI"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(21, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Base WIS"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ WIS"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(22, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{ Base LUK"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText(""),
            "lvlUpText": new GameText("+{ LUK"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(23, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Trapping Critters"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Critters"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(24, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Worship Souls"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Souls"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(25, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Refinery Speed"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Speed"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(26, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Forge Capacity"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Cap"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(27, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Drop Rate"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Drop"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(28, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Cooking Speed"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Cook SPD"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(29, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Lab EXP gain"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(30, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Breed Mob DMG"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% DMG"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(31, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Nugget Regen"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Regen"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(32, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Artifact Find"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Chance"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(33, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Sailing Loot"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Loot"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(34, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% W Ess gain"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% W Ess"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(35, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Jade gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Jade"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(36, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Farming EXP"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(37, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Divinity EXP"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(38, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Villager XP multi"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x XP multi"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(39, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{% Gold Ball Gain"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Balls"),
            "costToMax": 15350,
            "costToMaxReduced": 9210
        }),
        new ArcadeBonusRowBase(40, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{% Deathbringer Bones"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Bones"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(41, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Equinox Fill Rate"),
            "scaling": {
                "func": "add",
                "x1": 0.75,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Fill Rate"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(42, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Monument AFK"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% AFK"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(43, <ArcadeBonusRowModel>{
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
            "effect": new GameText("}x Sigil EXP gains"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Sigil EXP"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(44, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Construction Build"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Build Rate"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(45, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{% Burger"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Burger"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(46, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Total Damage"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Damage"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(47, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{% Windwalker Dust"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Dust"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(48, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Medallion Chance"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Chance"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(49, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Breedability Rate"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Breed Rate"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(50, <ArcadeBonusRowModel>{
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
            "effect": new GameText("+{% Arcane Tachyons"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Tachyons"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(51, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Emperor Bonuses"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Bonus"),
            "costToMax": 55201,
            "costToMaxReduced": 33121
        }),
        new ArcadeBonusRowBase(52, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Sneaking XP multi"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% XP multi"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(53, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Summon XP multi"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x XP multi"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(54, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Prisma Bonuses"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Bonus"),
            "costToMax": 55201,
            "costToMaxReduced": 33121
        }),
        new ArcadeBonusRowBase(55, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Spelunking Amber"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Amber"),
            "costToMax": 210735,
            "costToMaxReduced": 126443
        }),
        new ArcadeBonusRowBase(56, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Spelunk XP multi"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% XP multi"),
            "costToMax": 210735,
            "costToMaxReduced": 126443
        }),
        new ArcadeBonusRowBase(57, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Daily Coral"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Coral"),
            "costToMax": 210735,
            "costToMaxReduced": 126443
        }),
        new ArcadeBonusRowBase(58, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Palette Luck"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Luck"),
            "costToMax": 210735,
            "costToMaxReduced": 126443
        }),
        new ArcadeBonusRowBase(59, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Meritocracy Bonus"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Bonus"),
            "costToMax": 210735,
            "costToMaxReduced": 126443
        }),
        new ArcadeBonusRowBase(60, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Class XP multi"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% XP multi"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(61, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Kruk Bubble LVs"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Bubble LV"),
            "costToMax": 32457,
            "costToMaxReduced": 19472
        }),
        new ArcadeBonusRowBase(62, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Minehead Currency"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Currency"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(63, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Research XP"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x XP"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(64, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Megacrop Chance"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Chance"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(65, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% New Crown Chance"),
            "scaling": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Chance"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(66, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Artifact Find"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Chance"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(67, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Sushi Bucks"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Bucks"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(68, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Fountain Speed"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Fill Spd"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(69, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Cook Mastery EXP"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% EXP"),
            "costToMax": 139478,
            "costToMaxReduced": 83683
        }),
        new ArcadeBonusRowBase(70, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Kingdom Resources"),
            "scaling": {
                "func": "decay",
                "x1": 6,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Resources"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(71, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("+{% Marble Drop Rate"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{% Marble DR"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(72, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Jelly Bloodcells"),
            "scaling": {
                "func": "decay",
                "x1": 5,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Bloodcells"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(73, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x hourly Lumi Gain"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Lumi Gains"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(74, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Mining EXP Gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Mining EXP"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(75, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Mining Efficiency"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Mining Eff"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(76, <ArcadeBonusRowModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "effect": new GameText("}x Ore Muncher EXP"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x Muncher XP"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        })    
]
}
