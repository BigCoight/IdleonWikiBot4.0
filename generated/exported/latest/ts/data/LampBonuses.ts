import { RuleAnswersModel } from '../model/ruleAnswersModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class RuleAnswersBase { constructor(public index: number, public data: RuleAnswersModel) { } }



export const initLampBonuses = () => {
    return [    
        new RuleAnswersBase(0, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        0,
                        0
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        0,
                        1
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        0,
                        2
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                }
            ]
        }),
        new RuleAnswersBase(1, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        1,
                        0
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        1,
                        1
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        1,
                        2
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                }
            ]
        }),
        new RuleAnswersBase(2, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        2,
                        0
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        2,
                        1
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        2,
                        2
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                }
            ]
        }),
        new RuleAnswersBase(3, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        3,
                        0
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        3,
                        1
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        3,
                        2
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                }
            ]
        }),
        new RuleAnswersBase(4, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        4,
                        0
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        4,
                        1
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                },
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        4,
                        2
                    ],
                    "input": "L",
                    "named": undefined,
                    "page": {}
                }
            ]
        }),
        new RuleAnswersBase(5, <RuleAnswersModel>{
            "answers": [
                {
                    "fact": "buff_cavern_rules",
                    "rule": "LampBonuses",
                    "arguments": [
                        99,
                        0
                    ],
                    "input": "infinite",
                    "named": "L",
                    "page": {}
                }
            ]
        })    
]
}
