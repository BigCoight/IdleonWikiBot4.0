import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initDailyGiftSetsOpenRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "SetsAvailable",
            "row": "SetsAvailable",
            "value": 1
        })    
]
}
