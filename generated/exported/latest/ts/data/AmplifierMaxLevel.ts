import { RuleTestedModel } from '../model/ruleTestedModel';

export class RuleTestedBase { constructor(public index: number, public data: RuleTestedModel) { } }



export const initAmplifierMaxLevel = () => {
    return [    
        new RuleTestedBase(0, <RuleTestedModel>{
            "level": 0,
            "value": 100
        }),
        new RuleTestedBase(1, <RuleTestedModel>{
            "level": 0,
            "value": 100
        }),
        new RuleTestedBase(2, <RuleTestedModel>{
            "level": 0,
            "value": 20
        }),
        new RuleTestedBase(3, <RuleTestedModel>{
            "level": 0,
            "value": 100
        }),
        new RuleTestedBase(4, <RuleTestedModel>{
            "level": 0,
            "value": 30
        }),
        new RuleTestedBase(5, <RuleTestedModel>{
            "level": 0,
            "value": 20
        }),
        new RuleTestedBase(6, <RuleTestedModel>{
            "level": 0,
            "value": 24
        }),
        new RuleTestedBase(7, <RuleTestedModel>{
            "level": 0,
            "value": 40
        })    
]
}
