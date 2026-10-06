import { DungeonKillModel } from '../model/dungeonKillModel';

export class DungeonKillBase { constructor(public index: number, public data: DungeonKillModel) { } }



export const initDungeonKillFacts = () => {
    return [    
        new DungeonKillBase(0, <DungeonKillModel>{
            "dungeon": 1,
            "monsters": [
                "frogG",
                "frogP",
                "frogBIG",
                "frogD",
                "frogY",
                "frogR",
                "frogW",
                "frogGG",
                "frogNest",
                "frogGR"
            ],
            "items": [
                "DungeonA1",
                "FoodHealth1d",
                "DungeonA2",
                "DungeonA3",
                "DungeonA4",
                "DungeonA5",
                "DungeonA6",
                "DungeonA7",
                "DungeonA8",
                "DungCredits1",
                "DungCredits2"
            ]
        }),
        new DungeonKillBase(1, <DungeonKillModel>{
            "dungeon": 2,
            "monsters": [
                "mimicA",
                "jarSand",
                "babaHour",
                "rocky",
                "cactus",
                "snakeZ",
                "steak",
                "target",
                "steakR",
                "crabcake",
                "totem",
                "potatoB",
                "coconut",
                "babaMummy"
            ],
            "items": [
                "Quest51",
                "Quest52",
                "Quest53",
                "Quest54",
                "Quest55",
                "XP",
                "DungCredits1",
                "DungCredits2",
                "LootDice"
            ]
        }),
        new DungeonKillBase(2, <DungeonKillModel>{
            "dungeon": 3,
            "monsters": [
                "flake",
                "mamoth",
                "snowball",
                "thermostat",
                "eye",
                "iceknight",
                "iceBossZ"
            ],
            "items": [
                "Dung3Ice"
            ]
        })    
]
}
