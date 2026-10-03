import { BoostCogAreaModel } from '../model/boostCogAreaModel';
import { BoostCogStatModel } from '../model/boostCogStatModel';
import { BoostCogTierModel } from '../model/boostCogTierModel';

export class BoostCogTierBase { constructor(public index: number, public data: BoostCogTierModel) { } }



export const initBoostCogTierRepo = () => {
    return [    
        new BoostCogTierBase(0, <BoostCogTierModel>{
            "tier": 0,
            "name": "Nooby",
            "boostChance": 0.1,
            "areas": [
                {
                    "area": "adjacent",
                    "name": "Adjay",
                    "chance": 0.5
                },
                {
                    "area": "diagonal",
                    "name": "Diggle",
                    "chance": 0.5
                }
            ],
            "stats": [
                {
                    "letter": "e",
                    "label": "% Build Rate",
                    "chance": 1,
                    "low": 5,
                    "high": 10
                }
            ]
        }),
        new BoostCogTierBase(1, <BoostCogTierModel>{
            "tier": 1,
            "name": "Decent",
            "boostChance": 0.25,
            "areas": [
                {
                    "area": "adjacent",
                    "name": "Adjay",
                    "chance": 0.4
                },
                {
                    "area": "diagonal",
                    "name": "Diggle",
                    "chance": 0.4
                },
                {
                    "area": "up",
                    "name": "Uppy",
                    "chance": 0.04999999999999999
                },
                {
                    "area": "down",
                    "name": "Downer",
                    "chance": 0.05009999999999999
                },
                {
                    "area": "left",
                    "name": "Leff",
                    "chance": 0.04994999999999998
                },
                {
                    "area": "right",
                    "name": "Rite",
                    "chance": 0.04994999999999998
                }
            ],
            "stats": [
                {
                    "letter": "e",
                    "label": "% Build Rate",
                    "chance": 0.7,
                    "low": 8,
                    "high": 15
                },
                {
                    "letter": "g",
                    "label": "% Flaggy Rate",
                    "chance": 0.30000000000000004,
                    "low": 8,
                    "high": 15
                }
            ]
        }),
        new BoostCogTierBase(2, <BoostCogTierModel>{
            "tier": 2,
            "name": "Superb",
            "boostChance": 0.1,
            "areas": [
                {
                    "area": "adjacent",
                    "name": "Adjay",
                    "chance": 0.3
                },
                {
                    "area": "diagonal",
                    "name": "Diggle",
                    "chance": 0.3
                },
                {
                    "area": "up",
                    "name": "Uppy",
                    "chance": 0.08000000000000002
                },
                {
                    "area": "down",
                    "name": "Downer",
                    "chance": 0.08016000000000002
                },
                {
                    "area": "left",
                    "name": "Leff",
                    "chance": 0.07992
                },
                {
                    "area": "right",
                    "name": "Rite",
                    "chance": 0.07992
                },
                {
                    "area": "row",
                    "name": "Rowow",
                    "chance": 0.039999999999999994
                },
                {
                    "area": "column",
                    "name": "Collumm",
                    "chance": 0.039999999999999994
                }
            ],
            "stats": [
                {
                    "letter": "e",
                    "label": "% Build Rate",
                    "chance": 0.65,
                    "low": 12,
                    "high": 40
                },
                {
                    "letter": "g",
                    "label": "% Flaggy Rate",
                    "chance": 0.13999999999999999,
                    "low": 12,
                    "high": 40
                },
                {
                    "letter": "f",
                    "label": "% Player Construct XP",
                    "chance": 0.105,
                    "low": 12,
                    "high": 40
                },
                {
                    "letter": "k",
                    "label": "% Nothing sowwy",
                    "chance": 0.105,
                    "low": 12,
                    "high": 40
                }
            ]
        }),
        new BoostCogTierBase(3, <BoostCogTierModel>{
            "tier": 3,
            "name": "Ulti",
            "boostChance": 0.1,
            "areas": [
                {
                    "area": "up",
                    "name": "Uppy",
                    "chance": 0.15
                },
                {
                    "area": "down",
                    "name": "Downer",
                    "chance": 0.1503
                },
                {
                    "area": "left",
                    "name": "Leff",
                    "chance": 0.14984999999999996
                },
                {
                    "area": "right",
                    "name": "Rite",
                    "chance": 0.14984999999999996
                },
                {
                    "area": "row",
                    "name": "Rowow",
                    "chance": 0.16000000000000003
                },
                {
                    "area": "column",
                    "name": "Collumm",
                    "chance": 0.192
                },
                {
                    "area": "corners",
                    "name": "Omni",
                    "chance": 0.04799999999999999
                }
            ],
            "stats": [
                {
                    "letter": "e",
                    "label": "% Build Rate",
                    "chance": 0.5,
                    "low": 20,
                    "high": 65
                },
                {
                    "letter": "g",
                    "label": "% Flaggy Rate",
                    "chance": 0.15,
                    "low": 20,
                    "high": 65
                },
                {
                    "letter": "f",
                    "label": "% Player Construct XP",
                    "chance": 0.105,
                    "low": 20,
                    "high": 65
                },
                {
                    "letter": "j",
                    "label": "% Speed to Flags",
                    "chance": 0.24499999999999997,
                    "low": 20,
                    "high": 65
                }
            ]
        })    
]
}
