import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initBellPingCostRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "BellEXPreq",
            "arguments": [
                1
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                18,
                3
            ],
            "input": undefined,
            "shown": "floor"
        })    
]
}
