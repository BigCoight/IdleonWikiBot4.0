import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ZenithMarketUpgradeModel } from '../model/zenithMarketUpgradeModel';

export class ZenithMarketUpgradeBase { constructor(public index: number, public data: ZenithMarketUpgradeModel) { } }



export const initZenithMarketUpgradeRepo = () => {
    return [    
        new ZenithMarketUpgradeBase(0, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("TRUE_ZEN"),
            "unlockCost": 1,
            "costExponent": 1.14,
            "maxLevel": 250,
            "bonusPerLevel": 2,
            "filler": 1,
            "description": new GameText("}x_higher_bonuses_from_Zenith_Statues")
        }),
        new ZenithMarketUpgradeBase(1, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("KRUK_BUBBLES"),
            "unlockCost": 2,
            "costExponent": 6,
            "maxLevel": 5,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("Adds_a_new_bubble_for_Kattlekruk_to_boost!")
        }),
        new ZenithMarketUpgradeBase(2, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("LAMP_BOOST"),
            "unlockCost": 5,
            "costExponent": 1.09,
            "maxLevel": 200,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_higher_bonuses_from_The_Lamp_in_Caverns")
        }),
        new ZenithMarketUpgradeBase(3, <ZenithMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("DOUBLE_CLUSTER"),
            "unlockCost": 8,
            "costExponent": 1.17,
            "maxLevel": 100,
            "bonusPerLevel": 5,
            "filler": 1,
            "description": new GameText("+{%_chance_for_a_Double_Zenith_Cluster_drop")
        }),
        new ZenithMarketUpgradeBase(4, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("BUBBLE_BOOST"),
            "unlockCost": 15,
            "costExponent": 1.5,
            "maxLevel": 25,
            "bonusPerLevel": 2,
            "filler": 1,
            "description": new GameText("+{_daily_LVs_for_all_Kattlekruk_bubbles")
        }),
        new ZenithMarketUpgradeBase(5, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("SUPER_DUPERS"),
            "unlockCost": 50,
            "costExponent": 1.7,
            "maxLevel": 25,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("Super_Talents_get_+{_more_LVs")
        }),
        new ZenithMarketUpgradeBase(6, <ZenithMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("MOST_GRANDIOSE"),
            "unlockCost": 250,
            "costExponent": 1.25,
            "maxLevel": 50,
            "bonusPerLevel": 4,
            "filler": 1,
            "description": new GameText("}x_Grand_Discovery_Chance_in_Spelunking")
        }),
        new ZenithMarketUpgradeBase(7, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("GIGA_SYMBOLS"),
            "unlockCost": 1000,
            "costExponent": 1.15,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Sneaking_Symbol_success_chance")
        }),
        new ZenithMarketUpgradeBase(8, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("WOOZLE_WUZZLE"),
            "unlockCost": 5000,
            "costExponent": 1.125,
            "maxLevel": 30,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("+{%_EXP_Gain_for_the_Research_skill!")
        }),
        new ZenithMarketUpgradeBase(9, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("CLASSY_GOGO"),
            "unlockCost": 10000,
            "costExponent": 1.115,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Class_EXP_gain")
        }),
        new ZenithMarketUpgradeBase(10, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("KINGDOMERCIAL"),
            "unlockCost": 25000,
            "costExponent": 1.41,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_Resource_gains_for_Royal_Guardian")
        }),
        new ZenithMarketUpgradeBase(11, <ZenithMarketUpgradeModel>{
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
            "name": new GameText("LUMILICIOUS"),
            "unlockCost": 10000000,
            "costExponent": 1.25,
            "maxLevel": 50,
            "bonusPerLevel": 2,
            "filler": 1,
            "description": new GameText("+{%_Lumi/hr_gains_for_the_Menagerie")
        })    
]
}
