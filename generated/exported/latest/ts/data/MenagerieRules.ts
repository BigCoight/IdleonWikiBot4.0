import { MaxLevelRuleModel } from '../model/maxLevelRuleModel';
import { MenagerieCostGrowthGroupModel } from '../model/menagerieCostGrowthGroupModel';
import { MenagerieRulesRowModel } from '../model/menagerieRulesRowModel';
import { TowerMaxModel } from '../model/towerMaxModel';
import { VaultMaxModel } from '../model/vaultMaxModel';

export class MenagerieRulesRowBase { constructor(public index: number, public data: MenagerieRulesRowModel) { } }



export const initMenagerieRules = () => {
    return [    
        new MenagerieRulesRowBase(0, <MenagerieRulesRowModel>{
            "rules": {
                "CoralReef.MaxLevel": {
                    "base": 12,
                    "sources": [
                        {
                            "block": "MenagerieStuff",
                            "bonus": "UnlockOwned",
                            "number": 9,
                            "times": 3,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": 3
                },
                "Breeding.ShinyLevel": {
                    "base": 20,
                    "sources": [
                        {
                            "block": "MenagerieStuff",
                            "bonus": "UnlockOwned",
                            "number": 11,
                            "times": 10,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                }
            },
            "vault": undefined,
            "towers": [],
            "groups": [
                {
                    "boosts": [
                        8,
                        10,
                        12
                    ],
                    "growth": 35
                },
                {
                    "boosts": [
                        17,
                        5,
                        2
                    ],
                    "growth": 22.8
                },
                {
                    "boosts": [
                        6
                    ],
                    "growth": 3.5
                },
                {
                    "boosts": [
                        0,
                        1,
                        7
                    ],
                    "growth": 2.1
                }
            ],
            "otherwise": 1.3,
            "seconds": 3600
        })    
]
}
