import { UnitEnum } from '../enum/unitEnum';
import { ArcadeRewordingModel } from '../model/arcadeRewordingModel';
import { ArcadeShopRowModel } from '../model/arcadeShopRowModel';
import { ArcadeShopStepRepoRowModel } from '../model/arcadeShopStepRepoRowModel';
import { LevelCurveModel } from '../model/levelCurveModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class ArcadeShopRowBase { constructor(public index: number, public data: ArcadeShopRowModel) { } }



export const initArcadeShop = () => {
    return [    
        new ArcadeShopRowBase(0, <ArcadeShopRowModel>{
            "index": 0,
            "order": 1,
            "effect": "+{ Base Damage",
            "bonus": "Base Damage",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 0,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 0,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(1, <ArcadeShopRowModel>{
            "index": 1,
            "order": 2,
            "effect": "+{ Base Defence",
            "bonus": "Base Defence",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 244.8,
            "steps": [
                {
                    "index": 1,
                    "level": 101,
                    "value": 40.400000000000006,
                    "withCompanion": 80.80000000000001
                },
                {
                    "index": 1,
                    "level": 102,
                    "value": 122.4,
                    "withCompanion": 244.8
                }
            ]
        }),
        new ArcadeShopRowBase(2, <ArcadeShopRowModel>{
            "index": 2,
            "order": 3,
            "effect": "+{% Total Accuracy",
            "bonus": "Total Accuracy",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 30,
            "maxBonusOwned": 60,
            "topBonus": 363.56435643564356,
            "steps": [
                {
                    "index": 2,
                    "level": 101,
                    "value": 60.298507462686565,
                    "withCompanion": 120.59701492537313
                },
                {
                    "index": 2,
                    "level": 102,
                    "value": 181.78217821782178,
                    "withCompanion": 363.56435643564356
                }
            ]
        }),
        new ArcadeShopRowBase(3, <ArcadeShopRowModel>{
            "index": 3,
            "order": 4,
            "effect": "+{% Mining EXP gain",
            "bonus": "Mining EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 30,
            "maxBonusOwned": 60,
            "topBonus": 363.56435643564356,
            "steps": [
                {
                    "index": 3,
                    "level": 101,
                    "value": 60.298507462686565,
                    "withCompanion": 120.59701492537313
                },
                {
                    "index": 3,
                    "level": 102,
                    "value": 181.78217821782178,
                    "withCompanion": 363.56435643564356
                }
            ]
        }),
        new ArcadeShopRowBase(4, <ArcadeShopRowModel>{
            "index": 4,
            "order": 5,
            "effect": "+{% Fishing EXP gain",
            "bonus": "Fishing EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 30,
            "maxBonusOwned": 60,
            "topBonus": 363.56435643564356,
            "steps": [
                {
                    "index": 4,
                    "level": 101,
                    "value": 60.298507462686565,
                    "withCompanion": 120.59701492537313
                },
                {
                    "index": 4,
                    "level": 102,
                    "value": 181.78217821782178,
                    "withCompanion": 363.56435643564356
                }
            ]
        }),
        new ArcadeShopRowBase(5, <ArcadeShopRowModel>{
            "index": 5,
            "order": 6,
            "effect": "+{% Sample Size",
            "bonus": "Sample Size",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 2,
            "maxBonusOwned": 4,
            "topBonus": 24.237623762376238,
            "steps": [
                {
                    "index": 5,
                    "level": 101,
                    "value": 4.019900497512438,
                    "withCompanion": 8.039800995024876
                },
                {
                    "index": 5,
                    "level": 102,
                    "value": 12.118811881188119,
                    "withCompanion": 24.237623762376238
                }
            ]
        }),
        new ArcadeShopRowBase(6, <ArcadeShopRowModel>{
            "index": 6,
            "order": 7,
            "effect": "+{% AFK Gains Rate",
            "bonus": "AFK Gains Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 2,
            "maxBonusOwned": 4,
            "topBonus": 24.237623762376238,
            "steps": [
                {
                    "index": 6,
                    "level": 101,
                    "value": 4.019900497512438,
                    "withCompanion": 8.039800995024876
                },
                {
                    "index": 6,
                    "level": 102,
                    "value": 12.118811881188119,
                    "withCompanion": 24.237623762376238
                }
            ]
        }),
        new ArcadeShopRowBase(7, <ArcadeShopRowModel>{
            "index": 7,
            "order": 8,
            "effect": "+{ Cap for all Liquids",
            "bonus": "Cap for all Liquids",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 12.5,
            "maxBonusOwned": 25,
            "topBonus": 151.4851485148515,
            "steps": [
                {
                    "index": 7,
                    "level": 101,
                    "value": 25.124378109452735,
                    "withCompanion": 50.24875621890547
                },
                {
                    "index": 7,
                    "level": 102,
                    "value": 75.74257425742574,
                    "withCompanion": 151.4851485148515
                }
            ]
        }),
        new ArcadeShopRowBase(8, <ArcadeShopRowModel>{
            "index": 8,
            "order": 9,
            "effect": "+{% Multikill per Tier",
            "bonus": "Multikill per Tier",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 5,
            "maxBonusOwned": 10,
            "topBonus": 60.5940594059406,
            "steps": [
                {
                    "index": 8,
                    "level": 101,
                    "value": 10.049751243781095,
                    "withCompanion": 20.09950248756219
                },
                {
                    "index": 8,
                    "level": 102,
                    "value": 30.2970297029703,
                    "withCompanion": 60.5940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(9, <ArcadeShopRowModel>{
            "index": 9,
            "order": 10,
            "effect": "+{% Catching EXP gain",
            "bonus": "Catching EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 9,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 9,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(10, <ArcadeShopRowModel>{
            "index": 10,
            "order": 11,
            "effect": "+{% Cash from Mobs",
            "bonus": "Cash from Mobs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 10,
            "maxBonusOwned": 20,
            "topBonus": 121.1881188118812,
            "steps": [
                {
                    "index": 10,
                    "level": 101,
                    "value": 20.09950248756219,
                    "withCompanion": 40.19900497512438
                },
                {
                    "index": 10,
                    "level": 102,
                    "value": 60.5940594059406,
                    "withCompanion": 121.1881188118812
                }
            ]
        }),
        new ArcadeShopRowBase(11, <ArcadeShopRowModel>{
            "index": 11,
            "order": 12,
            "effect": "+{% Cash from Mobs",
            "bonus": "Cash from Mobs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 11,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 11,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(12, <ArcadeShopRowModel>{
            "index": 12,
            "order": 13,
            "effect": "+{% Class EXP gain",
            "bonus": "Class EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 10,
            "maxBonusOwned": 20,
            "topBonus": 121.1881188118812,
            "steps": [
                {
                    "index": 12,
                    "level": 101,
                    "value": 20.09950248756219,
                    "withCompanion": 40.19900497512438
                },
                {
                    "index": 12,
                    "level": 102,
                    "value": 60.5940594059406,
                    "withCompanion": 121.1881188118812
                }
            ]
        }),
        new ArcadeShopRowBase(13, <ArcadeShopRowModel>{
            "index": 13,
            "order": 14,
            "effect": "+{% Shiny Chance",
            "bonus": "Shiny Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 13,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 13,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(14, <ArcadeShopRowModel>{
            "index": 14,
            "order": 15,
            "effect": "+{% Trapping EXP",
            "bonus": "Trapping EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 14,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 14,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(15, <ArcadeShopRowModel>{
            "index": 15,
            "order": 16,
            "effect": "+{ Starting TD Pts",
            "bonus": "Starting TD Pts",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 15,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 15,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(16, <ArcadeShopRowModel>{
            "index": 16,
            "order": 17,
            "effect": "+{ Tab 1 Talent Pt",
            "bonus": "Tab 1 Talent Pt",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 10,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 11,
            "maxBonusOwned": 22,
            "topBonus": 132,
            "steps": [
                {
                    "index": 16,
                    "level": 101,
                    "value": 22,
                    "withCompanion": 44
                },
                {
                    "index": 16,
                    "level": 102,
                    "value": 66,
                    "withCompanion": 132
                }
            ]
        }),
        new ArcadeShopRowBase(17, <ArcadeShopRowModel>{
            "index": 17,
            "order": 18,
            "effect": "+{ Weapon Power",
            "bonus": "Weapon Power",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 0.07,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 7.000000000000001,
            "maxBonusOwned": 14.000000000000002,
            "topBonus": 85.68,
            "steps": [
                {
                    "index": 17,
                    "level": 101,
                    "value": 14.14,
                    "withCompanion": 28.28
                },
                {
                    "index": 17,
                    "level": 102,
                    "value": 42.84,
                    "withCompanion": 85.68
                }
            ]
        }),
        new ArcadeShopRowBase(18, <ArcadeShopRowModel>{
            "index": 18,
            "order": 19,
            "effect": "+{% Skill EXP gain",
            "bonus": "Skill EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 10,
            "maxBonusOwned": 20,
            "topBonus": 121.1881188118812,
            "steps": [
                {
                    "index": 18,
                    "level": 101,
                    "value": 20.09950248756219,
                    "withCompanion": 40.19900497512438
                },
                {
                    "index": 18,
                    "level": 102,
                    "value": 60.5940594059406,
                    "withCompanion": 121.1881188118812
                }
            ]
        }),
        new ArcadeShopRowBase(19, <ArcadeShopRowModel>{
            "index": 19,
            "order": 20,
            "effect": "+{ Base STR",
            "bonus": "Base STR",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 19,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 19,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(20, <ArcadeShopRowModel>{
            "index": 20,
            "order": 21,
            "effect": "+{ Base AGI",
            "bonus": "Base AGI",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    20
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 20,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 20,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(21, <ArcadeShopRowModel>{
            "index": 21,
            "order": 22,
            "effect": "+{ Base WIS",
            "bonus": "Base WIS",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    21
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 21,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 21,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(22, <ArcadeShopRowModel>{
            "index": 22,
            "order": 23,
            "effect": "+{ Base LUK",
            "bonus": "Base LUK",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    22
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 22,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 22,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(23, <ArcadeShopRowModel>{
            "index": 23,
            "order": 24,
            "effect": "}x Trapping Critters",
            "bonus": "Trapping Critters",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Trapping Critters",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    23
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 23,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 23,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(24, <ArcadeShopRowModel>{
            "index": 24,
            "order": 25,
            "effect": "}x Worship Souls",
            "bonus": "Worship Souls",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Worship Souls",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    24
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 24,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 24,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(25, <ArcadeShopRowModel>{
            "index": 25,
            "order": 26,
            "effect": "+{% Refinery Speed",
            "bonus": "Refinery Speed",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    25
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 25,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 25,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(26, <ArcadeShopRowModel>{
            "index": 26,
            "order": 27,
            "effect": "+{% Forge Capacity",
            "bonus": "Forge Capacity",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    26
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 26,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 26,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(27, <ArcadeShopRowModel>{
            "index": 27,
            "order": 28,
            "effect": "+{% Drop Rate",
            "bonus": "Drop Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    27
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 27,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 27,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(28, <ArcadeShopRowModel>{
            "index": 28,
            "order": 29,
            "effect": "}x Cooking Speed",
            "bonus": "Cooking Speed",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Cook SPD multi",
                    "bonus": "Cook SPD multi",
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    28
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 28,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 28,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(29, <ArcadeShopRowModel>{
            "index": 29,
            "order": 30,
            "effect": "+{% Lab EXP gain",
            "bonus": "Lab EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    29
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 29,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 29,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(30, <ArcadeShopRowModel>{
            "index": 30,
            "order": 31,
            "effect": "+{% Breed Mob DMG",
            "bonus": "Breed Mob DMG",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.05",
                    "effect": "+{% Breed Pet DMG",
                    "bonus": "Breed Pet DMG",
                    "unit": undefined
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    30
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 30,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 30,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(31, <ArcadeShopRowModel>{
            "index": 31,
            "order": 32,
            "effect": "+{% Nugget Regen",
            "bonus": "Nugget Regen",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    31
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 31,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 31,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(32, <ArcadeShopRowModel>{
            "index": 32,
            "order": 33,
            "effect": "+{% Artifact Find",
            "bonus": "Artifact Find",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.00",
                    "effect": "+{% Arti Find",
                    "bonus": "Arti Find",
                    "unit": undefined
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    32
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 32,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 32,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(33, <ArcadeShopRowModel>{
            "index": 33,
            "order": 34,
            "effect": "+{% Sailing Loot",
            "bonus": "Sailing Loot",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    33
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 33,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 33,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(34, <ArcadeShopRowModel>{
            "index": 34,
            "order": 35,
            "effect": "+{% W Ess gain",
            "bonus": "W Ess gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    34
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 34,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 34,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(35, <ArcadeShopRowModel>{
            "index": 35,
            "order": 36,
            "effect": "+{% Jade gain",
            "bonus": "Jade gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    35
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 35,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 35,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(36, <ArcadeShopRowModel>{
            "index": 36,
            "order": 37,
            "effect": "+{% Farming EXP",
            "bonus": "Farming EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    36
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 36,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 36,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(37, <ArcadeShopRowModel>{
            "index": 37,
            "order": 38,
            "effect": "+{% Divinity EXP",
            "bonus": "Divinity EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    37
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 37,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 37,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(38, <ArcadeShopRowModel>{
            "index": 38,
            "order": 39,
            "effect": "}x Villager XP multi",
            "bonus": "Villager XP multi",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Villager XP multi",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    38
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 38,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 38,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(39, <ArcadeShopRowModel>{
            "index": 39,
            "order": 40,
            "effect": "+{% Gold Ball Gain",
            "bonus": "Gold Ball Gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    39
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 15350,
            "costToMaxReduced": 9210,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 39,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 39,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(40, <ArcadeShopRowModel>{
            "index": 40,
            "order": 41,
            "effect": "+{% Deathbringer Bones",
            "bonus": "Deathbringer Bones",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    40
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 40,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 40,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(41, <ArcadeShopRowModel>{
            "index": 41,
            "order": 42,
            "effect": "+{% Equinox Fill Rate",
            "bonus": "Equinox Fill Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    41
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 75,
            "maxBonusOwned": 150,
            "topBonus": 918,
            "steps": [
                {
                    "index": 41,
                    "level": 101,
                    "value": 151.5,
                    "withCompanion": 303
                },
                {
                    "index": 41,
                    "level": 102,
                    "value": 459,
                    "withCompanion": 918
                }
            ]
        }),
        new ArcadeShopRowBase(42, <ArcadeShopRowModel>{
            "index": 42,
            "order": 43,
            "effect": "+{% Monument AFK",
            "bonus": "Monument AFK",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    42
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 612,
            "steps": [
                {
                    "index": 42,
                    "level": 101,
                    "value": 101,
                    "withCompanion": 202
                },
                {
                    "index": 42,
                    "level": 102,
                    "value": 306,
                    "withCompanion": 612
                }
            ]
        }),
        new ArcadeShopRowBase(43, <ArcadeShopRowModel>{
            "index": 43,
            "order": 44,
            "effect": "}x Sigil EXP gains",
            "bonus": "Sigil EXP gains",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Sigil Speed",
                    "bonus": "Sigil Speed",
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    43
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 43,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 43,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(44, <ArcadeShopRowModel>{
            "index": 44,
            "order": 45,
            "effect": "+{% Construction Build",
            "bonus": "Construction Build",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    44
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 200,
            "maxBonusOwned": 400,
            "topBonus": 2448,
            "steps": [
                {
                    "index": 44,
                    "level": 101,
                    "value": 404,
                    "withCompanion": 808
                },
                {
                    "index": 44,
                    "level": 102,
                    "value": 1224,
                    "withCompanion": 2448
                }
            ]
        }),
        new ArcadeShopRowBase(45, <ArcadeShopRowModel>{
            "index": 45,
            "order": 46,
            "effect": "+{% Burger",
            "bonus": "Burger",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    45
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 45,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 45,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(46, <ArcadeShopRowModel>{
            "index": 46,
            "order": 47,
            "effect": "+{% Total Damage",
            "bonus": "Total Damage",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    46
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 200,
            "maxBonusOwned": 400,
            "topBonus": 2448,
            "steps": [
                {
                    "index": 46,
                    "level": 101,
                    "value": 404,
                    "withCompanion": 808
                },
                {
                    "index": 46,
                    "level": 102,
                    "value": 1224,
                    "withCompanion": 2448
                }
            ]
        }),
        new ArcadeShopRowBase(47, <ArcadeShopRowModel>{
            "index": 47,
            "order": 48,
            "effect": "+{% Windwalker Dust",
            "bonus": "Windwalker Dust",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    47
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 47,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 47,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(48, <ArcadeShopRowModel>{
            "index": 48,
            "order": 49,
            "effect": "}x Medallion Chance",
            "bonus": "Medallion Chance",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Medallion Chance",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    48
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 612,
            "steps": [
                {
                    "index": 48,
                    "level": 101,
                    "value": 101,
                    "withCompanion": 202
                },
                {
                    "index": 48,
                    "level": 102,
                    "value": 306,
                    "withCompanion": 612
                }
            ]
        }),
        new ArcadeShopRowBase(49, <ArcadeShopRowModel>{
            "index": 49,
            "order": 50,
            "effect": "}x Breedability Rate",
            "bonus": "Breedability Rate",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Breedability Rate",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    49
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 49,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 49,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(50, <ArcadeShopRowModel>{
            "index": 50,
            "order": 51,
            "effect": "+{% Arcane Tachyons",
            "bonus": "Arcane Tachyons",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    50
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 100,
            "maxBonusOwned": 200,
            "topBonus": 1224,
            "steps": [
                {
                    "index": 50,
                    "level": 101,
                    "value": 202,
                    "withCompanion": 404
                },
                {
                    "index": 50,
                    "level": 102,
                    "value": 612,
                    "withCompanion": 1224
                }
            ]
        }),
        new ArcadeShopRowBase(51, <ArcadeShopRowModel>{
            "index": 51,
            "order": 52,
            "effect": "+{% Emperor Bonuses",
            "bonus": "Emperor Bonuses",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    51
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 55201,
            "costToMaxReduced": 33121,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 244.8,
            "steps": [
                {
                    "index": 51,
                    "level": 101,
                    "value": 40.400000000000006,
                    "withCompanion": 80.80000000000001
                },
                {
                    "index": 51,
                    "level": 102,
                    "value": 122.4,
                    "withCompanion": 244.8
                }
            ]
        }),
        new ArcadeShopRowBase(52, <ArcadeShopRowModel>{
            "index": 52,
            "order": 53,
            "effect": "+{% Sneaking XP multi",
            "bonus": "Sneaking XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    52
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 52,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 52,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(53, <ArcadeShopRowModel>{
            "index": 53,
            "order": 54,
            "effect": "}x Summon XP multi",
            "bonus": "Summon XP multi",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Summon XP multi",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    53
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 53,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 53,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(54, <ArcadeShopRowModel>{
            "index": 54,
            "order": 55,
            "effect": "+{% Prisma Bonuses",
            "bonus": "Prisma Bonuses",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    54
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 55201,
            "costToMaxReduced": 33121,
            "maxBonus": 5,
            "maxBonusOwned": 10,
            "topBonus": 60.5940594059406,
            "steps": [
                {
                    "index": 54,
                    "level": 101,
                    "value": 10.049751243781095,
                    "withCompanion": 20.09950248756219
                },
                {
                    "index": 54,
                    "level": 102,
                    "value": 30.2970297029703,
                    "withCompanion": 60.5940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(55, <ArcadeShopRowModel>{
            "index": 55,
            "order": 56,
            "effect": "}x Spelunking Amber",
            "bonus": "Spelunking Amber",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Spelunking Amber",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    55
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 210735,
            "costToMaxReduced": 126443,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 55,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 55,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(56, <ArcadeShopRowModel>{
            "index": 56,
            "order": 57,
            "effect": "+{% Spelunk XP multi",
            "bonus": "Spelunk XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    56
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 210735,
            "costToMaxReduced": 126443,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 56,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 56,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(57, <ArcadeShopRowModel>{
            "index": 57,
            "order": 58,
            "effect": "+{% Daily Coral",
            "bonus": "Daily Coral",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    57
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 210735,
            "costToMaxReduced": 126443,
            "maxBonus": 5,
            "maxBonusOwned": 10,
            "topBonus": 60.5940594059406,
            "steps": [
                {
                    "index": 57,
                    "level": 101,
                    "value": 10.049751243781095,
                    "withCompanion": 20.09950248756219
                },
                {
                    "index": 57,
                    "level": 102,
                    "value": 30.2970297029703,
                    "withCompanion": 60.5940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(58, <ArcadeShopRowModel>{
            "index": 58,
            "order": 59,
            "effect": "+{% Palette Luck",
            "bonus": "Palette Luck",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    58
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 210735,
            "costToMaxReduced": 126443,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 58,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 58,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(59, <ArcadeShopRowModel>{
            "index": 59,
            "order": 60,
            "effect": "+{% Meritocracy Bonus",
            "bonus": "Meritocracy Bonus",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    59
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 210735,
            "costToMaxReduced": 126443,
            "maxBonus": 5,
            "maxBonusOwned": 10,
            "topBonus": 60.5940594059406,
            "steps": [
                {
                    "index": 59,
                    "level": 101,
                    "value": 10.049751243781095,
                    "withCompanion": 20.09950248756219
                },
                {
                    "index": 59,
                    "level": 102,
                    "value": 30.2970297029703,
                    "withCompanion": 60.5940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(60, <ArcadeShopRowModel>{
            "index": 60,
            "order": 61,
            "effect": "+{% Class XP multi",
            "bonus": "Class XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    60
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 60,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 60,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(61, <ArcadeShopRowModel>{
            "index": 61,
            "order": 62,
            "effect": "+{% Kruk Bubble LVs",
            "bonus": "Kruk Bubble LVs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    61
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 32457,
            "costToMaxReduced": 19472,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 61,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 61,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(62, <ArcadeShopRowModel>{
            "index": 62,
            "order": 63,
            "effect": "}x Minehead Currency",
            "bonus": "Minehead Currency",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Minehead Currency",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    62
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 12.5,
            "maxBonusOwned": 25,
            "topBonus": 151.4851485148515,
            "steps": [
                {
                    "index": 62,
                    "level": 101,
                    "value": 25.124378109452735,
                    "withCompanion": 50.24875621890547
                },
                {
                    "index": 62,
                    "level": 102,
                    "value": 75.74257425742574,
                    "withCompanion": 151.4851485148515
                }
            ]
        }),
        new ArcadeShopRowBase(63, <ArcadeShopRowModel>{
            "index": 63,
            "order": 64,
            "effect": "}x Research XP",
            "bonus": "Research XP",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Research XP",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    63
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 10,
            "maxBonusOwned": 20,
            "topBonus": 121.1881188118812,
            "steps": [
                {
                    "index": 63,
                    "level": 101,
                    "value": 20.09950248756219,
                    "withCompanion": 40.19900497512438
                },
                {
                    "index": 63,
                    "level": 102,
                    "value": 60.5940594059406,
                    "withCompanion": 121.1881188118812
                }
            ]
        }),
        new ArcadeShopRowBase(64, <ArcadeShopRowModel>{
            "index": 64,
            "order": 65,
            "effect": "+{% Megacrop Chance",
            "bonus": "Megacrop Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    64
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 64,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 64,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(65, <ArcadeShopRowModel>{
            "index": 65,
            "order": 66,
            "effect": "+{% New Crown Chance",
            "bonus": "New Crown Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    65
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 7.5,
            "maxBonusOwned": 15,
            "topBonus": 90.89108910891089,
            "steps": [
                {
                    "index": 65,
                    "level": 101,
                    "value": 15.074626865671641,
                    "withCompanion": 30.149253731343283
                },
                {
                    "index": 65,
                    "level": 102,
                    "value": 45.445544554455445,
                    "withCompanion": 90.89108910891089
                }
            ]
        }),
        new ArcadeShopRowBase(66, <ArcadeShopRowModel>{
            "index": 66,
            "order": 67,
            "effect": "+{% Artifact Find",
            "bonus": "Artifact Find",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    66
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 30,
            "maxBonusOwned": 60,
            "topBonus": 363.56435643564356,
            "steps": [
                {
                    "index": 66,
                    "level": 101,
                    "value": 60.298507462686565,
                    "withCompanion": 120.59701492537313
                },
                {
                    "index": 66,
                    "level": 102,
                    "value": 181.78217821782178,
                    "withCompanion": 363.56435643564356
                }
            ]
        }),
        new ArcadeShopRowBase(67, <ArcadeShopRowModel>{
            "index": 67,
            "order": 68,
            "effect": "}x Sushi Bucks",
            "bonus": "Sushi Bucks",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Sushi Bucks",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    67
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 12.5,
            "maxBonusOwned": 25,
            "topBonus": 151.4851485148515,
            "steps": [
                {
                    "index": 67,
                    "level": 101,
                    "value": 25.124378109452735,
                    "withCompanion": 50.24875621890547
                },
                {
                    "index": 67,
                    "level": 102,
                    "value": 75.74257425742574,
                    "withCompanion": 151.4851485148515
                }
            ]
        }),
        new ArcadeShopRowBase(68, <ArcadeShopRowModel>{
            "index": 68,
            "order": 69,
            "effect": "}x Fountain Speed",
            "bonus": "Fountain Speed",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Fountain Speed",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    68
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 15,
            "maxBonusOwned": 30,
            "topBonus": 181.78217821782178,
            "steps": [
                {
                    "index": 68,
                    "level": 101,
                    "value": 30.149253731343283,
                    "withCompanion": 60.298507462686565
                },
                {
                    "index": 68,
                    "level": 102,
                    "value": 90.89108910891089,
                    "withCompanion": 181.78217821782178
                }
            ]
        }),
        new ArcadeShopRowBase(69, <ArcadeShopRowModel>{
            "index": 69,
            "order": 70,
            "effect": "+{% Cook Mastery EXP",
            "bonus": "Cook Mastery EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    69
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 139478,
            "costToMaxReduced": 83683,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 69,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 69,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(70, <ArcadeShopRowModel>{
            "index": 70,
            "order": 71,
            "effect": "+{% Kingdom Resources",
            "bonus": "Kingdom Resources",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    70
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 3,
            "maxBonusOwned": 6,
            "topBonus": 36.35643564356435,
            "steps": [
                {
                    "index": 70,
                    "level": 101,
                    "value": 6.029850746268656,
                    "withCompanion": 12.059701492537313
                },
                {
                    "index": 70,
                    "level": 102,
                    "value": 18.178217821782177,
                    "withCompanion": 36.35643564356435
                }
            ]
        }),
        new ArcadeShopRowBase(71, <ArcadeShopRowModel>{
            "index": 71,
            "order": 72,
            "effect": "+{% Marble Drop Rate",
            "bonus": "Marble Drop Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    71
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 1.5,
            "maxBonusOwned": 3,
            "topBonus": 18.178217821782177,
            "steps": [
                {
                    "index": 71,
                    "level": 101,
                    "value": 3.014925373134328,
                    "withCompanion": 6.029850746268656
                },
                {
                    "index": 71,
                    "level": 102,
                    "value": 9.089108910891088,
                    "withCompanion": 18.178217821782177
                }
            ]
        }),
        new ArcadeShopRowBase(72, <ArcadeShopRowModel>{
            "index": 72,
            "order": 73,
            "effect": "}x Jelly Bloodcells",
            "bonus": "Jelly Bloodcells",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Jelly Bloodcells",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    72
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 12.5,
            "maxBonusOwned": 25,
            "topBonus": 151.4851485148515,
            "steps": [
                {
                    "index": 72,
                    "level": 101,
                    "value": 25.124378109452735,
                    "withCompanion": 50.24875621890547
                },
                {
                    "index": 72,
                    "level": 102,
                    "value": 75.74257425742574,
                    "withCompanion": 151.4851485148515
                }
            ]
        }),
        new ArcadeShopRowBase(73, <ArcadeShopRowModel>{
            "index": 73,
            "order": 74,
            "effect": "}x hourly Lumi Gain",
            "bonus": "hourly Lumi Gain",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    73
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 20,
            "maxBonusOwned": 40,
            "topBonus": 242.3762376237624,
            "steps": [
                {
                    "index": 73,
                    "level": 101,
                    "value": 40.19900497512438,
                    "withCompanion": 80.39800995024876
                },
                {
                    "index": 73,
                    "level": 102,
                    "value": 121.1881188118812,
                    "withCompanion": 242.3762376237624
                }
            ]
        }),
        new ArcadeShopRowBase(74, <ArcadeShopRowModel>{
            "index": 74,
            "order": 75,
            "effect": "}x Mining EXP Gain",
            "bonus": "Mining EXP Gain",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    74
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 25,
            "maxBonusOwned": 50,
            "topBonus": 302.970297029703,
            "steps": [
                {
                    "index": 74,
                    "level": 101,
                    "value": 50.24875621890547,
                    "withCompanion": 100.49751243781094
                },
                {
                    "index": 74,
                    "level": 102,
                    "value": 151.4851485148515,
                    "withCompanion": 302.970297029703
                }
            ]
        }),
        new ArcadeShopRowBase(75, <ArcadeShopRowModel>{
            "index": 75,
            "order": 76,
            "effect": "}x Mining Efficiency",
            "bonus": "Mining Efficiency",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    75
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 50,
            "maxBonusOwned": 100,
            "topBonus": 605.940594059406,
            "steps": [
                {
                    "index": 75,
                    "level": 101,
                    "value": 100.49751243781094,
                    "withCompanion": 200.99502487562188
                },
                {
                    "index": 75,
                    "level": 102,
                    "value": 302.970297029703,
                    "withCompanion": 605.940594059406
                }
            ]
        }),
        new ArcadeShopRowBase(76, <ArcadeShopRowModel>{
            "index": 76,
            "order": 77,
            "effect": "}x Ore Muncher EXP",
            "bonus": "Ore Muncher EXP",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [],
            "cost": {
                "fact": "arcade_cost_rule",
                "rule": "ArcadeCost",
                "arguments": [
                    76
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 284977,
            "costToMaxReduced": 170991,
            "maxBonus": 12.5,
            "maxBonusOwned": 25,
            "topBonus": 151.4851485148515,
            "steps": [
                {
                    "index": 76,
                    "level": 101,
                    "value": 25.124378109452735,
                    "withCompanion": 50.24875621890547
                },
                {
                    "index": 76,
                    "level": 102,
                    "value": 75.74257425742574,
                    "withCompanion": 151.4851485148515
                }
            ]
        })    
]
}
