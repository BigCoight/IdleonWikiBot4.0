import { CodeDropModel } from '../model/codeDropModel';
import { CrystalRuleModel } from '../model/crystalRuleModel';
import { DamageRuleModel } from '../model/damageRuleModel';
import { EnemyRulesModel } from '../model/enemyRulesModel';
import { NinjaHatRuleModel } from '../model/ninjaHatRuleModel';
import { PlayerScaledRuleModel } from '../model/playerScaledRuleModel';

export class EnemyRulesBase { constructor(public index: number, public data: EnemyRulesModel) { } }



export const initEnemyRulesFacts = () => {
    return [    
        new EnemyRulesBase(0, <EnemyRulesModel>{
            "damage": {
                "defenceTimes": 2.5,
                "defencePower": 0.8,
                "scalePower": 1.5,
                "scaleDivide": 100,
                "zeroBelow": 0.5
            },
            "crystal": {
                "prefix": "Crystal",
                "mapsPerWorld": 50,
                "coins": 100,
                "hp": 15,
                "exp": 30,
                "expBonus": "CrystalEmbiggener",
                "defence": 2.5,
                "damage": 2.5
            },
            "playerScaled": {
                "monsters": [
                    "slimeR",
                    "crabcakeB",
                    "shovelY",
                    "sheepB",
                    "snakeY"
                ],
                "hpPower": 2.4,
                "expTimes": 3.5,
                "expPower": 1.15
            },
            "ninjaHats": {
                "emporiumBonus": 4,
                "count": 15,
                "ownedSlot": 106,
                "ownedPrefix": "NjItem",
                "itemPrefix": "EquipmentHats",
                "first": 90,
                "base": 5e-07,
                "ratio": 0.68,
                "overrides": [
                    {
                        "index": 14,
                        "chance": 4e-07
                    }
                ],
                "quantity": 1,
                "monsterList": 98
            },
            "codeDrops": [
                {
                    "monster": "babaMummy",
                    "item": "Quest56",
                    "quantity": 1,
                    "chance": 1,
                    "condition": "none_held",
                    "node": undefined
                },
                {
                    "monster": "Bandit_Bob",
                    "item": "CardsB14",
                    "quantity": 10,
                    "chance": 1,
                    "condition": "first_meeting",
                    "node": 0
                }
            ]
        })    
]
}
