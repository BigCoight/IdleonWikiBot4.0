import { AlchemyShopRewardModel } from '../model/alchemyShopRewardModel';
import { AlchemyShopStepModel } from '../model/alchemyShopStepModel';

export class AlchemyShopRewardBase { constructor(public index: number, public data: AlchemyShopRewardModel) { } }



export const initAlchemyShopRewardFacts = () => {
    return [    
        new AlchemyShopRewardBase(0, <AlchemyShopRewardModel>{
            "index": 0,
            "steps": [
                {
                    "below": 0.18,
                    "items": [
                        "ObolBronze0"
                    ]
                },
                {
                    "below": 0.36,
                    "items": [
                        "ObolBronze1"
                    ]
                },
                {
                    "below": 0.54,
                    "items": [
                        "ObolBronze2"
                    ]
                },
                {
                    "below": 0.64,
                    "items": [
                        "ObolBronze3"
                    ]
                },
                {
                    "below": 0.74,
                    "items": [
                        "ObolBronzeMining"
                    ]
                },
                {
                    "below": 0.91,
                    "items": [
                        "ObolBronzeChoppin"
                    ]
                },
                {
                    "below": 0.93,
                    "items": [
                        "ObolBronzeCard"
                    ]
                },
                {
                    "below": undefined,
                    "items": [
                        "ObolBronzeDamage"
                    ]
                }
            ],
            "item": undefined,
            "quantity": undefined
        }),
        new AlchemyShopRewardBase(1, <AlchemyShopRewardModel>{
            "index": 1,
            "steps": [
                {
                    "below": 0.04,
                    "items": [
                        "StoneA1b"
                    ]
                },
                {
                    "below": 0.22,
                    "items": [
                        "StoneW1"
                    ]
                },
                {
                    "below": 0.36,
                    "items": [
                        "StoneHelm1"
                    ]
                },
                {
                    "below": 0.74,
                    "items": [
                        "StoneA1"
                    ]
                },
                {
                    "below": undefined,
                    "items": [
                        "StoneT1"
                    ]
                }
            ],
            "item": undefined,
            "quantity": undefined
        }),
        new AlchemyShopRewardBase(2, <AlchemyShopRewardModel>{
            "index": 2,
            "steps": undefined,
            "item": "PureWater",
            "quantity": 1
        }),
        new AlchemyShopRewardBase(3, <AlchemyShopRewardModel>{
            "index": 3,
            "steps": undefined,
            "item": "PremiumGem",
            "quantity": 1
        }),
        new AlchemyShopRewardBase(4, <AlchemyShopRewardModel>{
            "index": 4,
            "steps": undefined,
            "item": "TalentBook1",
            "quantity": undefined
        }),
        new AlchemyShopRewardBase(5, <AlchemyShopRewardModel>{
            "index": 5,
            "steps": undefined,
            "item": "ExpBalloon1",
            "quantity": 1
        }),
        new AlchemyShopRewardBase(6, <AlchemyShopRewardModel>{
            "index": 7,
            "steps": [
                {
                    "below": 0.02,
                    "items": [
                        "ObolSilverDamage"
                    ]
                },
                {
                    "below": 0.13,
                    "items": [
                        "ObolBronze0"
                    ]
                },
                {
                    "below": 0.24,
                    "items": [
                        "ObolBronze1"
                    ]
                },
                {
                    "below": 0.35,
                    "items": [
                        "ObolBronze2"
                    ]
                },
                {
                    "below": 0.41,
                    "items": [
                        "ObolBronze3"
                    ]
                },
                {
                    "below": 0.52,
                    "items": [
                        "ObolBronzeFishing"
                    ]
                },
                {
                    "below": 0.63,
                    "items": [
                        "ObolBronzeCatching"
                    ]
                },
                {
                    "below": 0.67,
                    "items": [
                        "ObolSilverFishing"
                    ]
                },
                {
                    "below": 0.71,
                    "items": [
                        "ObolSilverChoppin"
                    ]
                },
                {
                    "below": 0.74,
                    "items": [
                        "ObolSilverCatching"
                    ]
                },
                {
                    "below": 0.78,
                    "items": [
                        "ObolSilverMining"
                    ]
                },
                {
                    "below": 0.82,
                    "items": [
                        "ObolSilver0"
                    ]
                },
                {
                    "below": 0.86,
                    "items": [
                        "ObolSilver1"
                    ]
                },
                {
                    "below": 0.9,
                    "items": [
                        "ObolSilver2"
                    ]
                },
                {
                    "below": 0.91,
                    "items": [
                        "ObolSilver3"
                    ]
                },
                {
                    "below": 0.93,
                    "items": [
                        "ObolSilverCard"
                    ]
                },
                {
                    "below": undefined,
                    "items": [
                        "ObolBronzeDamage"
                    ]
                }
            ],
            "item": undefined,
            "quantity": undefined
        }),
        new AlchemyShopRewardBase(7, <AlchemyShopRewardModel>{
            "index": 8,
            "steps": undefined,
            "item": "TalentPoint2",
            "quantity": 1
        }),
        new AlchemyShopRewardBase(8, <AlchemyShopRewardModel>{
            "index": 9,
            "steps": [
                {
                    "below": 0.02,
                    "items": [
                        "ObolSilverDamage"
                    ]
                },
                {
                    "below": 0.13,
                    "items": [
                        "ObolBronze0"
                    ]
                },
                {
                    "below": 0.24,
                    "items": [
                        "ObolBronze1"
                    ]
                },
                {
                    "below": 0.35,
                    "items": [
                        "ObolBronze2"
                    ]
                },
                {
                    "below": 0.41,
                    "items": [
                        "ObolBronzeCons"
                    ]
                },
                {
                    "below": 0.52,
                    "items": [
                        "ObolBronzeKill"
                    ]
                },
                {
                    "below": 0.63,
                    "items": [
                        "ObolBronzeDef"
                    ]
                },
                {
                    "below": 0.67,
                    "items": [
                        "ObolBronzeTrapping"
                    ]
                },
                {
                    "below": 0.71,
                    "items": [
                        "ObolBronzeWorship"
                    ]
                },
                {
                    "below": 0.74,
                    "items": [
                        "ObolSilverTrapping"
                    ]
                },
                {
                    "below": 0.77,
                    "items": [
                        "ObolSilverWorship"
                    ]
                },
                {
                    "below": 0.8,
                    "items": [
                        "ObolSilverCons"
                    ]
                },
                {
                    "below": 0.84,
                    "items": [
                        "ObolSilver0"
                    ]
                },
                {
                    "below": 0.88,
                    "items": [
                        "ObolSilver1"
                    ]
                },
                {
                    "below": 0.92,
                    "items": [
                        "ObolSilver2"
                    ]
                },
                {
                    "below": 0.997,
                    "items": [
                        "ObolGold0",
                        "ObolGold1",
                        "ObolGold2",
                        "ObolGold3"
                    ]
                },
                {
                    "below": undefined,
                    "items": [
                        "ObolGoldCard"
                    ]
                }
            ],
            "item": undefined,
            "quantity": undefined
        }),
        new AlchemyShopRewardBase(9, <AlchemyShopRewardModel>{
            "index": 11,
            "steps": undefined,
            "item": "PureWater2",
            "quantity": 1
        }),
        new AlchemyShopRewardBase(10, <AlchemyShopRewardModel>{
            "index": 12,
            "steps": undefined,
            "item": "PremiumGem",
            "quantity": 2
        }),
        new AlchemyShopRewardBase(11, <AlchemyShopRewardModel>{
            "index": 17,
            "steps": undefined,
            "item": "TalentPoint3",
            "quantity": 1
        })    
]
}
