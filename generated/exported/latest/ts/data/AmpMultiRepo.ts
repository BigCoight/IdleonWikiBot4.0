import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initAmpMultiRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                0
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                0
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(1, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                1
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                1
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(2, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                2
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                2
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(3, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                3
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                3
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(4, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                4
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                4
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(5, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                5
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                5
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(6, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                6
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                6
            ],
            "input": undefined,
            "shown": undefined
        }),
        new RuleStepBase(7, <RuleStepModel>{
            "fact": "den_rules",
            "rule": "AmpMulti",
            "arguments": [
                7
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                12,
                7
            ],
            "input": undefined,
            "shown": undefined
        })    
]
}
