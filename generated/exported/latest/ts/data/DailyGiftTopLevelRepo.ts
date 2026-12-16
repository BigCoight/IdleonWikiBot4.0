import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initDailyGiftTopLevelRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvMax",
            "row": "PlushieLvMax",
            "value": 2
        })    
]
}
