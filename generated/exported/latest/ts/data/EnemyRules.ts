import { CodeDropModel } from '../model/codeDropModel';
import { CrystalRuleModel } from '../model/crystalRuleModel';
import { DamageRuleModel } from '../model/damageRuleModel';
import { DustTypesModel } from '../model/dustTypesModel';
import { EnemyRulesRowModel } from '../model/enemyRulesRowModel';
import { GearRuleModel } from '../model/gearRuleModel';
import { NinjaHatRuleModel } from '../model/ninjaHatRuleModel';
import { PlayerScaledRuleModel } from '../model/playerScaledRuleModel';

export class EnemyRulesRowBase { constructor(public index: number, public data: EnemyRulesRowModel) { } }



export const initEnemyRules = () => {
    return [    
        new EnemyRulesRowBase(0, <EnemyRulesRowModel>{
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
            ],
            "dustTypes": {
                "listed": {
                    "0": [
                        -1,
                        2700,
                        72000,
                        145000
                    ],
                    "1": [
                        310,
                        770,
                        1500,
                        29000
                    ],
                    "2": [
                        -1,
                        865,
                        98500,
                        400000
                    ],
                    "3": [
                        -1,
                        12500,
                        50000,
                        89000
                    ]
                },
                "ranges": [
                    {
                        "start": 5000,
                        "per": 35,
                        "modulo": 4,
                        "most": 3
                    },
                    {
                        "start": 1000,
                        "per": 35,
                        "modulo": 3,
                        "most": 2
                    },
                    {
                        "start": 350,
                        "per": 35,
                        "modulo": 2,
                        "most": 1
                    }
                ],
                "otherwise": 0
            },
            "dustQuantities": [
                {
                    "type_from": 3,
                    "after": 4999,
                    "divide": 3,
                    "power": 0.9
                },
                {
                    "type_from": 2,
                    "after": 999,
                    "divide": 3,
                    "power": 0.9
                },
                {
                    "type_from": 1,
                    "after": 349,
                    "divide": 2,
                    "power": 0.9
                },
                {
                    "type_from": 0,
                    "after": 0,
                    "divide": 2,
                    "power": 0.9
                }
            ],
            "weapons": {
                "below": 5,
                "per": 3,
                "modulo": 16,
                "listed": {
                    "4": [
                        670,
                        2500,
                        130000
                    ],
                    "3": [
                        1850,
                        7000,
                        19000,
                        160000
                    ]
                }
            },
            "rings": {
                "below": 9,
                "per": 2,
                "modulo": 42,
                "listed": {
                    "3": [
                        460,
                        1260,
                        2300,
                        8500,
                        80000
                    ]
                }
            },
            "weaknessPer": 17,
            "weaknessModulo": 4,
            "weaponChance": 0.000625,
            "ringChance": 0.0005,
            "stoneChance": 0.0025,
            "novadustChance": 0.0001,
            "medallionBase": 5000,
            "medallionPer": 50,
            "medallionPower": 3,
            "accuracyLowDivide": 2,
            "accuracyHighTimes": 1.5
        })    
]
}
