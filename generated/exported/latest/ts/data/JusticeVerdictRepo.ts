import { JusticeAppearanceModel } from '../model/justiceAppearanceModel';
import { JusticeChangeModel } from '../model/justiceChangeModel';
import { JusticeTestModel } from '../model/justiceTestModel';
import { JusticeVerdictModel } from '../model/justiceVerdictModel';

export class JusticeVerdictBase { constructor(public index: number, public data: JusticeVerdictModel) { } }



export const initJusticeVerdictRepo = () => {
    return [    
        new JusticeVerdictBase(0, <JusticeVerdictModel>{
            "index": 0,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(1, <JusticeVerdictModel>{
            "index": 1,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(2, <JusticeVerdictModel>{
            "index": 2,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "StudentLoanInvest",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(3, <JusticeVerdictModel>{
            "index": 3,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+2*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "0",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(4, <JusticeVerdictModel>{
            "index": 4,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(5, <JusticeVerdictModel>{
            "index": 5,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(6, <JusticeVerdictModel>{
            "index": 6,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(7, <JusticeVerdictModel>{
            "index": 7,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(8, <JusticeVerdictModel>{
            "index": 8,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(9, <JusticeVerdictModel>{
            "index": 9,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(10, <JusticeVerdictModel>{
            "index": 10,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(11, <JusticeVerdictModel>{
            "index": 11,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(12, <JusticeVerdictModel>{
            "index": 12,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "h",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(13, <JusticeVerdictModel>{
            "index": 13,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": "c",
                                    "op": "==",
                                    "value": 0,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": ">=",
                            "value": 3,
                            "chance": undefined,
                            "mark": "TimmyRejections",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(14, <JusticeVerdictModel>{
            "index": 14,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "c",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": "==",
                                    "value": 1,
                                    "chance": undefined,
                                    "mark": "BrokeDeath",
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(15, <JusticeVerdictModel>{
            "index": 15,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "c",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": "==",
                            "value": 1,
                            "chance": undefined,
                            "mark": "BrokeDeath",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.round(m+-1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 0,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 1,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 2,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(16, <JusticeVerdictModel>{
            "index": 16,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(17, <JusticeVerdictModel>{
            "index": 17,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(18, <JusticeVerdictModel>{
            "index": 18,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(19, <JusticeVerdictModel>{
            "index": 19,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(20, <JusticeVerdictModel>{
            "index": 20,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(21, <JusticeVerdictModel>{
            "index": 21,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": 5,
                            "at": 1,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": 3,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": ">",
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(22, <JusticeVerdictModel>{
            "index": 22,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": 5,
                            "at": 1,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": 3,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": ">",
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(23, <JusticeVerdictModel>{
            "index": 23,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(24, <JusticeVerdictModel>{
            "index": 24,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScripticusApprovePromise",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(25, <JusticeVerdictModel>{
            "index": 25,
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "h",
                            "op": ">",
                            "value": 2,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4*h/(h+20)",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(26, <JusticeVerdictModel>{
            "index": 26,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "BeanLoan",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "BeanLoan",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "0",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(27, <JusticeVerdictModel>{
            "index": 27,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.floor(c/2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(28, <JusticeVerdictModel>{
            "index": 28,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 0,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 1,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 2,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(29, <JusticeVerdictModel>{
            "index": 29,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "BeanDeal",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "BeanDeal",
                    "value": "2",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(30, <JusticeVerdictModel>{
            "index": 30,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(31, <JusticeVerdictModel>{
            "index": 31,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RejectTimmyDeal",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(32, <JusticeVerdictModel>{
            "index": 32,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(33, <JusticeVerdictModel>{
            "index": 33,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.round(m+-1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "m",
                            "op": ">=",
                            "value": 2,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(34, <JusticeVerdictModel>{
            "index": 34,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScripticusLoan",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(35, <JusticeVerdictModel>{
            "index": 35,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(36, <JusticeVerdictModel>{
            "index": 36,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "TimeBizInvestT",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimeBizInvestQ",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "TimeBizInvestT",
                    "value": "15",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(37, <JusticeVerdictModel>{
            "index": 37,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(38, <JusticeVerdictModel>{
            "index": 38,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(39, <JusticeVerdictModel>{
            "index": 39,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(40, <JusticeVerdictModel>{
            "index": 40,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c-1.65*approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(41, <JusticeVerdictModel>{
            "index": 41,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.round(h-1.65*approve_h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(42, <JusticeVerdictModel>{
            "index": 42,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.max(-2,Math.round(r-3))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(43, <JusticeVerdictModel>{
            "index": 43,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "CryptoInvest",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "CryptoInvest",
                    "value": "15",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(44, <JusticeVerdictModel>{
            "index": 44,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(45, <JusticeVerdictModel>{
            "index": 45,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(46, <JusticeVerdictModel>{
            "index": 46,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(47, <JusticeVerdictModel>{
            "index": 47,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(48, <JusticeVerdictModel>{
            "index": 48,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(49, <JusticeVerdictModel>{
            "index": 49,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(50, <JusticeVerdictModel>{
            "index": 50,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ScareLegal",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScareLegal",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(51, <JusticeVerdictModel>{
            "index": 51,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(52, <JusticeVerdictModel>{
            "index": 52,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(53, <JusticeVerdictModel>{
            "index": 53,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "RetireInvest",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RetireInvest",
                    "value": "10",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(54, <JusticeVerdictModel>{
            "index": 54,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.max(-1,Math.round(m-3))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(55, <JusticeVerdictModel>{
            "index": 55,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ChestMag",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ChestMag",
                    "value": "3",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(56, <JusticeVerdictModel>{
            "index": 56,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(57, <JusticeVerdictModel>{
            "index": 57,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(58, <JusticeVerdictModel>{
            "index": 58,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "PermaPop",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(59, <JusticeVerdictModel>{
            "index": 59,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ScareLegal",
                        "held": false,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": []
        }),
        new JusticeVerdictBase(60, <JusticeVerdictModel>{
            "index": 60,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+Math.abs(6*approve_c))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "1/3",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(61, <JusticeVerdictModel>{
            "index": 61,
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": false,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": ">=",
                            "value": 3,
                            "chance": undefined,
                            "mark": "DrinksHad",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "DrinksHad",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeVerdictBase(62, <JusticeVerdictModel>{
            "index": 62,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "HandLaw",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "HandLaw",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(63, <JusticeVerdictModel>{
            "index": 63,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "NoApprove",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "NoApprove",
                    "value": "3",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(64, <JusticeVerdictModel>{
            "index": 64,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "HaveMoreCoinsOrLoseHP",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(65, <JusticeVerdictModel>{
            "index": 65,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(c+.3*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(h-.2*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(66, <JusticeVerdictModel>{
            "index": 66,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(h+Math.min(h/3,.3*c))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(c-.2*c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(67, <JusticeVerdictModel>{
            "index": 67,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(68, <JusticeVerdictModel>{
            "index": 68,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(69, <JusticeVerdictModel>{
            "index": 69,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(70, <JusticeVerdictModel>{
            "index": 70,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(71, <JusticeVerdictModel>{
            "index": 71,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(72, <JusticeVerdictModel>{
            "index": 72,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": "m",
                        "op": ">",
                        "value": 1,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "lifeInsurance",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(73, <JusticeVerdictModel>{
            "index": 73,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(74, <JusticeVerdictModel>{
            "index": 74,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "popularityExample",
                    "value": "h",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(75, <JusticeVerdictModel>{
            "index": 75,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "PoppyLoan",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "PoppyLoan",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(76, <JusticeVerdictModel>{
            "index": 76,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(77, <JusticeVerdictModel>{
            "index": 77,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(78, <JusticeVerdictModel>{
            "index": 78,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(79, <JusticeVerdictModel>{
            "index": 79,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(80, <JusticeVerdictModel>{
            "index": 80,
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.3",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+3)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.9",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "d",
                    "mark": undefined,
                    "value": "Math.round(d+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.9",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.9",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.5",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(81, <JusticeVerdictModel>{
            "index": 81,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(82, <JusticeVerdictModel>{
            "index": 82,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(83, <JusticeVerdictModel>{
            "index": 83,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(84, <JusticeVerdictModel>{
            "index": 84,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(85, <JusticeVerdictModel>{
            "index": 85,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "noDismissDeath",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "noDismissDeath",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(86, <JusticeVerdictModel>{
            "index": 86,
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": "<",
                        "value": 3,
                        "chance": undefined,
                        "mark": "RupieMagicz",
                        "held": undefined,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(RupieMagicz)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeVerdictBase(87, <JusticeVerdictModel>{
            "index": 87,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(88, <JusticeVerdictModel>{
            "index": 88,
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeVerdictBase(89, <JusticeVerdictModel>{
            "index": 89,
            "appears": [],
            "redrawn": [],
            "changes": []
        })    
]
}
