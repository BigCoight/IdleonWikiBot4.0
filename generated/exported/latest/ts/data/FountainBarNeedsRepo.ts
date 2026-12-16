import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initFountainBarNeedsRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "fountain_rules",
            "rule": "FountainBar_REQ",
            "row": "1",
            "value": 36000
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "fountain_rules",
            "rule": "FountainBar_REQ",
            "row": "2",
            "value": 90000
        })    
]
}
