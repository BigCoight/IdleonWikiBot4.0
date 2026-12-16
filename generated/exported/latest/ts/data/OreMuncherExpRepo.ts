import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initOreMuncherExpRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "ore_munch_rules",
            "rule": "ExpReq",
            "arguments": [
                0,
                0
            ],
            "slotAttribute": "Research",
            "slotPath": [
                19,
                0
            ],
            "input": undefined,
            "shown": undefined
        })    
]
}
