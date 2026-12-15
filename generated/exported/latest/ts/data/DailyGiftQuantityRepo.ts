import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initDailyGiftQuantityRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardQTY",
            "row": "0",
            "value": 1
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardQTY",
            "row": "1",
            "value": 5
        })    
]
}
