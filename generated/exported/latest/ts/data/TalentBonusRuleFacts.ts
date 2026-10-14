import { TalentBonusRuleModel } from '../model/talentBonusRuleModel';
import { TalentBoundModel } from '../model/talentBoundModel';
import { TalentBuffModel } from '../model/talentBuffModel';
import { TalentCastModel } from '../model/talentCastModel';

export class TalentBonusRuleBase { constructor(public index: number, public data: TalentBonusRuleModel) { } }



export const initTalentBonusRuleFacts = () => {
    return [    
        new TalentBonusRuleBase(0, <TalentBonusRuleModel>{
            "talent": 32,
            "bounds": [
                {
                    "bonus": 2,
                    "most": 70,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(1, <TalentBonusRuleModel>{
            "talent": 40,
            "bounds": [],
            "buff": {
                "seconds": 600,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(2, <TalentBonusRuleModel>{
            "talent": 46,
            "bounds": [],
            "buff": {
                "seconds": 20,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(3, <TalentBonusRuleModel>{
            "talent": 59,
            "bounds": [
                {
                    "bonus": 1,
                    "most": 1.2,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(4, <TalentBonusRuleModel>{
            "talent": 107,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 2
            },
            "casts": []
        }),
        new TalentBonusRuleBase(5, <TalentBonusRuleModel>{
            "talent": 108,
            "bounds": [],
            "buff": {
                "seconds": 120,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(6, <TalentBonusRuleModel>{
            "talent": 122,
            "bounds": [],
            "buff": {
                "seconds": 10,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(7, <TalentBonusRuleModel>{
            "talent": 124,
            "bounds": [],
            "buff": {
                "seconds": 240,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(8, <TalentBonusRuleModel>{
            "talent": 135,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 1
            },
            "casts": []
        }),
        new TalentBonusRuleBase(9, <TalentBonusRuleModel>{
            "talent": 167,
            "bounds": [],
            "buff": {
                "seconds": 60,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(10, <TalentBonusRuleModel>{
            "talent": 198,
            "bounds": [],
            "buff": {
                "seconds": 300,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(11, <TalentBonusRuleModel>{
            "talent": 205,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(12, <TalentBonusRuleModel>{
            "talent": 207,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(13, <TalentBonusRuleModel>{
            "talent": 230,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(14, <TalentBonusRuleModel>{
            "talent": 231,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(15, <TalentBonusRuleModel>{
            "talent": 232,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(16, <TalentBonusRuleModel>{
            "talent": 236,
            "bounds": [
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(17, <TalentBonusRuleModel>{
            "talent": 237,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(18, <TalentBonusRuleModel>{
            "talent": 238,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(19, <TalentBonusRuleModel>{
            "talent": 270,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 10
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(20, <TalentBonusRuleModel>{
            "talent": 286,
            "bounds": [
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 20
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(21, <TalentBonusRuleModel>{
            "talent": 302,
            "bounds": [],
            "buff": {
                "seconds": 30,
                "raisedBy": 424,
                "raisedBonus": 1,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(22, <TalentBonusRuleModel>{
            "talent": 310,
            "bounds": [
                {
                    "bonus": 2,
                    "most": 99,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(23, <TalentBonusRuleModel>{
            "talent": 313,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(24, <TalentBonusRuleModel>{
            "talent": 316,
            "bounds": [
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(25, <TalentBonusRuleModel>{
            "talent": 317,
            "bounds": [],
            "buff": {
                "seconds": 18,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(26, <TalentBonusRuleModel>{
            "talent": 318,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 10
                }
            ],
            "buff": {
                "seconds": 360,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(27, <TalentBonusRuleModel>{
            "talent": 319,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 1
            },
            "casts": []
        }),
        new TalentBonusRuleBase(28, <TalentBonusRuleModel>{
            "talent": 373,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(29, <TalentBonusRuleModel>{
            "talent": 423,
            "bounds": [],
            "buff": {
                "seconds": 300,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(30, <TalentBonusRuleModel>{
            "talent": 429,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(31, <TalentBonusRuleModel>{
            "talent": 431,
            "bounds": [
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(32, <TalentBonusRuleModel>{
            "talent": 432,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(33, <TalentBonusRuleModel>{
            "talent": 451,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 20
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(34, <TalentBonusRuleModel>{
            "talent": 466,
            "bounds": [
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 20
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(35, <TalentBonusRuleModel>{
            "talent": 467,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 10
                },
                {
                    "bonus": 2,
                    "most": undefined,
                    "least": 0.2
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(36, <TalentBonusRuleModel>{
            "talent": 468,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 2
            },
            "casts": []
        }),
        new TalentBonusRuleBase(37, <TalentBonusRuleModel>{
            "talent": 469,
            "bounds": [],
            "buff": {
                "seconds": 90,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(38, <TalentBonusRuleModel>{
            "talent": 475,
            "bounds": [],
            "buff": {
                "seconds": 60,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(39, <TalentBonusRuleModel>{
            "talent": 478,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(40, <TalentBonusRuleModel>{
            "talent": 483,
            "bounds": [
                {
                    "bonus": 2,
                    "most": 4,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(41, <TalentBonusRuleModel>{
            "talent": 498,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 2
            },
            "casts": []
        }),
        new TalentBonusRuleBase(42, <TalentBonusRuleModel>{
            "talent": 499,
            "bounds": [],
            "buff": undefined,
            "casts": [
                {
                    "talent": 451,
                    "chance": 0.45
                },
                {
                    "talent": 466,
                    "chance": 0.33
                },
                {
                    "talent": 467,
                    "chance": 0.22
                }
            ]
        }),
        new TalentBonusRuleBase(43, <TalentBonusRuleModel>{
            "talent": 525,
            "bounds": [],
            "buff": {
                "seconds": undefined,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": 1
            },
            "casts": []
        }),
        new TalentBonusRuleBase(44, <TalentBonusRuleModel>{
            "talent": 596,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(45, <TalentBonusRuleModel>{
            "talent": 599,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                },
                {
                    "bonus": 2,
                    "most": 10,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(46, <TalentBonusRuleModel>{
            "talent": 615,
            "bounds": [],
            "buff": {
                "seconds": 15,
                "raisedBy": undefined,
                "raisedBonus": undefined,
                "bonus": undefined
            },
            "casts": []
        }),
        new TalentBonusRuleBase(47, <TalentBonusRuleModel>{
            "talent": 624,
            "bounds": [
                {
                    "bonus": 1,
                    "most": 25,
                    "least": undefined
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(48, <TalentBonusRuleModel>{
            "talent": 625,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        }),
        new TalentBonusRuleBase(49, <TalentBonusRuleModel>{
            "talent": 630,
            "bounds": [
                {
                    "bonus": 1,
                    "most": undefined,
                    "least": 1
                }
            ],
            "buff": undefined,
            "casts": []
        })    
]
}
