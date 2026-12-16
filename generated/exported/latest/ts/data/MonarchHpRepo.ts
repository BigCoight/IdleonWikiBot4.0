import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initMonarchHpRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MonarchHP",
            "arguments": [],
            "slotAttribute": "Holes",
            "slotPath": [
                11,
                26
            ],
            "input": undefined,
            "shown": "round"
        })    
]
}
