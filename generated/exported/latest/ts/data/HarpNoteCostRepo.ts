import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initHarpNoteCostRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "buff_cavern_rules",
            "rule": "HarpNewNote_Cost",
            "arguments": [],
            "slotAttribute": "Holes",
            "slotPath": [
                11,
                20
            ],
            "input": undefined,
            "shown": undefined
        })    
]
}
