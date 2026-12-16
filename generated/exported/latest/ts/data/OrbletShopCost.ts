import { RulePriceModel } from '../model/rulePriceModel';

export class RulePriceBase { constructor(public index: number, public data: RulePriceModel) { } }



export const initOrbletShopCost = () => {
    return [    
        new RulePriceBase(0, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                0
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(1, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                1
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(2, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                2
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(3, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                3
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(4, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                4
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(5, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                5
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(6, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                6
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(7, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                7
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(8, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                8
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        }),
        new RulePriceBase(9, <RulePriceModel>{
            "fact": "orblet_market_rules",
            "rule": "OrbletMarketCost",
            "arguments": [
                9
            ],
            "input": "L",
            "named": undefined,
            "page": {}
        })    
]
}
