import { GameText } from '../model/gameText';
import { MadeMonumentModel } from '../model/madeMonumentModel';
import { MonumentRewardLineModel } from '../model/monumentRewardLineModel';
import { MonumentUnlockLineModel } from '../model/monumentUnlockLineModel';

export class MadeMonumentBase { constructor(public index: number, public data: MadeMonumentModel) { } }



export const initMadeMonumentRepo = () => {
    return [    
        new MadeMonumentBase(0, <MadeMonumentModel>{
            "monument": 0,
            "name": new GameText("Bravery"),
            "unlocks": [
                {
                    "hours": 1,
                    "bonus": new GameText("Swords_deal_{~}_damage")
                },
                {
                    "hours": 80,
                    "bonus": new GameText("+2_additional_Sword")
                },
                {
                    "hours": 300,
                    "bonus": new GameText("You_can_Re-Throw_5_swords_per_story")
                },
                {
                    "hours": 750,
                    "bonus": new GameText("+1_additional_Sword")
                },
                {
                    "hours": 2000,
                    "bonus": new GameText("You_get_1_Retelling_per_story")
                },
                {
                    "hours": 5000,
                    "bonus": new GameText("+1_additional_Sword")
                },
                {
                    "hours": 10000,
                    "bonus": new GameText("+10_Re-Throws_per_story")
                },
                {
                    "hours": 24000,
                    "bonus": new GameText("+1_additional_Sword")
                }
            ],
            "rewards": [
                {
                    "bonus": new GameText("+{%|Mining|Efficiency"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Mining Efficiency"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Bucket|Fill_Rate"),
                    "decays": false,
                    "value": 4,
                    "curve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Bucket Fill Rate"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x|Cooking_Speed"),
                    "decays": false,
                    "value": 10,
                    "curve": {
                        "kind": "add",
                        "per": 10,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Cooking Speed"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 3,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Villager EXP"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x|Gaming_Bits|Gain"),
                    "decays": false,
                    "value": 8,
                    "curve": {
                        "kind": "add",
                        "per": 8,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 5,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Gaming Bits"
                        },
                        {
                            "kind": "percent",
                            "stat": undefined
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Chance|for_Bravery|Opals"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 9,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": undefined
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_DMG|for_all|Characters"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 13,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Damage"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Bell_Ring|&_Ping_Rate"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 17,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Bell Ring & Ping Rate"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%|All_Monument|AFK_Gain"),
                    "decays": true,
                    "value": 50,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 32,
                    "stacking": [
                        {
                            "kind": "added",
                            "stat": "Monument AFK Gain"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Bravery|Bonuses_Multi"),
                    "decays": true,
                    "value": 250,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 47,
                    "stacking": [],
                    "multipliesRewards": [
                        "percent group"
                    ]
                }
            ]
        }),
        new MadeMonumentBase(1, <MadeMonumentModel>{
            "monument": 1,
            "name": new GameText("Justice"),
            "unlocks": [
                {
                    "hours": 1,
                    "bonus": new GameText("Start_with_$_coins")
                },
                {
                    "hours": 80,
                    "bonus": new GameText("Start_with_2_Mental_Health")
                },
                {
                    "hours": 300,
                    "bonus": new GameText("You_can_Dismiss_1_case_per_story")
                },
                {
                    "hours": 750,
                    "bonus": new GameText("Start_with_1.5x_more_coins")
                },
                {
                    "hours": 2000,
                    "bonus": new GameText("+1_Mental_Health_and_Dismissal")
                },
                {
                    "hours": 5000,
                    "bonus": new GameText("Start_with_10_popularity")
                },
                {
                    "hours": 10000,
                    "bonus": new GameText("Start_with_3x_more_coins")
                },
                {
                    "hours": 24000,
                    "bonus": new GameText("+2_Mental_Health_and_Dismissals")
                }
            ],
            "rewards": [
                {
                    "bonus": new GameText("+{%_Catching|Efficiency"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Catching Efficiency"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Harp|Note_Gain"),
                    "decays": false,
                    "value": 4,
                    "curve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Harp Note Gain"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Artifact|Find_Chance"),
                    "decays": true,
                    "value": 500,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 500,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Artifact Chance"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 8,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Villager EXP"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x|All_Summoning|Essence_Gain"),
                    "decays": false,
                    "value": 5,
                    "curve": {
                        "kind": "add",
                        "per": 5,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 17,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Summoning Essence"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Chance|for_Justice|Opals"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 27,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": undefined
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Class|EXP_Gain"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 33,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Class EXP"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_more|daily_Lamp|Wishes"),
                    "decays": true,
                    "value": 300,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 300,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 49,
                    "stacking": [
                        {
                            "kind": "added",
                            "stat": "Daily Lamp Wishes"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%|All_Monument|AFK_Gain"),
                    "decays": true,
                    "value": 50,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 52,
                    "stacking": [
                        {
                            "kind": "added",
                            "stat": "Monument AFK Gain"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Justice|Bonuses_Multi"),
                    "decays": true,
                    "value": 250,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 77,
                    "stacking": [],
                    "multipliesRewards": [
                        "percent group"
                    ]
                }
            ]
        }),
        new MadeMonumentBase(2, <MadeMonumentModel>{
            "monument": 2,
            "name": new GameText("Wisdom"),
            "unlocks": [
                {
                    "hours": 1,
                    "bonus": new GameText("Start_with_#_Attempts")
                },
                {
                    "hours": 80,
                    "bonus": new GameText("Get_+2_Attempts_per_Board_Clear")
                },
                {
                    "hours": 300,
                    "bonus": new GameText("1st_attempt_each_Board_reveals_row")
                },
                {
                    "hours": 750,
                    "bonus": new GameText("Start_with_4_Insta_Matches_per_story")
                },
                {
                    "hours": 2000,
                    "bonus": new GameText("+4_additional_Starting_Attempts")
                },
                {
                    "hours": 5000,
                    "bonus": new GameText("4th_attempt_each_Board_reveals_square")
                },
                {
                    "hours": 10000,
                    "bonus": new GameText("Get_+1_Attempts_per_Board_Clear")
                },
                {
                    "hours": 24000,
                    "bonus": new GameText("+5_additional_Insta_Matches")
                }
            ],
            "rewards": [
                {
                    "bonus": new GameText("+{%_Choppin|Efficiency"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Choppin Efficiency"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Jar|Rupie_Value"),
                    "decays": false,
                    "value": 3,
                    "curve": {
                        "kind": "add",
                        "per": 3,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Rupie Value"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Jade|Coin_Gain"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 1,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Jade Coins"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "decays": false,
                    "value": 1,
                    "curve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 2,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Villager EXP"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x|Farming_Crop|Evo_Chance"),
                    "decays": false,
                    "value": 4,
                    "curve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 3,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": "Crop Evolution"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Chance|for_Wisdom|Opals"),
                    "decays": false,
                    "value": 2,
                    "curve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 4,
                    "stacking": [
                        {
                            "kind": "percent",
                            "stat": undefined
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Player|Drop_Rate"),
                    "decays": true,
                    "value": 100,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 100,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 6,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Drop Rate"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%_Gambit|Points"),
                    "decays": true,
                    "value": 35,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 35,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 7,
                    "stacking": [
                        {
                            "kind": "percent group",
                            "stat": "Gambit Points"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("+{%|All_Monument|AFK_Gain"),
                    "decays": true,
                    "value": 50,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 9,
                    "stacking": [
                        {
                            "kind": "added",
                            "stat": "Monument AFK Gain"
                        }
                    ],
                    "multipliesRewards": []
                },
                {
                    "bonus": new GameText("}x_Wisdom|Bonuses_Multi"),
                    "decays": true,
                    "value": 250,
                    "curve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "wave": 11,
                    "stacking": [],
                    "multipliesRewards": [
                        "percent group"
                    ]
                }
            ]
        })    
]
}
