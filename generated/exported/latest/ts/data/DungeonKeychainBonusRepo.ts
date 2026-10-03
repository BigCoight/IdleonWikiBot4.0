import { DungeonKeychainBonusModel } from '../model/dungeonKeychainBonusModel';
import { DungeonKeychainBonusesModel } from '../model/dungeonKeychainBonusesModel';

export class DungeonKeychainBonusesBase { constructor(public index: number, public data: DungeonKeychainBonusesModel) { } }



export const initDungeonKeychainBonusRepo = () => {
    return [    
        new DungeonKeychainBonusesBase(0, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain0",
            "bonuses": [
                {
                    "bonus": "Base Defence",
                    "lvl1": 1,
                    "lvl2": 2,
                    "lvl3": 5
                }
            ],
            "displayName": "Simple Key Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(1, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain1",
            "bonuses": [
                {
                    "bonus": "Accuracy",
                    "lvl1": 2,
                    "lvl2": 3,
                    "lvl3": 5
                }
            ],
            "displayName": "Leafy Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(2, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain2",
            "bonuses": [
                {
                    "bonus": "% Movement Speed",
                    "lvl1": 1,
                    "lvl2": 1.5,
                    "lvl3": 2
                }
            ],
            "displayName": "Red Sneaker Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(3, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain3",
            "bonuses": [
                {
                    "bonus": "Base Damage",
                    "lvl1": 5,
                    "lvl2": 10,
                    "lvl3": 20
                }
            ],
            "displayName": "Wartooth Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(4, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain4",
            "bonuses": [
                {
                    "bonus": "% Card Drop Chance",
                    "lvl1": 3,
                    "lvl2": 6,
                    "lvl3": 10
                }
            ],
            "displayName": "8 Ball Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(5, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain5",
            "bonuses": [
                {
                    "bonus": "% Money",
                    "lvl1": 4,
                    "lvl2": 7,
                    "lvl3": 10
                }
            ],
            "displayName": "Piggy Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(6, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain6",
            "bonuses": [
                {
                    "bonus": "Str",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                },
                {
                    "bonus": "Agi",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Dumbphone Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(7, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain7",
            "bonuses": [
                {
                    "bonus": "Wis",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                },
                {
                    "bonus": "Luk",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Horn Chain",
            "tier": 1
        }),
        new DungeonKeychainBonusesBase(8, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain8",
            "bonuses": [
                {
                    "bonus": "% Defence",
                    "lvl1": 1,
                    "lvl2": 2,
                    "lvl3": 4
                }
            ],
            "displayName": "Rustic Key Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(9, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain9",
            "bonuses": [
                {
                    "bonus": "% Mining Xp Gain",
                    "lvl1": 8,
                    "lvl2": 12,
                    "lvl3": 20
                }
            ],
            "displayName": "Taco Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(10, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain10",
            "bonuses": [
                {
                    "bonus": "% Total Damage",
                    "lvl1": 1.5,
                    "lvl2": 2.5,
                    "lvl3": 3
                }
            ],
            "displayName": "Cactus Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(11, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain11",
            "bonuses": [
                {
                    "bonus": "% Drop Rate",
                    "lvl1": 3,
                    "lvl2": 5,
                    "lvl3": 8
                }
            ],
            "displayName": "Relic Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(12, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain12",
            "bonuses": [
                {
                    "bonus": "% Basic Atk Speed",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Balloon Dog Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(13, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain13",
            "bonuses": [
                {
                    "bonus": "% Crit Chance",
                    "lvl1": 1.5,
                    "lvl2": 2.5,
                    "lvl3": 3
                }
            ],
            "displayName": "Frozen Tart Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(14, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain14",
            "bonuses": [
                {
                    "bonus": "% Fishing Xp Gain",
                    "lvl1": 8,
                    "lvl2": 12,
                    "lvl3": 20
                }
            ],
            "displayName": "Whatamelon Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(15, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain15",
            "bonuses": [
                {
                    "bonus": "% Xp From Monsters",
                    "lvl1": 4,
                    "lvl2": 6,
                    "lvl3": 10
                }
            ],
            "displayName": "9 Ball Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(16, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain16",
            "bonuses": [
                {
                    "bonus": "% Multikill",
                    "lvl1": 5,
                    "lvl2": 7,
                    "lvl3": 12
                }
            ],
            "displayName": "Pincer Hand Chain",
            "tier": 2
        }),
        new DungeonKeychainBonusesBase(17, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain17",
            "bonuses": [
                {
                    "bonus": "% Defence",
                    "lvl1": 3,
                    "lvl2": 5,
                    "lvl3": 8
                }
            ],
            "displayName": "Gilded Key Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(18, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain18",
            "bonuses": [
                {
                    "bonus": "% Str",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                },
                {
                    "bonus": "% Agi",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Sushi Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(19, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain19",
            "bonuses": [
                {
                    "bonus": "% All Afk Gain",
                    "lvl1": 2,
                    "lvl2": 3,
                    "lvl3": 5
                }
            ],
            "displayName": "Time Candy Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(20, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain20",
            "bonuses": [
                {
                    "bonus": "% Total Damage",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 7
                }
            ],
            "displayName": "Star Blobulyte Galaxy Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(21, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain21",
            "bonuses": [
                {
                    "bonus": "% Wis",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                },
                {
                    "bonus": "% Luk",
                    "lvl1": 2,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Mmm Donut Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(22, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain22",
            "bonuses": [
                {
                    "bonus": "% Mob Respawn",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": "Negative 7 Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(23, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain23",
            "bonuses": [
                {
                    "bonus": "% All Skill Speed",
                    "lvl1": 1,
                    "lvl2": 1.5,
                    "lvl3": 2
                }
            ],
            "displayName": "Diamond Honker Chain",
            "tier": 3
        }),
        new DungeonKeychainBonusesBase(24, <DungeonKeychainBonusesModel>{
            "name": "EquipmentKeychain24",
            "bonuses": [
                {
                    "bonus": "% All Stats",
                    "lvl1": 1,
                    "lvl2": 2.5,
                    "lvl3": 4
                }
            ],
            "displayName": "BobGoldPickle Chain",
            "tier": 3
        })    
]
}
