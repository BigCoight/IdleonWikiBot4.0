import { RuleTestedModel } from '../model/ruleTestedModel';

export class RuleTestedBase { constructor(public index: number, public data: RuleTestedModel) { } }



export const initGambitNeedRepo = () => {
    return [    
        new RuleTestedBase(0, <RuleTestedModel>{
            "level": 0,
            "value": 3000
        }),
        new RuleTestedBase(1, <RuleTestedModel>{
            "level": 0,
            "value": 5024
        }),
        new RuleTestedBase(2, <RuleTestedModel>{
            "level": 0,
            "value": 8668
        }),
        new RuleTestedBase(3, <RuleTestedModel>{
            "level": 0,
            "value": 14803
        }),
        new RuleTestedBase(4, <RuleTestedModel>{
            "level": 0,
            "value": 24685
        }),
        new RuleTestedBase(5, <RuleTestedModel>{
            "level": 0,
            "value": 40110
        }),
        new RuleTestedBase(6, <RuleTestedModel>{
            "level": 0,
            "value": 63624
        }),
        new RuleTestedBase(7, <RuleTestedModel>{
            "level": 0,
            "value": 98805
        }),
        new RuleTestedBase(8, <RuleTestedModel>{
            "level": 0,
            "value": 150656
        }),
        new RuleTestedBase(9, <RuleTestedModel>{
            "level": 0,
            "value": 226127
        }),
        new RuleTestedBase(10, <RuleTestedModel>{
            "level": 0,
            "value": 334828
        }),
        new RuleTestedBase(11, <RuleTestedModel>{
            "level": 0,
            "value": 489986
        }),
        new RuleTestedBase(12, <RuleTestedModel>{
            "level": 0,
            "value": 709732
        }),
        new RuleTestedBase(13, <RuleTestedModel>{
            "level": 0,
            "value": 1018829
        }),
        new RuleTestedBase(14, <RuleTestedModel>{
            "level": 0,
            "value": 1450981
        }),
        new RuleTestedBase(15, <RuleTestedModel>{
            "level": 0,
            "value": 2051926
        }),
        new RuleTestedBase(16, <RuleTestedModel>{
            "level": 0,
            "value": 2883556
        }),
        new RuleTestedBase(17, <RuleTestedModel>{
            "level": 0,
            "value": 4029398
        }),
        new RuleTestedBase(18, <RuleTestedModel>{
            "level": 0,
            "value": 5601913
        })    
]
}
