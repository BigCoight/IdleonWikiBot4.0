import { ArcadeBonusModel } from '../model/arcadeBonusModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class ArcadeBonusBase { constructor(public index: number, public data: ArcadeBonusModel) { } }



export const initArcadeBonusRepo = () => {
    return [    
        new ArcadeBonusBase(0, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_Dmg")
        }),
        new ArcadeBonusBase(1, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_Def")
        }),
        new ArcadeBonusBase(2, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Acc")
        }),
        new ArcadeBonusBase(3, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Min_EXP")
        }),
        new ArcadeBonusBase(4, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Fish_EXP")
        }),
        new ArcadeBonusBase(5, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Size")
        }),
        new ArcadeBonusBase(6, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Rate")
        }),
        new ArcadeBonusBase(7, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_Cap")
        }),
        new ArcadeBonusBase(8, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Multikill")
        }),
        new ArcadeBonusBase(9, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Catch_EXP")
        }),
        new ArcadeBonusBase(10, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Cash")
        }),
        new ArcadeBonusBase(11, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Cash")
        }),
        new ArcadeBonusBase(12, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(13, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Chance")
        }),
        new ArcadeBonusBase(14, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Trap_EXP")
        }),
        new ArcadeBonusBase(15, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_Worship_Pts")
        }),
        new ArcadeBonusBase(16, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+1_Pt_per_10_LVs")
        }),
        new ArcadeBonusBase(17, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_Wep_POW")
        }),
        new ArcadeBonusBase(18, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(19, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_STR")
        }),
        new ArcadeBonusBase(20, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_AGI")
        }),
        new ArcadeBonusBase(21, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_WIS")
        }),
        new ArcadeBonusBase(22, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{_LUK")
        }),
        new ArcadeBonusBase(23, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Critters")
        }),
        new ArcadeBonusBase(24, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Souls")
        }),
        new ArcadeBonusBase(25, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Speed")
        }),
        new ArcadeBonusBase(26, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Cap")
        }),
        new ArcadeBonusBase(27, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Drop")
        }),
        new ArcadeBonusBase(28, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Cook_SPD")
        }),
        new ArcadeBonusBase(29, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(30, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_DMG")
        }),
        new ArcadeBonusBase(31, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Regen")
        }),
        new ArcadeBonusBase(32, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Chance")
        }),
        new ArcadeBonusBase(33, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Loot")
        }),
        new ArcadeBonusBase(34, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_W_Ess")
        }),
        new ArcadeBonusBase(35, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Jade")
        }),
        new ArcadeBonusBase(36, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(37, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(38, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_XP_multi")
        }),
        new ArcadeBonusBase(39, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Balls")
        }),
        new ArcadeBonusBase(40, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Bones")
        }),
        new ArcadeBonusBase(41, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Fill_Rate")
        }),
        new ArcadeBonusBase(42, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_AFK")
        }),
        new ArcadeBonusBase(43, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Sigil_EXP")
        }),
        new ArcadeBonusBase(44, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Build_Rate")
        }),
        new ArcadeBonusBase(45, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Burger")
        }),
        new ArcadeBonusBase(46, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Damage")
        }),
        new ArcadeBonusBase(47, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Dust")
        }),
        new ArcadeBonusBase(48, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Chance")
        }),
        new ArcadeBonusBase(49, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Breed_Rate")
        }),
        new ArcadeBonusBase(50, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Tachyons")
        }),
        new ArcadeBonusBase(51, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Bonus")
        }),
        new ArcadeBonusBase(52, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_XP_multi")
        }),
        new ArcadeBonusBase(53, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_XP_multi")
        }),
        new ArcadeBonusBase(54, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Bonus")
        }),
        new ArcadeBonusBase(55, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Amber")
        }),
        new ArcadeBonusBase(56, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_XP_multi")
        }),
        new ArcadeBonusBase(57, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Coral")
        }),
        new ArcadeBonusBase(58, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Luck")
        }),
        new ArcadeBonusBase(59, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Bonus")
        }),
        new ArcadeBonusBase(60, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_XP_multi")
        }),
        new ArcadeBonusBase(61, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Bubble_LV")
        }),
        new ArcadeBonusBase(62, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Currency")
        }),
        new ArcadeBonusBase(63, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_XP")
        }),
        new ArcadeBonusBase(64, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Chance")
        }),
        new ArcadeBonusBase(65, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Chance")
        }),
        new ArcadeBonusBase(66, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Chance")
        }),
        new ArcadeBonusBase(67, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Bucks")
        }),
        new ArcadeBonusBase(68, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Fill_Spd")
        }),
        new ArcadeBonusBase(69, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_EXP")
        }),
        new ArcadeBonusBase(70, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Resources")
        }),
        new ArcadeBonusBase(71, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("+{%_Marble_DR")
        }),
        new ArcadeBonusBase(72, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Bloodcells")
        }),
        new ArcadeBonusBase(73, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Lumi_Gains")
        }),
        new ArcadeBonusBase(74, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Mining_EXP")
        }),
        new ArcadeBonusBase(75, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Mining_Eff")
        }),
        new ArcadeBonusBase(76, <ArcadeBonusModel>{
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
            "lvlUpText": new GameText("}x_Muncher_XP")
        })    
]
}
