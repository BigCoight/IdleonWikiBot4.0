import { RulePriceModel } from '../model/rulePriceModel';

export class RulePriceBase { constructor(public index: number, public data: RulePriceModel) { } }



export const initHoopsShopCost = () => {
    return [    
        new RulePriceBase(0, <RulePriceModel>{
            "fact": "minigame_cost_rules",
            "rule": "HoopsUpgCost",
            "arguments": [
                0,
                0
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(1, <RulePriceModel>{
            "fact": "minigame_cost_rules",
            "rule": "HoopsUpgCost",
            "arguments": [
                1,
                0
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(2, <RulePriceModel>{
            "fact": "minigame_cost_rules",
            "rule": "HoopsUpgCost",
            "arguments": [
                2,
                0
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(3, <RulePriceModel>{
            "fact": "minigame_cost_rules",
            "rule": "HoopsUpgCost",
            "arguments": [
                3,
                0
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        })    
]
}
