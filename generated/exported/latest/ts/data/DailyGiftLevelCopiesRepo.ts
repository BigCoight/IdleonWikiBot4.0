import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initDailyGiftLevelCopiesRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "0:0",
            "value": 1
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "0:1",
            "value": 2
        }),
        new RuleValueBase(2, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "0:2",
            "value": 3
        }),
        new RuleValueBase(3, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "1:0",
            "value": 1
        }),
        new RuleValueBase(4, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "1:1",
            "value": 2
        }),
        new RuleValueBase(5, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "1:2",
            "value": 3
        }),
        new RuleValueBase(6, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "2:0",
            "value": 1
        }),
        new RuleValueBase(7, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "2:1",
            "value": 2
        }),
        new RuleValueBase(8, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "2:2",
            "value": 3
        }),
        new RuleValueBase(9, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "3:0",
            "value": 1
        }),
        new RuleValueBase(10, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "3:1",
            "value": 2
        }),
        new RuleValueBase(11, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "3:2",
            "value": 3
        }),
        new RuleValueBase(12, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "4:0",
            "value": 1
        }),
        new RuleValueBase(13, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "4:1",
            "value": 2
        }),
        new RuleValueBase(14, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "PlushieLvREQ",
            "row": "4:2",
            "value": 3
        })    
]
}
