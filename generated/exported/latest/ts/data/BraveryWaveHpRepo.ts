import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initBraveryWaveHpRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "cavern_rules",
            "rule": "Bravery_MonsterHP",
            "arguments": [],
            "slotAttribute": "",
            "slotPath": [],
            "input": "wave",
            "shown": "round"
        })    
]
}
