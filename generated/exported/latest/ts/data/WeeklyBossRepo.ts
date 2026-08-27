import { WeeklyBossModel } from '../model/weeklyBossModel';

export class WeeklyBossBase { constructor(public index: number, public data: WeeklyBossModel) { } }



export const initWeeklyBossRepo = () => {
    return [    
        new WeeklyBossBase(0, <WeeklyBossModel>{
            "name": "Eclectic Lazlo",
            "taskIndices": [
                2,
                3,
                18
            ],
            "health": 200,
            "healthMultiplier": 2.6,
            "x": 440,
            "y": 90,
            "xOffset": 0
        }),
        new WeeklyBossBase(1, <WeeklyBossModel>{
            "name": "Decibop Box",
            "taskIndices": [
                1,
                21,
                2
            ],
            "health": 250,
            "healthMultiplier": 2.8,
            "x": 442,
            "y": 95,
            "xOffset": -5
        }),
        new WeeklyBossBase(2, <WeeklyBossModel>{
            "name": "Mutalius Cuboid",
            "taskIndices": [
                5,
                19,
                4
            ],
            "health": 300,
            "healthMultiplier": 2.7,
            "x": 434,
            "y": 105,
            "xOffset": -15
        }),
        new WeeklyBossBase(3, <WeeklyBossModel>{
            "name": "Jupiteye Major",
            "taskIndices": [
                6,
                24,
                18
            ],
            "health": 400,
            "healthMultiplier": 2.5,
            "x": 443,
            "y": 100,
            "xOffset": -10
        }),
        new WeeklyBossBase(4, <WeeklyBossModel>{
            "name": "The Nugenator",
            "taskIndices": [
                17,
                7,
                0
            ],
            "health": 100,
            "healthMultiplier": 3.7,
            "x": 440,
            "y": 95,
            "xOffset": -5
        }),
        new WeeklyBossBase(5, <WeeklyBossModel>{
            "name": "Fat Eggplonk",
            "taskIndices": [
                4,
                18,
                19
            ],
            "health": 600,
            "healthMultiplier": 2.3,
            "x": 441,
            "y": 91,
            "xOffset": -1
        }),
        new WeeklyBossBase(6, <WeeklyBossModel>{
            "name": "Mollo Gomm",
            "taskIndices": [
                0,
                15,
                18
            ],
            "health": 1000,
            "healthMultiplier": 1.9,
            "x": 440,
            "y": 101,
            "xOffset": -11
        }),
        new WeeklyBossBase(7, <WeeklyBossModel>{
            "name": "Unit T-31",
            "taskIndices": [
                8,
                9,
                20
            ],
            "health": 200,
            "healthMultiplier": 3,
            "x": 438,
            "y": 93,
            "xOffset": -3
        }),
        new WeeklyBossBase(8, <WeeklyBossModel>{
            "name": "SWR Containment",
            "taskIndices": [
                7,
                23,
                24
            ],
            "health": 350,
            "healthMultiplier": 2.6,
            "x": 439,
            "y": 105,
            "xOffset": -15
        })    
]
}
