import { GameText } from '../model/gameText';
import { WorshipTotemModel } from '../model/worshipTotemModel';
import { WorshipTrialModel } from '../model/worshipTrialModel';
import { WorshipWaveModel } from '../model/worshipWaveModel';

export class WorshipTrialBase { constructor(public index: number, public data: WorshipTrialModel) { } }



export const initWorshipTrialRepo = () => {
    return [    
        new WorshipTrialBase(0, <WorshipTrialModel>{
            "index": 0,
            "name": new GameText("Goblin_Gorefest"),
            "totem": {
                "index": 0,
                "mapIndex": 26,
                "name": "Goblin Gorefest",
                "monsterHpMultiplier": 3,
                "monsterHue": 130,
                "monster": "goblinG",
                "totemFrame": 0,
                "portalX": 170,
                "portalY": 570,
                "chargeCost": 25,
                "efficiencyRequirement": 60,
                "levelRequirement": 1
            },
            "waves": [
                {
                    "trial": 0,
                    "wave": 0,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 1,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 2,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 3,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 4,
                    "count": 1,
                    "rank": 0,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 6,
                    "count": 18,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 7,
                    "count": 3,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 8,
                    "count": 9,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 9,
                    "count": 2,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 12,
                    "count": 8,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 0,
                    "wave": 13,
                    "count": 4,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 14,
                    "count": 11,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 15,
                    "count": 2,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 16,
                    "count": 30,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 17,
                    "count": 20,
                    "rank": 1,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 18,
                    "count": 32,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 19,
                    "count": 2,
                    "rank": 2,
                    "size": 3,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 3
                },
                {
                    "trial": 0,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 0,
                    "wave": 24,
                    "count": 10,
                    "rank": 2,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 25,
                    "count": 14,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 26,
                    "count": 30,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 0,
                    "wave": 27,
                    "count": 40,
                    "rank": 2,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 0,
                    "wave": 28,
                    "count": 4,
                    "rank": 2,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 0,
                    "wave": 29,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                }
            ],
            "pathNodes": [
                4,
                3,
                5
            ],
            "pathNodeFlags": [
                0,
                0,
                1
            ]
        }),
        new WorshipTrialBase(1, <WorshipTrialModel>{
            "index": 1,
            "name": new GameText("Wakawaka_War"),
            "totem": {
                "index": 1,
                "mapIndex": 63,
                "name": "Wakawaka War",
                "monsterHpMultiplier": 5,
                "monsterHue": 70,
                "monster": "moonman",
                "totemFrame": 21,
                "portalX": 42,
                "portalY": 357,
                "chargeCost": 40,
                "efficiencyRequirement": 250,
                "levelRequirement": 10
            },
            "waves": [
                {
                    "trial": 1,
                    "wave": 0,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 1,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 2,
                    "count": 8,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 3,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 4,
                    "count": 1,
                    "rank": 0,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 6,
                    "count": 14,
                    "rank": 0,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 7,
                    "count": 3,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 8,
                    "count": 18,
                    "rank": 0,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 9,
                    "count": 2,
                    "rank": 1,
                    "size": 3,
                    "colour": 2
                },
                {
                    "trial": 1,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 12,
                    "count": 7,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 1,
                    "wave": 13,
                    "count": 3,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 16,
                    "count": 30,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 17,
                    "count": 20,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 19,
                    "count": 5,
                    "rank": 2,
                    "size": 3,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 2
                },
                {
                    "trial": 1,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 3
                },
                {
                    "trial": 1,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 1,
                    "wave": 24,
                    "count": 10,
                    "rank": 2,
                    "size": 2,
                    "colour": 2
                },
                {
                    "trial": 1,
                    "wave": 25,
                    "count": 14,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 26,
                    "count": 30,
                    "rank": 1,
                    "size": 2,
                    "colour": 2
                },
                {
                    "trial": 1,
                    "wave": 27,
                    "count": 35,
                    "rank": 2,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 1,
                    "wave": 28,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 1,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 2
                }
            ],
            "pathNodes": [
                5,
                4,
                3,
                11
            ],
            "pathNodeFlags": [
                0,
                0,
                0,
                1
            ]
        }),
        new WorshipTrialBase(2, <WorshipTrialModel>{
            "index": 2,
            "name": new GameText("Acorn_Assault"),
            "totem": {
                "index": 2,
                "mapIndex": 30,
                "name": "Acorn Assault",
                "monsterHpMultiplier": 9,
                "monsterHue": 40,
                "monster": "acorn",
                "totemFrame": 38,
                "portalX": 655,
                "portalY": 200,
                "chargeCost": 60,
                "efficiencyRequirement": 1000,
                "levelRequirement": 30
            },
            "waves": [
                {
                    "trial": 2,
                    "wave": 0,
                    "count": 4,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 1,
                    "count": 6,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 2,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 3,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 4,
                    "count": 7,
                    "rank": 0,
                    "size": 2,
                    "colour": 4
                },
                {
                    "trial": 2,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 6,
                    "count": 18,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 7,
                    "count": 3,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 8,
                    "count": 8,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 9,
                    "count": 2,
                    "rank": 1,
                    "size": 3,
                    "colour": 2
                },
                {
                    "trial": 2,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 12,
                    "count": 7,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 2,
                    "wave": 13,
                    "count": 3,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 16,
                    "count": 30,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 17,
                    "count": 20,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 19,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 3
                },
                {
                    "trial": 2,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 4
                },
                {
                    "trial": 2,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 2,
                    "wave": 24,
                    "count": 10,
                    "rank": 2,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 25,
                    "count": 14,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 26,
                    "count": 30,
                    "rank": 1,
                    "size": 2,
                    "colour": 2
                },
                {
                    "trial": 2,
                    "wave": 27,
                    "count": 35,
                    "rank": 2,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 2,
                    "wave": 28,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 2,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 3
                }
            ],
            "pathNodes": [
                1,
                3,
                5,
                6
            ],
            "pathNodeFlags": [
                0,
                1,
                0,
                1
            ]
        }),
        new WorshipTrialBase(3, <WorshipTrialModel>{
            "index": 3,
            "name": new GameText("Frosty_Firefight"),
            "totem": {
                "index": 3,
                "mapIndex": 107,
                "name": "Frosty Firefight",
                "monsterHpMultiplier": 15,
                "monsterHue": 190,
                "monster": "snowball",
                "totemFrame": 56,
                "portalX": 42,
                "portalY": 357,
                "chargeCost": 90,
                "efficiencyRequirement": 3000,
                "levelRequirement": 40
            },
            "waves": [
                {
                    "trial": 3,
                    "wave": 0,
                    "count": 3,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 1,
                    "count": 8,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 2,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 3,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 4,
                    "count": 3,
                    "rank": 0,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 3,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 6,
                    "count": 16,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 7,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 3,
                    "wave": 8,
                    "count": 8,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 9,
                    "count": 12,
                    "rank": 1,
                    "size": 1,
                    "colour": 5
                },
                {
                    "trial": 3,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 12,
                    "count": 7,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 13,
                    "count": 3,
                    "rank": 1,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 3,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 3,
                    "wave": 16,
                    "count": 40,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 17,
                    "count": 6,
                    "rank": 1,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 3,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 19,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                },
                {
                    "trial": 3,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 24,
                    "count": 27,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 25,
                    "count": 12,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 26,
                    "count": 35,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 27,
                    "count": 20,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 3,
                    "wave": 28,
                    "count": 70,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 3,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 5
                }
            ],
            "pathNodes": [
                1,
                2,
                3,
                4
            ],
            "pathNodeFlags": [
                0,
                0,
                1,
                1
            ]
        }),
        new WorshipTrialBase(4, <WorshipTrialModel>{
            "index": 4,
            "name": new GameText("Clash_of_Cans"),
            "totem": {
                "index": 4,
                "mapIndex": 155,
                "name": "Clash of Cans",
                "monsterHpMultiplier": 30,
                "monsterHue": 300,
                "monster": "w4b2",
                "totemFrame": 74,
                "portalX": 2,
                "portalY": 493,
                "chargeCost": 120,
                "efficiencyRequirement": 8000,
                "levelRequirement": 50
            },
            "waves": [
                {
                    "trial": 4,
                    "wave": 0,
                    "count": 3,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 1,
                    "count": 8,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 2,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 3,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 4,
                    "count": 3,
                    "rank": 0,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 4,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 6,
                    "count": 16,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 7,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 4,
                    "wave": 8,
                    "count": 8,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 9,
                    "count": 12,
                    "rank": 1,
                    "size": 1,
                    "colour": 5
                },
                {
                    "trial": 4,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 12,
                    "count": 7,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 13,
                    "count": 3,
                    "rank": 1,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 4,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 4,
                    "wave": 16,
                    "count": 40,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 17,
                    "count": 6,
                    "rank": 1,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 4,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 19,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                },
                {
                    "trial": 4,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 24,
                    "count": 27,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 25,
                    "count": 12,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 26,
                    "count": 35,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 27,
                    "count": 20,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 4,
                    "wave": 28,
                    "count": 70,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 4,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 5
                }
            ],
            "pathNodes": [
                10,
                9,
                7,
                4,
                6,
                5,
                3,
                8,
                2,
                0
            ],
            "pathNodeFlags": [
                0,
                1,
                0,
                0,
                1,
                0,
                1,
                1,
                0,
                1
            ]
        }),
        new WorshipTrialBase(5, <WorshipTrialModel>{
            "index": 5,
            "name": new GameText("Tower_Defence_6"),
            "totem": {
                "index": 5,
                "mapIndex": 208,
                "name": "Citric Conflict",
                "monsterHpMultiplier": 55,
                "monsterHue": 45,
                "monster": "w5b3",
                "totemFrame": 91,
                "portalX": 158,
                "portalY": 362,
                "chargeCost": 250,
                "efficiencyRequirement": 20000,
                "levelRequirement": 60
            },
            "waves": [
                {
                    "trial": 5,
                    "wave": 0,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 1,
                    "count": 5,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 2,
                    "count": 3,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 3,
                    "count": 6,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 4,
                    "count": 2,
                    "rank": 0,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 5,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 6,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 7,
                    "count": 1,
                    "rank": 1,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 5,
                    "wave": 8,
                    "count": 6,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 9,
                    "count": 8,
                    "rank": 1,
                    "size": 1,
                    "colour": 5
                },
                {
                    "trial": 5,
                    "wave": 10,
                    "count": 18,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 11,
                    "count": 10,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 12,
                    "count": 6,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 13,
                    "count": 2,
                    "rank": 1,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 5,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 5,
                    "wave": 16,
                    "count": 30,
                    "rank": 0,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 17,
                    "count": 6,
                    "rank": 1,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 5,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 19,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                },
                {
                    "trial": 5,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 24,
                    "count": 27,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 25,
                    "count": 12,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 26,
                    "count": 35,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 27,
                    "count": 20,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 5,
                    "wave": 28,
                    "count": 70,
                    "rank": 1,
                    "size": 1,
                    "colour": 4
                },
                {
                    "trial": 5,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 5
                }
            ],
            "pathNodes": [
                2,
                1
            ],
            "pathNodeFlags": [
                0,
                1
            ]
        }),
        new WorshipTrialBase(6, <WorshipTrialModel>{
            "index": 6,
            "name": new GameText("Tower_Defence_7"),
            "totem": {
                "index": 6,
                "mapIndex": 259,
                "name": "Breezy Battle",
                "monsterHpMultiplier": 120,
                "monsterHue": 65,
                "monster": "w6b4",
                "totemFrame": 108,
                "portalX": 53,
                "portalY": 842,
                "chargeCost": 500,
                "efficiencyRequirement": 150000,
                "levelRequirement": 80
            },
            "waves": [
                {
                    "trial": 6,
                    "wave": 0,
                    "count": 3,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 1,
                    "count": 8,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 2,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 3,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 4,
                    "count": 3,
                    "rank": 0,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 6,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 6,
                    "count": 16,
                    "rank": 0,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 7,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 6,
                    "wave": 8,
                    "count": 8,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 9,
                    "count": 12,
                    "rank": 1,
                    "size": 1,
                    "colour": 5
                },
                {
                    "trial": 6,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 12,
                    "count": 7,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 13,
                    "count": 3,
                    "rank": 1,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 6,
                    "wave": 14,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 15,
                    "count": 1,
                    "rank": 2,
                    "size": 2,
                    "colour": 5
                },
                {
                    "trial": 6,
                    "wave": 16,
                    "count": 40,
                    "rank": 0,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 17,
                    "count": 6,
                    "rank": 1,
                    "size": 3,
                    "colour": 5
                },
                {
                    "trial": 6,
                    "wave": 18,
                    "count": 25,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 19,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                },
                {
                    "trial": 6,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 4
                },
                {
                    "trial": 6,
                    "wave": 24,
                    "count": 27,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 25,
                    "count": 12,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 26,
                    "count": 35,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 27,
                    "count": 20,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 6,
                    "wave": 28,
                    "count": 70,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 6,
                    "wave": 29,
                    "count": 1,
                    "rank": 3,
                    "size": 4,
                    "colour": 5
                }
            ],
            "pathNodes": [
                8,
                7,
                6,
                5,
                4,
                3,
                2,
                0
            ],
            "pathNodeFlags": [
                0,
                0,
                0,
                0,
                0,
                1,
                0,
                1
            ]
        }),
        new WorshipTrialBase(7, <WorshipTrialModel>{
            "index": 7,
            "name": undefined,
            "totem": {
                "index": 7,
                "mapIndex": 308,
                "name": "",
                "monsterHpMultiplier": 250,
                "monsterHue": 210,
                "monster": "w7a8",
                "totemFrame": 126,
                "portalX": 109,
                "portalY": 508,
                "chargeCost": 1000,
                "efficiencyRequirement": 2500000,
                "levelRequirement": 100
            },
            "waves": [
                {
                    "trial": 7,
                    "wave": 0,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 1,
                    "count": 5,
                    "rank": 0,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 2,
                    "count": 10,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 3,
                    "count": 2,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 4,
                    "count": 1,
                    "rank": 0,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 5,
                    "count": 2,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 6,
                    "count": 18,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 7,
                    "count": 3,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 8,
                    "count": 9,
                    "rank": 0,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 9,
                    "count": 2,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 10,
                    "count": 25,
                    "rank": 0,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 11,
                    "count": 13,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 12,
                    "count": 8,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 7,
                    "wave": 13,
                    "count": 4,
                    "rank": 1,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 14,
                    "count": 11,
                    "rank": 1,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 15,
                    "count": 2,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 16,
                    "count": 30,
                    "rank": 1,
                    "size": 1,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 17,
                    "count": 20,
                    "rank": 1,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 18,
                    "count": 32,
                    "rank": 1,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 19,
                    "count": 2,
                    "rank": 2,
                    "size": 3,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 20,
                    "count": 5,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 21,
                    "count": 20,
                    "rank": 1,
                    "size": 1,
                    "colour": 3
                },
                {
                    "trial": 7,
                    "wave": 22,
                    "count": 10,
                    "rank": 1,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 23,
                    "count": 3,
                    "rank": 2,
                    "size": 3,
                    "colour": 3
                },
                {
                    "trial": 7,
                    "wave": 24,
                    "count": 10,
                    "rank": 2,
                    "size": 2,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 25,
                    "count": 14,
                    "rank": 2,
                    "size": 2,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 26,
                    "count": 30,
                    "rank": 1,
                    "size": 2,
                    "colour": 3
                },
                {
                    "trial": 7,
                    "wave": 27,
                    "count": 40,
                    "rank": 2,
                    "size": 1,
                    "colour": 1
                },
                {
                    "trial": 7,
                    "wave": 28,
                    "count": 4,
                    "rank": 2,
                    "size": 3,
                    "colour": 0
                },
                {
                    "trial": 7,
                    "wave": 29,
                    "count": 1,
                    "rank": 2,
                    "size": 4,
                    "colour": 3
                }
            ],
            "pathNodes": [
                11,
                12,
                13
            ],
            "pathNodeFlags": [
                0,
                0,
                0
            ]
        })    
]
}
