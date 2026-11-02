import { GameText } from '../model/gameText';
import { MonumentModel } from '../model/monumentModel';
import { MonumentRewardModel } from '../model/monumentRewardModel';
import { MonumentUnlockModel } from '../model/monumentUnlockModel';

export class MonumentBase { constructor(public index: number, public data: MonumentModel) { } }



export const initMonumentRepo = () => {
    return [    
        new MonumentBase(0, <MonumentModel>{
            "index": 0,
            "name": new GameText("Bravery"),
            "unlocks": [
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Swords_deal_{~}_damage")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("+2_additional_Sword")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("You_can_Re-Throw_5_swords_per_story")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("+1_additional_Sword")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("You_get_1_Retelling_per_story")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("+1_additional_Sword")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 6,
                    "hoursRequired": 10000,
                    "description": new GameText("+10_Re-Throws_per_story")
                },
                {
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 7,
                    "hoursRequired": 24000,
                    "description": new GameText("+1_additional_Sword")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 0,
                    "description": new GameText("+{%|Mining|Efficiency"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 1,
                    "description": new GameText("}x_Bucket|Fill_Rate"),
                    "value": 4
                },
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
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 2,
                    "description": new GameText("}x|Cooking_Speed"),
                    "value": 10
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 3,
                    "description": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "value": 1
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 8,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 4,
                    "description": new GameText("}x|Gaming_Bits|Gain"),
                    "value": 8
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 5,
                    "description": new GameText("+{%_Chance|for_Bravery|Opals"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 6,
                    "description": new GameText("+{%_DMG|for_all|Characters"),
                    "value": 1
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 7,
                    "description": new GameText("}x_Bell_Ring|&_Ping_Rate"),
                    "value": 1
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 8,
                    "description": new GameText("+{%|All_Monument|AFK_Gain"),
                    "value": 50
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 0,
                    "monumentName": new GameText("Bravery"),
                    "position": 9,
                    "description": new GameText("}x_Bravery|Bonuses_Multi"),
                    "value": 250
                }
            ]
        }),
        new MonumentBase(1, <MonumentModel>{
            "index": 1,
            "name": new GameText("Justice"),
            "unlocks": [
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Start_with_$_coins")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("Start_with_2_Mental_Health")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("You_can_Dismiss_1_case_per_story")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("Start_with_1.5x_more_coins")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("+1_Mental_Health_and_Dismissal")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("Start_with_10_popularity")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 6,
                    "hoursRequired": 10000,
                    "description": new GameText("Start_with_3x_more_coins")
                },
                {
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 7,
                    "hoursRequired": 24000,
                    "description": new GameText("+2_Mental_Health_and_Dismissals")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 0,
                    "description": new GameText("+{%_Catching|Efficiency"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 1,
                    "description": new GameText("}x_Harp|Note_Gain"),
                    "value": 4
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 500,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 2,
                    "description": new GameText("}x_Artifact|Find_Chance"),
                    "value": 500
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 3,
                    "description": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "value": 1
                },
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
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 4,
                    "description": new GameText("}x|All_Summoning|Essence_Gain"),
                    "value": 5
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 5,
                    "description": new GameText("+{%_Chance|for_Justice|Opals"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 6,
                    "description": new GameText("+{%_Class|EXP_Gain"),
                    "value": 1
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 300,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 7,
                    "description": new GameText("+{%_more|daily_Lamp|Wishes"),
                    "value": 300
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 8,
                    "description": new GameText("+{%|All_Monument|AFK_Gain"),
                    "value": 50
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 1,
                    "monumentName": new GameText("Justice"),
                    "position": 9,
                    "description": new GameText("}x_Justice|Bonuses_Multi"),
                    "value": 250
                }
            ]
        }),
        new MonumentBase(2, <MonumentModel>{
            "index": 2,
            "name": new GameText("Wisdom"),
            "unlocks": [
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Start_with_#_Attempts")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("Get_+2_Attempts_per_Board_Clear")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("1st_attempt_each_Board_reveals_row")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("Start_with_4_Insta_Matches_per_story")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("+4_additional_Starting_Attempts")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("4th_attempt_each_Board_reveals_square")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 6,
                    "hoursRequired": 10000,
                    "description": new GameText("Get_+1_Attempts_per_Board_Clear")
                },
                {
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 7,
                    "hoursRequired": 24000,
                    "description": new GameText("+5_additional_Insta_Matches")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 0,
                    "description": new GameText("+{%_Choppin|Efficiency"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 3,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 1,
                    "description": new GameText("}x_Jar|Rupie_Value"),
                    "value": 3
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 2,
                    "description": new GameText("}x_Jade|Coin_Gain"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 3,
                    "description": new GameText("+{%_EXP|Gain_for|Villagers"),
                    "value": 1
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 4,
                    "description": new GameText("}x|Farming_Crop|Evo_Chance"),
                    "value": 4
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 5,
                    "description": new GameText("+{%_Chance|for_Wisdom|Opals"),
                    "value": 2
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 100,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 6,
                    "description": new GameText("+{%_Player|Drop_Rate"),
                    "value": 100
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 35,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 7,
                    "description": new GameText("+{%_Gambit|Points"),
                    "value": 35
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 8,
                    "description": new GameText("+{%|All_Monument|AFK_Gain"),
                    "value": 50
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 250,
                        "round": "",
                        "formula": ""
                    },
                    "monument": 2,
                    "monumentName": new GameText("Wisdom"),
                    "position": 9,
                    "description": new GameText("}x_Wisdom|Bonuses_Multi"),
                    "value": 250
                }
            ]
        }),
        new MonumentBase(3, <MonumentModel>{
            "index": 3,
            "name": new GameText("Compassion"),
            "unlocks": [
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("Monument_4")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 6,
                    "hoursRequired": 10000,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 7,
                    "hoursRequired": 24000,
                    "description": new GameText("Monument_5")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 0,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 1,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 2,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 3,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 4,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 5,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 6,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 7,
                    "description": new GameText("Monument_4"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 8,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 3,
                    "monumentName": new GameText("Compassion"),
                    "position": 9,
                    "description": new GameText("Monument_5"),
                    "value": 0
                }
            ]
        }),
        new MonumentBase(4, <MonumentModel>{
            "index": 4,
            "name": new GameText("Type5"),
            "unlocks": [
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("Monument_5")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 6,
                    "hoursRequired": 10000,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 7,
                    "hoursRequired": 24000,
                    "description": new GameText("Monument_6")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 0,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 1,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 2,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 3,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 4,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 5,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 6,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 7,
                    "description": new GameText("Monument_5"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 8,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 4,
                    "monumentName": new GameText("Type5"),
                    "position": 9,
                    "description": new GameText("Monument_6"),
                    "value": 0
                }
            ]
        }),
        new MonumentBase(5, <MonumentModel>{
            "index": 5,
            "name": new GameText("Type6"),
            "unlocks": [
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 0,
                    "hoursRequired": 1,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 1,
                    "hoursRequired": 80,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 2,
                    "hoursRequired": 300,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 3,
                    "hoursRequired": 750,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 4,
                    "hoursRequired": 2000,
                    "description": new GameText("Monument_6")
                },
                {
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 5,
                    "hoursRequired": 5000,
                    "description": new GameText("Monument_6")
                }
            ],
            "rewards": [
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 0,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 1,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 2,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 3,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 4,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 5,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 6,
                    "description": new GameText("Monument_6"),
                    "value": 0
                },
                {
                    "bonusCurve": undefined,
                    "monument": 5,
                    "monumentName": new GameText("Type6"),
                    "position": 7,
                    "description": new GameText("Monument_6"),
                    "value": 0
                }
            ]
        })    
]
}
