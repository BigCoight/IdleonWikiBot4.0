import { RuleTestedModel } from '../model/ruleTestedModel';

export class RuleTestedBase { constructor(public index: number, public data: RuleTestedModel) { } }



export const initArcadeLevelBonusRepo = () => {
    return [    
        new RuleTestedBase(0, <RuleTestedModel>{
            "level": 101,
            "value": 202
        }),
        new RuleTestedBase(1, <RuleTestedModel>{
            "level": 102,
            "value": 612
        })    
]
}
