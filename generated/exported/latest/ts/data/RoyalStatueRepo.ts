import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { RoyalStatueModel } from '../model/royalStatueModel';

export class RoyalStatueBase { constructor(public index: number, public data: RoyalStatueModel) { } }



export const initRoyalStatueRepo = () => {
    return [    
        new RoyalStatueBase(0, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 185,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 0,
            "description": new GameText("}千_TOTAL_DAMAGE"),
            "baseBonus": 200,
            "bonusPerLevel": 15,
            "placeholder": false,
            "name": "Heracles the Mighty",
            "restoreItem": "RGshard0",
            "restoreChance": 0.04,
            "enchantItem": "RGenh",
            "enchantChance": 0.03333333333333333,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(1, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 45,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 1,
            "description": new GameText("}千_DROP_RATE"),
            "baseBonus": 50,
            "bonusPerLevel": 5,
            "placeholder": false,
            "name": "Plutus the Prosperous",
            "restoreItem": "RGshard1",
            "restoreChance": 0.02,
            "enchantItem": "RGenh",
            "enchantChance": 0.025,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(2, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "description": new GameText("}千_EXTRA_KILLS"),
            "baseBonus": 30,
            "bonusPerLevel": 3,
            "placeholder": false,
            "name": "Ymir the Frostborne",
            "restoreItem": "RGshard2",
            "restoreChance": 0.01,
            "enchantItem": "RGenh",
            "enchantChance": 0.011111111111111112,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(3, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 280,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "description": new GameText("}千_CLASS_EXP"),
            "baseBonus": 300,
            "bonusPerLevel": 20,
            "placeholder": false,
            "name": "Minerva the Resolute",
            "restoreItem": "RGshard3",
            "restoreChance": 0.004,
            "enchantItem": "RGenh",
            "enchantChance": 0.00625,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(4, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 7,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "description": new GameText("4"),
            "baseBonus": 10,
            "bonusPerLevel": 3,
            "placeholder": true,
            "name": "Hephaestus the Unbroken",
            "restoreItem": "RGshard4",
            "restoreChance": 0.002,
            "enchantItem": "RGenh",
            "enchantChance": 0.003703703703703704,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(5, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 7,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 5,
            "description": new GameText("5"),
            "baseBonus": 10,
            "bonusPerLevel": 3,
            "placeholder": true,
            "name": "Odin the Shrouded",
            "restoreItem": "RGshard5",
            "restoreChance": 0.001,
            "enchantItem": "RGenh",
            "enchantChance": 0.0025,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(6, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 7,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "description": new GameText("6"),
            "baseBonus": 10,
            "bonusPerLevel": 3,
            "placeholder": true,
            "name": "Neptune the Unforgiving",
            "restoreItem": "RGshard6",
            "restoreChance": 0.0004,
            "enchantItem": "RGenh",
            "enchantChance": 0.0017543859649122807,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        }),
        new RoyalStatueBase(7, <RoyalStatueModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 7,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "description": new GameText("7"),
            "baseBonus": 10,
            "bonusPerLevel": 3,
            "placeholder": true,
            "name": undefined,
            "restoreItem": "RGshard7",
            "restoreChance": 0.0001,
            "enchantItem": "RGenh",
            "enchantChance": 0.0013157894736842105,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "itemsPerTry": 1
        })    
]
}
