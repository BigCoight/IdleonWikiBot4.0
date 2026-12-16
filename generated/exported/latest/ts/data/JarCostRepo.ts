import { RuleStepModel } from '../model/ruleStepModel';

export class RuleStepBase { constructor(public index: number, public data: RuleStepModel) { } }



export const initJarCostRepo = () => {
    return [    
        new RuleStepBase(0, <RuleStepModel>{
            "fact": "buff_cavern_rules",
            "rule": "JarNewJar_Cost",
            "arguments": [],
            "slotAttribute": "Holes",
            "slotPath": [
                11,
                37
            ],
            "input": undefined,
            "shown": "round"
        })    
]
}
