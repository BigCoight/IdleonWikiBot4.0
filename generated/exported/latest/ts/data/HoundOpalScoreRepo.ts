import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initHoundOpalScoreRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "HoundNextOpalScoreReq",
            "arguments": [],
            "slotAttribute": "Holes",
            "slotPath": [
                7,
                2
            ],
            "input": undefined,
            "shown": "round"
        })    
]
}
