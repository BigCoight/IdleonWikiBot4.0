import { DungeonPassiveModel } from '../model/dungeonPassiveModel';
import { DungeonPassiveSetModel } from '../model/dungeonPassiveSetModel';

export class DungeonPassiveSetBase { constructor(public index: number, public data: DungeonPassiveSetModel) { } }



export const initDungeonPassiveRepo = () => {
    return [    
        new DungeonPassiveSetBase(0, <DungeonPassiveSetModel>{
            "source": "Dungeon",
            "passives": [
                {
                    "effect": "Max HP",
                    "x1": 1,
                    "x2": 0,
                    "scaling": "add",
                    "stat": "",
                    "levelUpText": "maxHp"
                },
                {
                    "effect": "Max MP",
                    "x1": 1,
                    "x2": 0,
                    "scaling": "add",
                    "stat": "",
                    "levelUpText": "maxMp"
                },
                {
                    "effect": "Base Damage",
                    "x1": 100,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "",
                    "levelUpText": "baseDmg"
                },
                {
                    "effect": "Total Dmg",
                    "x1": 250,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "pctDmg"
                },
                {
                    "effect": "Crit Chance",
                    "x1": 50,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "critChance"
                },
                {
                    "effect": "Move Speed",
                    "x1": 70,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "MoveSpeed"
                },
                {
                    "effect": "Block Chance",
                    "x1": 50,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "BlockChance"
                },
                {
                    "effect": "Drop Rarity",
                    "x1": 150,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "DropRarity"
                }
            ]
        }),
        new DungeonPassiveSetBase(1, <DungeonPassiveSetModel>{
            "source": "Flurbo",
            "passives": [
                {
                    "effect": "Weapon Power",
                    "x1": 50,
                    "x2": 80,
                    "scaling": "decay",
                    "stat": "",
                    "levelUpText": "WepPow"
                },
                {
                    "effect": "Talent Pts",
                    "x1": 1,
                    "x2": 0,
                    "scaling": "add",
                    "stat": "",
                    "levelUpText": "TalPtAll"
                },
                {
                    "effect": "Class Exp",
                    "x1": 45,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "EXP"
                },
                {
                    "effect": "Skilling Exp",
                    "x1": 90,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "skillEXP"
                },
                {
                    "effect": "Monster Cash",
                    "x1": 75,
                    "x2": 100,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "MonsterCash"
                },
                {
                    "effect": "Accuracy",
                    "x1": 1,
                    "x2": 0,
                    "scaling": "add",
                    "stat": "%",
                    "levelUpText": "Acc"
                },
                {
                    "effect": "Defence",
                    "x1": 1,
                    "x2": 0,
                    "scaling": "add",
                    "stat": "%",
                    "levelUpText": "Def"
                },
                {
                    "effect": "AFK Gains",
                    "x1": 10,
                    "x2": 50,
                    "scaling": "decay",
                    "stat": "%",
                    "levelUpText": "AFKgains"
                }
            ]
        })    
]
}
