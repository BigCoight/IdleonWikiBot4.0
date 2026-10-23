import { MaxLevelRuleModel } from '../model/maxLevelRuleModel';
import { MenagerieMaxLevelsModel } from '../model/menagerieMaxLevelsModel';
import { TowerMaxModel } from '../model/towerMaxModel';
import { VaultMaxModel } from '../model/vaultMaxModel';

export class MenagerieMaxLevelsBase { constructor(public index: number, public data: MenagerieMaxLevelsModel) { } }



export const initMenagerieMaxLevelsFacts = () => {
    return [    
        new MenagerieMaxLevelsBase(0, <MenagerieMaxLevelsModel>{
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
            "towers": []
        })    
]
}
