import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initFountainBarSpeedRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "fountain_rules",
            "rule": "FountainBar_Speed",
            "row": "1",
            "value": 1
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "fountain_rules",
            "rule": "FountainBar_Speed",
            "row": "2",
            "value": 1
        })    
]
}
