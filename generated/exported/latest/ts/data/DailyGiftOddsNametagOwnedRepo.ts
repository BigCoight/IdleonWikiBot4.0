import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initDailyGiftOddsNametagOwnedRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:0",
            "value": 0.05
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:1",
            "value": 0
        }),
        new RuleValueBase(2, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:2",
            "value": 0.01
        }),
        new RuleValueBase(3, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:3",
            "value": 0.01
        }),
        new RuleValueBase(4, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:4",
            "value": 0.07
        }),
        new RuleValueBase(5, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:5",
            "value": 0.09
        }),
        new RuleValueBase(6, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:6",
            "value": 0.09
        }),
        new RuleValueBase(7, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:7",
            "value": 0.13
        }),
        new RuleValueBase(8, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "0:8",
            "value": 0.55
        }),
        new RuleValueBase(9, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:0",
            "value": 0.05
        }),
        new RuleValueBase(10, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:1",
            "value": 0
        }),
        new RuleValueBase(11, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:2",
            "value": 0.01
        }),
        new RuleValueBase(12, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:3",
            "value": 0.01
        }),
        new RuleValueBase(13, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:4",
            "value": 0.07
        }),
        new RuleValueBase(14, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:5",
            "value": 0.09
        }),
        new RuleValueBase(15, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:6",
            "value": 0.09
        }),
        new RuleValueBase(16, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:7",
            "value": 0.13
        }),
        new RuleValueBase(17, <RuleValueModel>{
            "fact": "daily_gift_rules",
            "rule": "RewardOdds",
            "row": "1:8",
            "value": 0.55
        })    
]
}
