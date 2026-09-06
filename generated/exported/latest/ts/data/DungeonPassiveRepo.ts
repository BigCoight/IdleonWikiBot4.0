import { DungeonPassiveModel } from '../model/dungeonPassiveModel';
import { DungeonPassiveSetModel } from '../model/dungeonPassiveSetModel';
import { GameText } from '../model/gameText';

export class DungeonPassiveSetBase { constructor(public index: number, public data: DungeonPassiveSetModel) { } }



export const initDungeonPassiveRepo = () => {
    return [    
        new DungeonPassiveSetBase(0, <DungeonPassiveSetModel>{
            "source": "Dungeon",
            "passives": [
                {
                    "effect": new GameText("Max HP"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "stat": new GameText("_"),
                    "levelUpText": new GameText("maxHp")
                },
                {
                    "effect": new GameText("Max MP"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "stat": new GameText("_"),
                    "levelUpText": new GameText("maxMp")
                },
                {
                    "effect": new GameText("Base Damage"),
                    "scaling": {
                        "func": "decay",
                        "x1": 100,
                        "x2": 100
                    },
                    "stat": new GameText("_"),
                    "levelUpText": new GameText("baseDmg")
                },
                {
                    "effect": new GameText("Total Dmg"),
                    "scaling": {
                        "func": "decay",
                        "x1": 250,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("pctDmg")
                },
                {
                    "effect": new GameText("Crit Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("critChance")
                },
                {
                    "effect": new GameText("Move Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 70,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("MoveSpeed")
                },
                {
                    "effect": new GameText("Block Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("BlockChance")
                },
                {
                    "effect": new GameText("Drop Rarity"),
                    "scaling": {
                        "func": "decay",
                        "x1": 150,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("DropRarity")
                }
            ]
        }),
        new DungeonPassiveSetBase(1, <DungeonPassiveSetModel>{
            "source": "Flurbo",
            "passives": [
                {
                    "effect": new GameText("Weapon Power"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 80
                    },
                    "stat": new GameText("_"),
                    "levelUpText": new GameText("WepPow")
                },
                {
                    "effect": new GameText("Talent Pts"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "stat": new GameText("_"),
                    "levelUpText": new GameText("TalPtAll")
                },
                {
                    "effect": new GameText("Class Exp"),
                    "scaling": {
                        "func": "decay",
                        "x1": 45,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("EXP")
                },
                {
                    "effect": new GameText("Skilling Exp"),
                    "scaling": {
                        "func": "decay",
                        "x1": 90,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("skillEXP")
                },
                {
                    "effect": new GameText("Monster Cash"),
                    "scaling": {
                        "func": "decay",
                        "x1": 75,
                        "x2": 100
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("MonsterCash")
                },
                {
                    "effect": new GameText("Accuracy"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("Acc")
                },
                {
                    "effect": new GameText("Defence"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("Def")
                },
                {
                    "effect": new GameText("AFK Gains"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 50
                    },
                    "stat": new GameText("%"),
                    "levelUpText": new GameText("AFKgains")
                }
            ]
        })    
]
}
