import { CompanionFoodModel } from '../model/companionFoodModel';

export class CompanionFoodBase { constructor(public index: number, public data: CompanionFoodModel) { } }



export const initCompanionFoodFacts = () => {
    return [    
        new CompanionFoodBase(0, <CompanionFoodModel>{
            "banner": "legacy",
            "tier": 0,
            "cost": 100,
            "multiplier": 1,
            "bandOdds": [],
            "boxesToReach": 0,
            "goal": 5
        }),
        new CompanionFoodBase(1, <CompanionFoodModel>{
            "banner": "legacy",
            "tier": 1,
            "cost": 120,
            "multiplier": 1.25,
            "bandOdds": [],
            "boxesToReach": 5,
            "goal": 8
        }),
        new CompanionFoodBase(2, <CompanionFoodModel>{
            "banner": "legacy",
            "tier": 2,
            "cost": 150,
            "multiplier": 1.6,
            "bandOdds": [],
            "boxesToReach": 13,
            "goal": 10
        }),
        new CompanionFoodBase(3, <CompanionFoodModel>{
            "banner": "legacy",
            "tier": 3,
            "cost": 180,
            "multiplier": 2,
            "bandOdds": [],
            "boxesToReach": 23,
            "goal": 15
        }),
        new CompanionFoodBase(4, <CompanionFoodModel>{
            "banner": "legacy",
            "tier": 4,
            "cost": 250,
            "multiplier": 3,
            "bandOdds": [],
            "boxesToReach": 38,
            "goal": 200
        }),
        new CompanionFoodBase(5, <CompanionFoodModel>{
            "banner": "other",
            "tier": 0,
            "cost": 70,
            "multiplier": undefined,
            "bandOdds": [
                0.2,
                0.4,
                0.4,
                1.33,
                1.33,
                1.33,
                5,
                5,
                5,
                26.66,
                26.66,
                26.66
            ],
            "boxesToReach": undefined,
            "goal": 10
        }),
        new CompanionFoodBase(6, <CompanionFoodModel>{
            "banner": "other",
            "tier": 1,
            "cost": 130,
            "multiplier": undefined,
            "bandOdds": [
                0.6,
                0.7,
                0.7,
                2.66,
                2.66,
                2.66,
                8.33,
                8.33,
                8.33,
                21.66,
                21.66,
                21.66
            ],
            "boxesToReach": undefined,
            "goal": 10
        }),
        new CompanionFoodBase(7, <CompanionFoodModel>{
            "banner": "other",
            "tier": 2,
            "cost": 200,
            "multiplier": undefined,
            "bandOdds": [
                1.4,
                1.25,
                1.25,
                6,
                6,
                6,
                13.36,
                13.36,
                13.36,
                12.66,
                12.66,
                12.66
            ],
            "boxesToReach": undefined,
            "goal": 20
        }),
        new CompanionFoodBase(8, <CompanionFoodModel>{
            "banner": "other",
            "tier": 3,
            "cost": 250,
            "multiplier": undefined,
            "bandOdds": [
                3,
                2.25,
                2.25,
                8,
                8,
                8,
                18.83,
                18.83,
                18.83,
                4,
                4,
                4
            ],
            "boxesToReach": undefined,
            "goal": 30
        })    
]
}
