import { CrossoverDropModel } from '../model/crossoverDropModel';
import { CrossoverRewardModel } from '../model/crossoverRewardModel';

export class CrossoverRewardBase { constructor(public index: number, public data: CrossoverRewardModel) { } }



export const initCrossoverRewardFacts = () => {
    return [    
        new CrossoverRewardBase(0, <CrossoverRewardModel>{
            "tier": 0,
            "drops": [
                {
                    "item": "PremiumGem",
                    "quantity": 30,
                    "quantityComputed": undefined,
                    "times": 10,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {}
        }),
        new CrossoverRewardBase(1, <CrossoverRewardModel>{
            "tier": 1,
            "drops": [
                {
                    "item": "CardPack3",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                },
                {
                    "item": "CardPack3",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {}
        }),
        new CrossoverRewardBase(2, <CrossoverRewardModel>{
            "tier": 2,
            "drops": [
                {
                    "item": "EquipmentHats76",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 2
            }
        }),
        new CrossoverRewardBase(3, <CrossoverRewardModel>{
            "tier": 3,
            "drops": [
                {
                    "item": "GemP9",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                },
                {
                    "item": "GemP10",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 3
            }
        }),
        new CrossoverRewardBase(4, <CrossoverRewardModel>{
            "tier": 4,
            "drops": [
                {
                    "item": "Timecandy9",
                    "quantity": 5,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                },
                {
                    "item": "Pearl4",
                    "quantity": 25,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 4
            }
        }),
        new CrossoverRewardBase(5, <CrossoverRewardModel>{
            "tier": 5,
            "drops": [
                {
                    "item": "PremiumGem",
                    "quantity": 50,
                    "quantityComputed": undefined,
                    "times": 11,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 5
            }
        }),
        new CrossoverRewardBase(6, <CrossoverRewardModel>{
            "tier": 6,
            "drops": [
                {
                    "item": "GemP16",
                    "quantity": 3,
                    "quantityComputed": undefined,
                    "times": 10,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 6
            }
        }),
        new CrossoverRewardBase(7, <CrossoverRewardModel>{
            "tier": 7,
            "drops": [
                {
                    "item": "PremiumGem",
                    "quantity": 70,
                    "quantityComputed": undefined,
                    "times": 10,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {
                "121": 7
            }
        }),
        new CrossoverRewardBase(8, <CrossoverRewardModel>{
            "tier": 8,
            "drops": [],
            "raises": {
                "74": 750
            },
            "sets": {
                "121": 14
            }
        }),
        new CrossoverRewardBase(9, <CrossoverRewardModel>{
            "tier": 9,
            "drops": [
                {
                    "item": "Trophy16",
                    "quantity": 1,
                    "quantityComputed": undefined,
                    "times": 1,
                    "timesComputed": undefined
                }
            ],
            "raises": {},
            "sets": {}
        })    
]
}
