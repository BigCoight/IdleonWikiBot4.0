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
            "effect": new GameText("+{_Base_Damage"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_Dmg"),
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
            "effect": new GameText("+{_Base_Defence"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_Def"),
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
            "effect": new GameText("+{%_Total_Accuracy"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{%_Acc"),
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
            "effect": new GameText("+{%_Mining_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Min_EXP"),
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
            "effect": new GameText("+{%_Fishing_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Fish_EXP"),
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
            "effect": new GameText("+{%_Sample_Size"),
            "scaling": {
                "func": "decay",
                "x1": 4,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Size"),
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
            "effect": new GameText("+{%_AFK_Gains_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 4,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Rate"),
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
            "effect": new GameText("+{_Cap_for_all_Liquids"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{_Cap"),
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
            "effect": new GameText("+{%_Multikill_per_Tier"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Multikill"),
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
            "effect": new GameText("+{%_Catching_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Catch_EXP"),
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
            "effect": new GameText("+{%_Cash_from_Mobs"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Cash"),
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
            "effect": new GameText("+{%_Cash_from_Mobs"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Cash"),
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
            "effect": new GameText("+{%_Class_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("+{%_Shiny_Chance"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Chance"),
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
            "effect": new GameText("+{%_Trapping_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Trap_EXP"),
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
            "effect": new GameText("+{_Starting_TD_Pts"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_Worship_Pts"),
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
            "effect": new GameText("+{_Tab_1_Talent_Pt"),
            "scaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 10
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+1_Pt_per_10_LVs"),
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
            "effect": new GameText("+{_Weapon_Power"),
            "scaling": {
                "func": "add",
                "x1": 0.07,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_Wep_POW"),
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
            "effect": new GameText("+{%_Skill_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("+{_Base_STR"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_STR"),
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
            "effect": new GameText("+{_Base_AGI"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_AGI"),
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
            "effect": new GameText("+{_Base_WIS"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_WIS"),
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
            "effect": new GameText("+{_Base_LUK"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("_"),
            "lvlUpText": new GameText("+{_LUK"),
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
            "effect": new GameText("}x_Trapping_Critters"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Critters"),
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
            "effect": new GameText("}x_Worship_Souls"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Souls"),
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
            "effect": new GameText("+{%_Refinery_Speed"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Speed"),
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
            "effect": new GameText("+{%_Forge_Capacity"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Cap"),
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
            "effect": new GameText("+{%_Drop_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Drop"),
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
            "effect": new GameText("}x_Cooking_Speed"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Cook_SPD"),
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
            "effect": new GameText("+{%_Lab_EXP_gain"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("+{%_Breed_Mob_DMG"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_DMG"),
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
            "effect": new GameText("+{%_Nugget_Regen"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Regen"),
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
            "effect": new GameText("+{%_Artifact_Find"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Chance"),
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
            "effect": new GameText("+{%_Sailing_Loot"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Loot"),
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
            "effect": new GameText("+{%_W_Ess_gain"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_W_Ess"),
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
            "effect": new GameText("+{%_Jade_gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Jade"),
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
            "effect": new GameText("+{%_Farming_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("+{%_Divinity_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("}x_Villager_XP_multi"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_XP_multi"),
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
            "effect": new GameText("+{%_Gold_Ball_Gain"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Balls"),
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
            "effect": new GameText("+{%_Deathbringer_Bones"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Bones"),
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
            "effect": new GameText("+{%_Equinox_Fill_Rate"),
            "scaling": {
                "func": "add",
                "x1": 0.75,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Fill_Rate"),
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
            "effect": new GameText("+{%_Monument_AFK"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_AFK"),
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
            "effect": new GameText("}x_Sigil_EXP_gains"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Sigil_EXP"),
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
            "effect": new GameText("+{%_Construction_Build"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Build_Rate"),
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
            "effect": new GameText("+{%_Burger"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Burger"),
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
            "effect": new GameText("+{%_Total_Damage"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Damage"),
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
            "effect": new GameText("+{%_Windwalker_Dust"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Dust"),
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
            "effect": new GameText("}x_Medallion_Chance"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Chance"),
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
            "effect": new GameText("}x_Breedability_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Breed_Rate"),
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
            "effect": new GameText("+{%_Arcane_Tachyons"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Tachyons"),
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
            "effect": new GameText("+{%_Emperor_Bonuses"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Bonus"),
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
            "effect": new GameText("+{%_Sneaking_XP_multi"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_XP_multi"),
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
            "effect": new GameText("}x_Summon_XP_multi"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_XP_multi"),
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
            "effect": new GameText("+{%_Prisma_Bonuses"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Bonus"),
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
            "effect": new GameText("}x_Spelunking_Amber"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Amber"),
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
            "effect": new GameText("+{%_Spelunk_XP_multi"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_XP_multi"),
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
            "effect": new GameText("+{%_Daily_Coral"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Coral"),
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
            "effect": new GameText("+{%_Palette_Luck"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Luck"),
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
            "effect": new GameText("+{%_Meritocracy_Bonus"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Bonus"),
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
            "effect": new GameText("+{%_Class_XP_multi"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_XP_multi"),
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
            "effect": new GameText("+{%_Kruk_Bubble_LVs"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Bubble_LV"),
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
            "effect": new GameText("}x_Minehead_Currency"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Currency"),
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
            "effect": new GameText("}x_Research_XP"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_XP"),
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
            "effect": new GameText("+{%_Megacrop_Chance"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Chance"),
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
            "effect": new GameText("+{%_New_Crown_Chance"),
            "scaling": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Chance"),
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
            "effect": new GameText("+{%_Artifact_Find"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Chance"),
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
            "effect": new GameText("}x_Sushi_Bucks"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Bucks"),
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
            "effect": new GameText("}x_Fountain_Speed"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Fill_Spd"),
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
            "effect": new GameText("+{%_Cook_Mastery_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_EXP"),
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
            "effect": new GameText("+{%_Kingdom_Resources"),
            "scaling": {
                "func": "decay",
                "x1": 6,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Resources"),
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
            "effect": new GameText("+{%_Marble_Drop_Rate"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("+{%_Marble_DR"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        }),
        new ArcadeBonusRowBase(72, <ArcadeBonusRowModel>{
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
            "effect": new GameText("}x_Jelly_Bloodcells"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Bloodcells"),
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
            "effect": new GameText("}x_hourly_Lumi_Gain"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Lumi_Gains"),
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
            "effect": new GameText("}x_Mining_EXP_Gain"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Mining_EXP"),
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
            "effect": new GameText("}x_Mining_Efficiency"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Mining_Eff"),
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
            "effect": new GameText("}x_Ore_Muncher_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "type": new GameText("%"),
            "lvlUpText": new GameText("}x_Muncher_XP"),
            "costToMax": 284977,
            "costToMaxReduced": 170991
        })    
]
}
