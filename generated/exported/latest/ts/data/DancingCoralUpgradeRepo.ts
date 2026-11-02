import { DancingCoralUpgradeModel } from '../model/dancingCoralUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class DancingCoralUpgradeBase { constructor(public index: number, public data: DancingCoralUpgradeModel) { } }



export const initDancingCoralUpgradeRepo = () => {
    return [    
        new DancingCoralUpgradeBase(0, <DancingCoralUpgradeModel>{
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
            "index": 0,
            "cost": 20,
            "bonus": new GameText("+{%_Daily_Reef_Coral"),
            "bonusPerLevel": 2,
            "shrine": new GameText("Woodular_Shrine")
        }),
        new DancingCoralUpgradeBase(1, <DancingCoralUpgradeModel>{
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
            "index": 1,
            "cost": 100,
            "bonus": new GameText("+{%_Spelunking_POW"),
            "bonusPerLevel": 5,
            "shrine": new GameText("Isaccian_Shrine")
        }),
        new DancingCoralUpgradeBase(2, <DancingCoralUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "cost": 250,
            "bonus": new GameText("+{%_Spelunking_Amber_gain"),
            "bonusPerLevel": 3,
            "shrine": new GameText("Crystal_Shrine")
        }),
        new DancingCoralUpgradeBase(3, <DancingCoralUpgradeModel>{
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
            "index": 3,
            "cost": 1000,
            "bonus": new GameText("}x_Class_EXP_gain"),
            "bonusPerLevel": 4,
            "shrine": new GameText("Pantheon_Shrine")
        }),
        new DancingCoralUpgradeBase(4, <DancingCoralUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "cost": 3000,
            "bonus": new GameText("+{%_Research_EXP"),
            "bonusPerLevel": 3,
            "shrine": new GameText("Clover_Shrine")
        }),
        new DancingCoralUpgradeBase(5, <DancingCoralUpgradeModel>{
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
            "index": 5,
            "cost": 25000,
            "bonus": new GameText("+{%_Minehead_DMG潤Money"),
            "bonusPerLevel": 5,
            "shrine": new GameText("Summereading_Shrine")
        }),
        new DancingCoralUpgradeBase(6, <DancingCoralUpgradeModel>{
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
            "index": 6,
            "cost": 500000,
            "bonus": new GameText("+{%_Lumi_Gains"),
            "bonusPerLevel": 1,
            "shrine": new GameText("Crescent_Shrine")
        }),
        new DancingCoralUpgradeBase(7, <DancingCoralUpgradeModel>{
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
            "index": 7,
            "cost": 10000000,
            "bonus": new GameText("+{%_who_knows"),
            "bonusPerLevel": 1,
            "shrine": new GameText("Undead_Shrine")
        }),
        new DancingCoralUpgradeBase(8, <DancingCoralUpgradeModel>{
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
            "index": 8,
            "cost": 250000000,
            "bonus": new GameText("+{%_who_knows"),
            "bonusPerLevel": 1,
            "shrine": new GameText("Primordial_Shrine")
        })    
]
}
