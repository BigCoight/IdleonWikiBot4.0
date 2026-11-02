import { GameText } from '../model/gameText';
import { SpelunkingChapterBonusModel } from '../model/spelunkingChapterBonusModel';
import { SpelunkingChapterModel } from '../model/spelunkingChapterModel';

export class SpelunkingChapterBase { constructor(public index: number, public data: SpelunkingChapterModel) { } }



export const initSpelunkingChapterRepo = () => {
    return [    
        new SpelunkingChapterBase(0, <SpelunkingChapterModel>{
            "index": 0,
            "name": "The Fear Within",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 5,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{_Base|Spelunking_Efficiency"),
                    "scaling": {
                        "func": "add",
                        "x1": 5,
                        "x2": 0
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 320,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.625,
                        0.546875
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 1000,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Total|Spelunking_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 1000,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 2000,
                    "particleHue": 320,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 2000,
                    "readChances": [
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 2000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Faster|Spelunking_Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 2000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 25000,
                    "particleHue": 320,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 25000,
                    "readChances": [
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                2000,
                25000
            ]
        }),
        new SpelunkingChapterBase(1, <SpelunkingChapterModel>{
            "index": 1,
            "name": "Decay Surrounds",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 10,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{_Base|Spelunking_Efficiency"),
                    "scaling": {
                        "func": "add",
                        "x1": 10,
                        "x2": 0
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 320,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.5,
                        0.3125,
                        0.2734375
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%|Spelunking_EXP_gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 2500,
                    "particleHue": 80,
                    "unreadColumn7": 0,
                    "tryChance": 0.5,
                    "leastPages": 2500,
                    "readChances": [
                        0,
                        0.5,
                        0.3125,
                        0.2734375
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decayMulti",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 4,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Spelunking_POW"),
                    "scaling": {
                        "func": "decayMulti",
                        "x1": 4,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 10000,
                    "particleHue": 80,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 10000,
                    "readChances": [
                        0,
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decayMulti",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 4,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Amber_Found"),
                    "scaling": {
                        "func": "decayMulti",
                        "x1": 4,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 200000,
                    "particleHue": 80,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 200000,
                    "readChances": [
                        0,
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                2500,
                10000,
                200000
            ]
        }),
        new SpelunkingChapterBase(2, <SpelunkingChapterModel>{
            "index": 2,
            "name": "This is Gospel",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 25,
                        "x2": 500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{_Max|Stamina_for_All_Players"),
                    "scaling": {
                        "func": "decay",
                        "x1": 25,
                        "x2": 500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 150,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.625,
                        0.546875
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 600,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Faster|Stamina_Regeneration"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 600
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 10000,
                    "particleHue": 150,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 10000,
                    "readChances": [
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("{%_extra|Overstim_Fill_Rate"),
                    "scaling": {
                        "func": "decay",
                        "x1": 250,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 200000,
                    "particleHue": 150,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 200000,
                    "readChances": [
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                10000,
                200000
            ]
        }),
        new SpelunkingChapterBase(3, <SpelunkingChapterModel>{
            "index": 3,
            "name": "No Escape",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 10,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Max|Stamina_for_All_Players"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 400
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.5,
                        0.3125,
                        0.2734375
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 600,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%|Spelunking_EXP_gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 600
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 4000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.5,
                    "leastPages": 4000,
                    "readChances": [
                        0,
                        0.5,
                        0.3125,
                        0.2734375
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 3,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_chance_to|not_use_up_Elixir"),
                    "scaling": {
                        "func": "decay",
                        "x1": 3,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 100000,
                    "readChances": [
                        0,
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 2000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("{%_extra|Chapter_LVs_from_Pages"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 2000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 500000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 500000,
                    "readChances": [
                        0,
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                4000,
                100000,
                500000
            ]
        }),
        new SpelunkingChapterBase(4, <SpelunkingChapterModel>{
            "index": 4,
            "name": "Sunken Plunder",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 25,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Grand|Discovery_Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 25,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.625,
                        0.546875
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 3,
                        "x2": 3500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Amber_Found"),
                    "scaling": {
                        "func": "decay",
                        "x1": 3,
                        "x2": 3500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 80000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 80000,
                    "readChances": [
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 3,
                        "x2": 3500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Spelunking_POW"),
                    "scaling": {
                        "func": "decay",
                        "x1": 3,
                        "x2": 3500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 1000000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 1000000,
                    "readChances": [
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                80000,
                1000000
            ]
        }),
        new SpelunkingChapterBase(5, <SpelunkingChapterModel>{
            "index": 5,
            "name": "Kelp Primeval",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 10,
                        "x2": 3500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Spelunking_POW"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 3500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 5000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.625,
                        0.546875
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 10,
                        "x2": 3500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Amber_Found"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 3500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 80000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 80000,
                    "readChances": [
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 60,
                        "x2": 6000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%_Faster|Stamina_Regeneration"),
                    "scaling": {
                        "func": "decay",
                        "x1": 60,
                        "x2": 6000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 1500000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 1500000,
                    "readChances": [
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                80000,
                1500000
            ]
        }),
        new SpelunkingChapterBase(6, <SpelunkingChapterModel>{
            "index": 6,
            "name": "Burning Crusade",
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 80,
                        "x2": 1000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("+{%|Spelunking_EXP_gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 80,
                        "x2": 1000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 100,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": undefined,
                    "leastPages": 100,
                    "readChances": [
                        1,
                        0.625,
                        0.546875
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 2,
                        "x2": 3000,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Grand|Discovery_Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 2,
                        "x2": 3000
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 50000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.375,
                    "leastPages": 50000,
                    "readChances": [
                        0,
                        0.375,
                        0.328125
                    ]
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 12,
                        "x2": 3500,
                        "round": "",
                        "formula": ""
                    },
                    "name": new GameText("}x_Total|Spelunking_POW"),
                    "scaling": {
                        "func": "decay",
                        "x1": 12,
                        "x2": 3500
                    },
                    "artifactBoosted": 1,
                    "requiredPages": 2000000,
                    "particleHue": 0,
                    "unreadColumn7": 0,
                    "tryChance": 0.125,
                    "leastPages": 2000000,
                    "readChances": [
                        0,
                        0,
                        0.125
                    ]
                }
            ],
            "thresholds": [
                100,
                50000,
                2000000
            ]
        })    
]
}
