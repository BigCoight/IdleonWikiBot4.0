import { FrameBobModel } from '../model/frameBobModel';
import { FrameRuleModel } from '../model/frameRuleModel';
import { FrameRulesModel } from '../model/frameRulesModel';
import { FrameSquashModel } from '../model/frameSquashModel';

export class FrameRulesBase { constructor(public index: number, public data: FrameRulesModel) { } }



export const initFrameRulesFacts = () => {
    return [    
        new FrameRulesBase(0, <FrameRulesModel>{
            "rules": [
                {
                    "animation": "Bandit_Bob",
                    "checks": [
                        {
                            "at": [
                                6
                            ],
                            "to": [
                                7,
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        }
                    ]
                },
                {
                    "animation": "Mr_Pigibank",
                    "checks": [
                        {
                            "at": [
                                4
                            ],
                            "to": [
                                5,
                                0
                            ],
                            "keeps": false,
                            "every": 2000
                        }
                    ]
                },
                {
                    "animation": "Goldric",
                    "checks": [
                        {
                            "at": [
                                5
                            ],
                            "to": [
                                6,
                                0
                            ],
                            "keeps": true,
                            "every": 2000
                        }
                    ]
                },
                {
                    "animation": "Promotheus",
                    "checks": [
                        {
                            "at": [
                                0
                            ],
                            "to": [
                                1
                            ],
                            "keeps": false,
                            "every": 2000
                        },
                        {
                            "at": [],
                            "to": [
                                7,
                                0
                            ],
                            "keeps": true,
                            "every": 950
                        }
                    ]
                },
                {
                    "animation": "Postboy_Pablob",
                    "checks": [
                        {
                            "at": [
                                0
                            ],
                            "to": [
                                1,
                                13,
                                0
                            ],
                            "keeps": false,
                            "every": 2000
                        },
                        {
                            "at": [
                                12
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 2000
                        }
                    ]
                },
                {
                    "animation": "Picnic_Stowaway",
                    "checks": [
                        {
                            "at": [
                                0
                            ],
                            "to": [
                                0
                            ],
                            "keeps": true,
                            "every": 2000
                        },
                        {
                            "at": [
                                5,
                                12
                            ],
                            "to": [
                                6,
                                0
                            ],
                            "keeps": false,
                            "every": 2000
                        }
                    ]
                },
                {
                    "animation": "Anvil",
                    "checks": [
                        {
                            "at": [
                                9
                            ],
                            "to": [
                                0
                            ],
                            "keeps": true,
                            "every": 400
                        }
                    ]
                },
                {
                    "animation": "AutoArm",
                    "checks": [
                        {
                            "at": [
                                2,
                                10
                            ],
                            "to": [
                                3,
                                11
                            ],
                            "keeps": true,
                            "every": 400
                        }
                    ]
                },
                {
                    "animation": "Chest",
                    "checks": [
                        {
                            "at": [
                                4
                            ],
                            "to": [
                                4,
                                5
                            ],
                            "keeps": false,
                            "every": 400
                        },
                        {
                            "at": [
                                10
                            ],
                            "to": [
                                0
                            ],
                            "keeps": true,
                            "every": 400
                        }
                    ]
                },
                {
                    "animation": "SpikeTrap",
                    "checks": [
                        {
                            "at": [
                                10
                            ],
                            "to": [
                                10
                            ],
                            "keeps": true,
                            "every": 400
                        }
                    ]
                },
                {
                    "animation": "ButtonG",
                    "checks": [
                        {
                            "at": [
                                0,
                                6
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 100
                        },
                        {
                            "at": [
                                0
                            ],
                            "to": [
                                1
                            ],
                            "keeps": true,
                            "every": undefined
                        }
                    ]
                },
                {
                    "animation": "GrassShopKeep",
                    "checks": [
                        {
                            "at": [
                                3
                            ],
                            "to": [
                                10,
                                4,
                                0,
                                2
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                9
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                16
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        }
                    ]
                },
                {
                    "animation": "Shop4",
                    "checks": [
                        {
                            "at": [
                                7
                            ],
                            "to": [
                                8,
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        }
                    ]
                },
                {
                    "animation": "DesShop",
                    "checks": [
                        {
                            "at": [
                                24
                            ],
                            "to": [
                                11,
                                3,
                                0,
                                23
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [],
                            "to": [
                                23
                            ],
                            "keeps": true,
                            "every": 1010
                        },
                        {
                            "at": [],
                            "to": [
                                23
                            ],
                            "keeps": true,
                            "every": 870
                        }
                    ]
                },
                {
                    "animation": "Shop",
                    "checks": [
                        {
                            "at": [
                                37
                            ],
                            "to": [
                                21,
                                9,
                                0,
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [],
                            "to": [
                                37
                            ],
                            "keeps": true,
                            "every": 5600
                        },
                        {
                            "at": [],
                            "to": [
                                37
                            ],
                            "keeps": true,
                            "every": 2700
                        },
                        {
                            "at": [],
                            "to": [
                                37
                            ],
                            "keeps": true,
                            "every": 1710
                        }
                    ]
                },
                {
                    "animation": "Shoppy7",
                    "checks": [
                        {
                            "at": [
                                6
                            ],
                            "to": [
                                13,
                                7,
                                19,
                                30,
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                12
                            ],
                            "to": [
                                4
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                18
                            ],
                            "to": [
                                5
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                29
                            ],
                            "to": [
                                4
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                24
                            ],
                            "to": [
                                25
                            ],
                            "keeps": true,
                            "every": 0
                        }
                    ]
                },
                {
                    "animation": "W6shop",
                    "checks": [
                        {
                            "at": [
                                0
                            ],
                            "to": [
                                1
                            ],
                            "keeps": true,
                            "every": 100
                        },
                        {
                            "at": [
                                13
                            ],
                            "to": [
                                14,
                                8
                            ],
                            "keeps": true,
                            "every": 100
                        }
                    ]
                },
                {
                    "animation": "Skull",
                    "checks": [
                        {
                            "at": [
                                0,
                                6,
                                13,
                                20
                            ],
                            "to": [
                                14,
                                1,
                                7
                            ],
                            "keeps": true,
                            "every": 1000
                        },
                        {
                            "at": [
                                20
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 1000
                        },
                        {
                            "at": [
                                27
                            ],
                            "to": [
                                21
                            ],
                            "keeps": false,
                            "every": 100
                        },
                        {
                            "at": [],
                            "to": [
                                1,
                                21
                            ],
                            "keeps": true,
                            "every": undefined
                        }
                    ]
                },
                {
                    "animation": "CoralBoi",
                    "checks": [
                        {
                            "at": [
                                0,
                                1,
                                2,
                                3,
                                4,
                                5,
                                6,
                                7,
                                8,
                                9,
                                10,
                                11,
                                12
                            ],
                            "to": [
                                13
                            ],
                            "keeps": true,
                            "every": 0
                        },
                        {
                            "at": [
                                12
                            ],
                            "to": [
                                0
                            ],
                            "keeps": false,
                            "every": 0
                        },
                        {
                            "at": [
                                25
                            ],
                            "to": [
                                13
                            ],
                            "keeps": false,
                            "every": 0
                        }
                    ]
                }
            ],
            "bobs": [
                {
                    "animation": "Whattso",
                    "amplitude": 3,
                    "step": 11,
                    "everyMs": 100
                }
            ],
            "squashes": [
                {
                    "animation": "JellyCube",
                    "rest": [
                        2.3,
                        2.4
                    ],
                    "out": [
                        2.7,
                        1.8
                    ],
                    "outMs": 2600,
                    "back": [
                        2.3,
                        2.4
                    ],
                    "backMs": 2200,
                    "everyMs": 4800
                }
            ]
        })    
]
}
