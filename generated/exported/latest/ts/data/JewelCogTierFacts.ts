import { JewelCogTierModel } from '../model/jewelCogTierModel';

export class JewelCogTierBase { constructor(public index: number, public data: JewelCogTierModel) { } }



export const initJewelCogTierFacts = () => {
    return [    
        new JewelCogTierBase(0, <JewelCogTierModel>{
            "tier": 0,
            "name": "Topaz Cog",
            "item": "CogCry0",
            "chance": 0.65,
            "chanceOrBetter": 1,
            "boostLow": undefined,
            "boostHigh": undefined,
            "areaChance": undefined
        }),
        new JewelCogTierBase(1, <JewelCogTierModel>{
            "tier": 1,
            "name": "Ruby Cog",
            "item": "CogCry1",
            "chance": 0.22749999999999998,
            "chanceOrBetter": 0.35,
            "boostLow": 53,
            "boostHigh": 63,
            "areaChance": 0.5005
        }),
        new JewelCogTierBase(2, <JewelCogTierModel>{
            "tier": 2,
            "name": "Amethyst Cog",
            "item": "CogCry2",
            "chance": 0.07962499999999999,
            "chanceOrBetter": 0.12249999999999998,
            "boostLow": 76,
            "boostHigh": 86,
            "areaChance": 0.5005
        }),
        new JewelCogTierBase(3, <JewelCogTierModel>{
            "tier": 3,
            "name": "Garnet Cog",
            "item": "CogCry3",
            "chance": 0.027868749999999994,
            "chanceOrBetter": 0.04287499999999999,
            "boostLow": 99,
            "boostHigh": 109,
            "areaChance": 0.5005
        }),
        new JewelCogTierBase(4, <JewelCogTierModel>{
            "tier": 4,
            "name": "Emerald Cog",
            "item": "CogCry4",
            "chance": 0.009754062499999999,
            "chanceOrBetter": 0.015006249999999997,
            "boostLow": 122,
            "boostHigh": 132,
            "areaChance": 0.5005
        }),
        new JewelCogTierBase(5, <JewelCogTierModel>{
            "tier": 5,
            "name": "Bluegem Cog",
            "item": "CogCry5",
            "chance": 0.005252187499999998,
            "chanceOrBetter": 0.005252187499999998,
            "boostLow": 145,
            "boostHigh": 155,
            "areaChance": 0.5005
        })    
]
}
