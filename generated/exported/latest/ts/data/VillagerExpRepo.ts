import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initVillagerExpRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                0
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(1, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                1
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(2, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                2
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(3, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                3
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(4, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                4
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(5, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                5
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(6, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                6
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        }),
        new RuleStepBase(7, <RuleStepModel>{
            "fact": "villager_rules",
            "rule": "VillagerExpREQ",
            "arguments": [
                7
            ],
            "slotAttribute": "Holes",
            "slotPath": [
                1
            ],
            "input": undefined,
            "shown": "round"
        })    
]
}
