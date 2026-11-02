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
                    "effect": new GameText("Max HP"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "unit": new GameText("_"),
                    "statKey": new GameText("maxHp"),
                    "position": 0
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
                    "effect": new GameText("Max MP"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "unit": new GameText("_"),
                    "statKey": new GameText("maxMp"),
                    "position": 1
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 100,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Base Damage"),
                    "scaling": {
                        "func": "decay",
                        "x1": 100,
                        "x2": 100
                    },
                    "unit": new GameText("_"),
                    "statKey": new GameText("baseDmg"),
                    "position": 2
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 250,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Total Dmg"),
                    "scaling": {
                        "func": "decay",
                        "x1": 250,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("pctDmg"),
                    "position": 3
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Crit Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("critChance"),
                    "position": 4
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 70,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Move Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 70,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("MoveSpeed"),
                    "position": 5
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Block Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("BlockChance"),
                    "position": 6
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 150,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Drop Rarity"),
                    "scaling": {
                        "func": "decay",
                        "x1": 150,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("DropRarity"),
                    "position": 7
                }
            ],
            "maxLevel": 100
        }),
        new DungeonPassiveSetBase(1, <DungeonPassiveSetModel>{
            "source": "Flurbo",
            "passives": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 80,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Weapon Power"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 80
                    },
                    "unit": new GameText("_"),
                    "statKey": new GameText("WepPow"),
                    "position": 0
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
                    "effect": new GameText("Talent Pts"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "unit": new GameText("_"),
                    "statKey": new GameText("TalPtAll"),
                    "position": 1
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 45,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Class Exp"),
                    "scaling": {
                        "func": "decay",
                        "x1": 45,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("EXP"),
                    "position": 2
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 90,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Skilling Exp"),
                    "scaling": {
                        "func": "decay",
                        "x1": 90,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("skillEXP"),
                    "position": 3
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 75,
                        "x2": 100,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("Monster Cash"),
                    "scaling": {
                        "func": "decay",
                        "x1": 75,
                        "x2": 100
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("MonsterCash"),
                    "position": 4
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
                    "effect": new GameText("Accuracy"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("Acc"),
                    "position": 5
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
                    "effect": new GameText("Defence"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("Def"),
                    "position": 6
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 10,
                        "x2": 50,
                        "round": "",
                        "formula": ""
                    },
                    "effect": new GameText("AFK Gains"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 50
                    },
                    "unit": new GameText("%"),
                    "statKey": new GameText("AFKgains"),
                    "position": 7
                }
            ],
            "maxLevel": 50
        })    
]
}
