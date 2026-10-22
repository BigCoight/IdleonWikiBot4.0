import { MenagerieCostGrowthGroupModel } from '../model/menagerieCostGrowthGroupModel';
import { MenagerieCostGrowthModel } from '../model/menagerieCostGrowthModel';

export class MenagerieCostGrowthBase { constructor(public index: number, public data: MenagerieCostGrowthModel) { } }



export const initMenagerieCostGrowthFacts = () => {
    return [    
        new MenagerieCostGrowthBase(0, <MenagerieCostGrowthModel>{
            "groups": [
                {
                    "boosts": [
                        8,
                        10,
                        12
                    ],
                    "growth": 35
                },
                {
                    "boosts": [
                        17,
                        5,
                        2
                    ],
                    "growth": 22.8
                },
                {
                    "boosts": [
                        6
                    ],
                    "growth": 3.5
                },
                {
                    "boosts": [
                        0,
                        1,
                        7
                    ],
                    "growth": 2.1
                }
            ],
            "otherwise": 1.3
        })    
]
}
