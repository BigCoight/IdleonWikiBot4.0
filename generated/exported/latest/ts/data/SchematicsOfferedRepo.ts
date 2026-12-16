import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initSchematicsOfferedRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "workshop_rules",
            "rule": "SchematicsAvailable",
            "arguments": [
                0,
                0
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1,
                1
            ],
            "input": undefined,
            "shown": undefined
        })    
]
}
