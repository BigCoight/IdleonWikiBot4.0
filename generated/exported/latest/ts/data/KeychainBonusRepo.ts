import { GameText } from '../model/gameText';
import { KeychainBonusModel } from '../model/keychainBonusModel';
import { KeychainBonusesModel } from '../model/keychainBonusesModel';

export class KeychainBonusesBase { constructor(public index: number, public data: KeychainBonusesModel) { } }



export const initKeychainBonusRepo = () => {
    return [    
        new KeychainBonusesBase(0, <KeychainBonusesModel>{
            "name": "EquipmentKeychain0",
            "bonuses": [
                {
                    "bonus": "Base Defence",
                    "lvl1": 1,
                    "lvl2": 2,
                    "lvl3": 5
                }
            ],
            "displayName": new GameText("Simple_Key_Chain")
        }),
        new KeychainBonusesBase(1, <KeychainBonusesModel>{
            "name": "EquipmentKeychain1",
            "bonuses": [
                {
                    "bonus": "Accuracy",
                    "lvl1": 2,
                    "lvl2": 3,
                    "lvl3": 5
                }
            ],
            "displayName": new GameText("Leafy_Chain")
        }),
        new KeychainBonusesBase(2, <KeychainBonusesModel>{
            "name": "EquipmentKeychain2",
            "bonuses": [
                {
                    "bonus": "% Movement Speed",
                    "lvl1": 1,
                    "lvl2": 1.5,
                    "lvl3": 2
                }
            ],
            "displayName": new GameText("Red_Sneaker_Chain")
        }),
        new KeychainBonusesBase(3, <KeychainBonusesModel>{
            "name": "EquipmentKeychain3",
            "bonuses": [
                {
                    "bonus": "Base Damage",
                    "lvl1": 5,
                    "lvl2": 10,
                    "lvl3": 20
                }
            ],
            "displayName": new GameText("Wartooth_Chain")
        }),
        new KeychainBonusesBase(4, <KeychainBonusesModel>{
            "name": "EquipmentKeychain4",
            "bonuses": [
                {
                    "bonus": "% Card Drop Chance",
                    "lvl1": 3,
                    "lvl2": 6,
                    "lvl3": 10
                }
            ],
            "displayName": new GameText("8_Ball_Chain")
        }),
        new KeychainBonusesBase(5, <KeychainBonusesModel>{
            "name": "EquipmentKeychain5",
            "bonuses": [
                {
                    "bonus": "% Money",
                    "lvl1": 4,
                    "lvl2": 7,
                    "lvl3": 10
                }
            ],
            "displayName": new GameText("Piggy_Chain")
        }),
        new KeychainBonusesBase(6, <KeychainBonusesModel>{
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
            "displayName": new GameText("Dumbphone_Chain")
        }),
        new KeychainBonusesBase(7, <KeychainBonusesModel>{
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
            "displayName": new GameText("Horn_Chain")
        }),
        new KeychainBonusesBase(8, <KeychainBonusesModel>{
            "name": "EquipmentKeychain8",
            "bonuses": [
                {
                    "bonus": "% Defence",
                    "lvl1": 1,
                    "lvl2": 2,
                    "lvl3": 4
                }
            ],
            "displayName": new GameText("Rustic_Key_Chain")
        }),
        new KeychainBonusesBase(9, <KeychainBonusesModel>{
            "name": "EquipmentKeychain9",
            "bonuses": [
                {
                    "bonus": "% Mining Xp Gain",
                    "lvl1": 8,
                    "lvl2": 12,
                    "lvl3": 20
                }
            ],
            "displayName": new GameText("Taco_Chain")
        }),
        new KeychainBonusesBase(10, <KeychainBonusesModel>{
            "name": "EquipmentKeychain10",
            "bonuses": [
                {
                    "bonus": "% Total Damage",
                    "lvl1": 1.5,
                    "lvl2": 2.5,
                    "lvl3": 3
                }
            ],
            "displayName": new GameText("Cactus_Chain")
        }),
        new KeychainBonusesBase(11, <KeychainBonusesModel>{
            "name": "EquipmentKeychain11",
            "bonuses": [
                {
                    "bonus": "% Drop Rate",
                    "lvl1": 3,
                    "lvl2": 5,
                    "lvl3": 8
                }
            ],
            "displayName": new GameText("Relic_Chain")
        }),
        new KeychainBonusesBase(12, <KeychainBonusesModel>{
            "name": "EquipmentKeychain12",
            "bonuses": [
                {
                    "bonus": "% Basic Atk Speed",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": new GameText("Balloon_Dog_Chain")
        }),
        new KeychainBonusesBase(13, <KeychainBonusesModel>{
            "name": "EquipmentKeychain13",
            "bonuses": [
                {
                    "bonus": "% Crit Chance",
                    "lvl1": 1.5,
                    "lvl2": 2.5,
                    "lvl3": 3
                }
            ],
            "displayName": new GameText("Frozen_Tart_Chain")
        }),
        new KeychainBonusesBase(14, <KeychainBonusesModel>{
            "name": "EquipmentKeychain14",
            "bonuses": [
                {
                    "bonus": "% Fishing Xp Gain",
                    "lvl1": 8,
                    "lvl2": 12,
                    "lvl3": 20
                }
            ],
            "displayName": new GameText("Whatamelon_Chain")
        }),
        new KeychainBonusesBase(15, <KeychainBonusesModel>{
            "name": "EquipmentKeychain15",
            "bonuses": [
                {
                    "bonus": "% Xp From Monsters",
                    "lvl1": 4,
                    "lvl2": 6,
                    "lvl3": 10
                }
            ],
            "displayName": new GameText("9_Ball_Chain")
        }),
        new KeychainBonusesBase(16, <KeychainBonusesModel>{
            "name": "EquipmentKeychain16",
            "bonuses": [
                {
                    "bonus": "% Multikill",
                    "lvl1": 5,
                    "lvl2": 7,
                    "lvl3": 12
                }
            ],
            "displayName": new GameText("Pincer_Hand_Chain")
        }),
        new KeychainBonusesBase(17, <KeychainBonusesModel>{
            "name": "EquipmentKeychain17",
            "bonuses": [
                {
                    "bonus": "% Defence",
                    "lvl1": 3,
                    "lvl2": 5,
                    "lvl3": 8
                }
            ],
            "displayName": new GameText("Gilded_Key_Chain")
        }),
        new KeychainBonusesBase(18, <KeychainBonusesModel>{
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
            "displayName": new GameText("Sushi_Chain")
        }),
        new KeychainBonusesBase(19, <KeychainBonusesModel>{
            "name": "EquipmentKeychain19",
            "bonuses": [
                {
                    "bonus": "% All Afk Gain",
                    "lvl1": 2,
                    "lvl2": 3,
                    "lvl3": 5
                }
            ],
            "displayName": new GameText("Time_Candy_Chain")
        }),
        new KeychainBonusesBase(20, <KeychainBonusesModel>{
            "name": "EquipmentKeychain20",
            "bonuses": [
                {
                    "bonus": "% Total Damage",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 7
                }
            ],
            "displayName": new GameText("Star_Blobulyte|Galaxy_Chain")
        }),
        new KeychainBonusesBase(21, <KeychainBonusesModel>{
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
            "displayName": new GameText("Mmm_Donut_Chain")
        }),
        new KeychainBonusesBase(22, <KeychainBonusesModel>{
            "name": "EquipmentKeychain22",
            "bonuses": [
                {
                    "bonus": "% Mob Respawn",
                    "lvl1": 3,
                    "lvl2": 4,
                    "lvl3": 6
                }
            ],
            "displayName": new GameText("Negative_7_Chain")
        }),
        new KeychainBonusesBase(23, <KeychainBonusesModel>{
            "name": "EquipmentKeychain23",
            "bonuses": [
                {
                    "bonus": "% All Skill Speed",
                    "lvl1": 1,
                    "lvl2": 1.5,
                    "lvl3": 2
                }
            ],
            "displayName": new GameText("Diamond_Honker|Chain")
        }),
        new KeychainBonusesBase(24, <KeychainBonusesModel>{
            "name": "EquipmentKeychain24",
            "bonuses": [
                {
                    "bonus": "% All Stats",
                    "lvl1": 1,
                    "lvl2": 2.5,
                    "lvl3": 4
                }
            ],
            "displayName": new GameText("BobGoldPickle|Chain")
        })    
]
}
