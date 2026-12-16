import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initGloomieKillsRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MushKillsLeft",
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
