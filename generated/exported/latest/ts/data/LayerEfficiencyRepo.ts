import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initLayerEfficiencyRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MotherlodeEffBase",
            "arguments": [
                0
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                11
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(1, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MotherlodeEffBase",
            "arguments": [
                1
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                11
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(2, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MotherlodeEffBase",
            "arguments": [
                2
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                11
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(3, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "MotherlodeEffBase",
            "arguments": [
                3
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                11
            ],
            "input": undefined,
            "shown": undefined
        })    
]
}
