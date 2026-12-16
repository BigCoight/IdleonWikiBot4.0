import { RuleValueModel } from '../model/ruleValueModel';

export class RuleValueBase { constructor(public index: number, public data: RuleValueModel) { } }



export const initTomeWishChanceRepo = () => {
    return [    
        new RuleValueBase(0, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "0",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(1, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "1",
            "value": 0.0125
        }),
        new RuleValueBase(2, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "2",
            "value": 0.014285714285714285
        }),
        new RuleValueBase(3, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "3",
            "value": 0.016666666666666666
        }),
        new RuleValueBase(4, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "4",
            "value": 0.02
        }),
        new RuleValueBase(5, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "5",
            "value": 0.025
        }),
        new RuleValueBase(6, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "6",
            "value": 0.03333333333333333
        }),
        new RuleValueBase(7, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "7",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(8, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "8",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(9, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "9",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(10, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "10",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(11, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "11",
            "value": 0.011111111111111112
        }),
        new RuleValueBase(12, <RuleValueModel>{
            "fact": "tome_wish_rules",
            "rule": "TomeWish_chance",
            "row": "-1",
            "value": 0.008333333333333333
        })    
]
}
