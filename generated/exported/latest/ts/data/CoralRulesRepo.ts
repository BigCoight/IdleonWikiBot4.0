import { CoralRulesModel } from '../model/coralRulesModel';
import { KidBonusModel } from '../model/kidBonusModel';

export class CoralRulesBase { constructor(public index: number, public data: CoralRulesModel) { } }



export const initCoralRulesRepo = () => {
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
                1.1
            ],
            "kidBonuses": [
                {
                    "kind": "linear",
                    "per": 10,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "kind": "linear",
                    "per": 2,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "kind": "curve",
                    "per": undefined,
                    "most": 20,
                    "half": 25
                },
                {
                    "kind": "linear",
                    "per": 1,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "kind": "linear",
                    "per": 2,
                    "most": undefined,
                    "half": undefined
                },
                {
                    "kind": "curve",
                    "per": undefined,
                    "most": 100,
                    "half": 40
                }
            ],
            "kidUnlockLevels": [
                0,
                600,
                900,
                1250,
                1700,
                2200
            ],
            "kidFirstCost": 20000000,
            "kidFirstChance": 0.1,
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
