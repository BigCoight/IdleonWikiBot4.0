import { AtomRuleSourceModel } from '../model/atomRuleSourceModel';
import { AtomRulesModel } from '../model/atomRulesModel';

export class AtomRulesBase { constructor(public index: number, public data: AtomRulesModel) { } }



export const initAtomRulesFacts = () => {
    return [    
        new AtomRulesBase(0, <AtomRulesModel>{
            "available": 11,
            "opens": [
                {
                    "block": "Windwalker",
                    "bonus": "CompassBonus",
                    "number": 47,
                    "times": 1
                },
                {
                    "block": "Windwalker",
                    "bonus": "CompassBonus",
                    "number": 58,
                    "times": 1
                },
                {
                    "block": "JellyOperation",
                    "bonus": "RoG_BonusQTY",
                    "number": 17,
                    "times": 1
                },
                {
                    "block": "Minehead",
                    "bonus": "BonusQTY",
                    "number": 7,
                    "times": 1
                },
                {
                    "block": "SushiStuff",
                    "bonus": "RoG_BonusQTY",
                    "number": 22,
                    "times": 1
                },
                {
                    "block": "MenagerieStuff",
                    "bonus": "UnlockOwned",
                    "number": 16,
                    "times": 1
                }
            ],
            "maxBase": 20,
            "maxSources": [
                {
                    "block": "GamingStatType",
                    "bonus": "SuperBitType",
                    "number": 23,
                    "times": 10
                },
                {
                    "block": "Windwalker",
                    "bonus": "CompassBonus",
                    "number": 53,
                    "times": 1
                },
                {
                    "block": "Summoning",
                    "bonus": "EventShopOwned",
                    "number": 28,
                    "times": 20
                },
                {
                    "block": "MenagerieStuff",
                    "bonus": "BoostQTY",
                    "number": 17,
                    "times": 1
                }
            ]
        })    
]
}
