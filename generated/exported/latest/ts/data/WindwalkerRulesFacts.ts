import { WeaknessStepModel } from '../model/weaknessStepModel';
import { WindwalkerRulesModel } from '../model/windwalkerRulesModel';

export class WindwalkerRulesBase { constructor(public index: number, public data: WindwalkerRulesModel) { } }



export const initWindwalkerRulesFacts = () => {
    return [    
        new WindwalkerRulesBase(0, <WindwalkerRulesModel>{
            "hpBase": 400,
            "hpConstant": 123,
            "hpPowerScale": 2,
            "hpPower": 3.5,
            "hpSquareScale": 50,
            "hpGrowth": 2.4,
            "weaknessBelow": [
                {
                    "below": 50,
                    "element": 0
                },
                {
                    "below": 100,
                    "element": 3
                },
                {
                    "below": 150,
                    "element": 2
                },
                {
                    "below": 200,
                    "element": 1
                }
            ],
            "weaknessColumn": 11,
            "elements": [
                "Fire",
                "Wind",
                "Grass",
                "Ice"
            ],
            "surplusColumn": 10,
            "surplusWord": "Path",
            "surplusTimes": 3,
            "surplusAdd": 12,
            "surplusGrowth": 1.1,
            "dustFloor": 6.2,
            "costDivisor": 2,
            "groupBase": 3.69,
            "groupList": 105,
            "groupScale": 27
        })    
]
}
