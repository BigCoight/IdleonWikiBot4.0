import { CoralRulesModel } from '../model/coralRulesModel';
import { KidBonusModel } from '../model/kidBonusModel';

export class CoralRulesBase { constructor(public index: number, public data: CoralRulesModel) { } }



export const initCoralRulesFacts = () => {
    return [    
        new CoralRulesBase(0, <CoralRulesModel>{
            "kidBase": 10000000,
            "kidPositionGrowth": 6,
            "kidLevelGrowth": [
                1.1,
                1.25,
                1.1,
                1.1,
                1.1,
                1.1,
                1.13,
                1.13,
                1.13,
                1.13,
                1.85,
                1.85
            ],
            "kidCostBases": [
                10000000,
                60000000,
                360000000,
                2160000000,
                12960000000,
                77760000000,
                1,
                9,
                121,
                2197,
                28561,
                759375
            ],
            "kidBonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 10,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "linear",
                    "per": 10,
                    "most": undefined,
                    "half": undefined
                },
                {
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
                    "kind": "linear",
                    "per": 2,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 20,
                        "x2": 25,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "curve",
                    "per": undefined,
                    "most": 20,
                    "half": 25
                },
                {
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
                    "kind": "linear",
                    "per": 1,
                    "most": undefined,
                    "half": undefined
                },
                {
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
                    "kind": "linear",
                    "per": 2,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 100,
                        "x2": 40,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "curve",
                    "per": undefined,
                    "most": 100,
                    "half": 40
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 100,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "linear",
                    "per": 100,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 10,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "linear",
                    "per": 10,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 50,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "linear",
                    "per": 50,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 125,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "kind": "curve",
                    "per": undefined,
                    "most": 125,
                    "half": 100
                },
                {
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
                    "kind": "linear",
                    "per": 5,
                    "most": undefined,
                    "half": undefined
                },
                {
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
                    "kind": "linear",
                    "per": 1,
                    "most": undefined,
                    "half": undefined
                }
            ],
            "kidUnlockLevels": [
                0,
                600,
                900,
                1200,
                1500,
                1750,
                500,
                3000,
                5000,
                8000,
                10000,
                12000,
                15000,
                20000
            ],
            "kidFirstCost": 20000000,
            "kidFirstChance": 0.1,
            "kidSingularityFrom": 6,
            "shrineLevels": 100,
            "bonusFrom": 200,
            "dancingCurrencies": [
                "Reef_Coral",
                "Vibrant_Coral",
                "Glowing_Coral",
                "Char_Coral",
                "Neon_Coral",
                "Aegean_Coral",
                "Gilded_Coral",
                "Twisted_Coral",
                "Eternal_Coral"
            ]
        })    
]
}
