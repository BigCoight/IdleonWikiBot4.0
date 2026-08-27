import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ChipModel } from '../model/chipModel';
import { ComponentModel } from '../model/componentModel';

export class ChipBase { constructor(public index: number, public data: ChipModel) { } }



export const initChipRepo = () => {
    return [    
        new ChipBase(0, <ChipModel>{
            "name": "Grounded Nanochip",
            "bonus": "+{% Total Defence",
            "description": "Boosts total defence",
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "def",
            "baseValue": 10
        }),
        new ChipBase(1, <ChipModel>{
            "name": "Grounded Motherboard",
            "bonus": "+{% Move Speed if total is less than 170%",
            "description": "Boosts total movement speed",
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": 30000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "move",
            "baseValue": 30
        }),
        new ChipBase(2, <ChipModel>{
            "name": "Grounded Software",
            "bonus": "+{% Total Accuracy",
            "description": "Boosts total accuracy",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "acc",
            "baseValue": 10
        }),
        new ChipBase(3, <ChipModel>{
            "name": "Grounded Processor",
            "bonus": "+{% Drop Rate if total is less than 5.00x",
            "description": "Boosts total drop rate",
            "requirements": [
                {
                    "item": "DesertA1",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "dr",
            "baseValue": 60
        }),
        new ChipBase(4, <ChipModel>{
            "name": "Potato Chip",
            "bonus": "+{% Basic Attack spd. *Can Only Equip 1 per player*",
            "description": "Boosts attack speed",
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "2",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "atkspd",
            "baseValue": 20
        }),
        new ChipBase(5, <ChipModel>{
            "name": "Conductive Nanochip",
            "bonus": "+{% Lab EXP Gain",
            "description": "Boosts lab exp gain",
            "requirements": [
                {
                    "item": "StumpTree",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "3",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "labexp",
            "baseValue": 30
        }),
        new ChipBase(6, <ChipModel>{
            "name": "Conductive Motherboard",
            "bonus": "+{% Line Width within Mainframe",
            "description": "Boosts mainframe line width",
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "12",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "linewidth",
            "baseValue": 12
        }),
        new ChipBase(7, <ChipModel>{
            "name": "Conductive Software",
            "bonus": "+{% Fighting AFK Gain Rate *Can Only Equip 1 per player*",
            "description": "Boosts Fighting AFK gain rate",
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "15",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "fafk",
            "baseValue": 15
        }),
        new ChipBase(8, <ChipModel>{
            "name": "Conductive Processor",
            "bonus": "+{% Skilling AFK Gain Rate *Can Only Equip 1 per player*",
            "description": "Boosts Skilling AFK gain Rate",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "18",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "5",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "safk",
            "baseValue": 15
        }),
        new ChipBase(9, <ChipModel>{
            "name": "Chocolatey Chip",
            "bonus": "{% chance to spawn a crystal mob when one dies. *Can Only Equip 1 per player*",
            "description": "Chance for Crystal Mob revival",
            "requirements": [
                {
                    "item": "CraftMat8",
                    "quantity": 200000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "21",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "crys",
            "baseValue": 75
        }),
        new ChipBase(10, <ChipModel>{
            "name": "Galvanic Nanochip",
            "bonus": "+{% Monster Respawn Rate",
            "description": "Boosts Mob respawn rate",
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "24",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "7",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "resp",
            "baseValue": 10
        }),
        new ChipBase(11, <ChipModel>{
            "name": "Galvanic Motherboard",
            "bonus": "+{% Total Skilling Efficiency for all skills",
            "description": "Boosts skilling efficiency",
            "requirements": [
                {
                    "item": "Fish5",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "27",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "8",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "toteff",
            "baseValue": 20
        }),
        new ChipBase(12, <ChipModel>{
            "name": "Galvanic Software",
            "bonus": "+{% Total Damage",
            "description": "Boosts total damage",
            "requirements": [
                {
                    "item": "Dementia",
                    "quantity": 300000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "29",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "dmg",
            "baseValue": 10
        }),
        new ChipBase(13, <ChipModel>{
            "name": "Galvanic Processor",
            "bonus": "+{ Base Efficiency for all skills",
            "description": "Boosts base skilling efficiency",
            "requirements": [
                {
                    "item": "GalaxyB2",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "31",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "10",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "eff",
            "baseValue": 250
        }),
        new ChipBase(14, <ChipModel>{
            "name": "Wood Chip",
            "bonus": "+{% Multikill per Damage Tier for all worlds",
            "description": "Boosts multikill",
            "requirements": [
                {
                    "item": "Tree8",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "33",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "11",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": "mkill",
            "baseValue": 15
        }),
        new ChipBase(15, <ChipModel>{
            "name": "Silkrode Nanochip",
            "bonus": "Doubles the bonuses of all active Star Signs. *Can Only Equip 1 per player*",
            "description": "Bolsters active star signs",
            "requirements": [
                {
                    "item": "CraftMat10",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "35",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "12",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "star",
            "baseValue": 1
        }),
        new ChipBase(16, <ChipModel>{
            "name": "Silkrode Motherboard",
            "bonus": "Doubles MISC bonuses of currently equipped Trophy. *Can Only Equip 1 per player*",
            "description": "Bolsters equipped trophy",
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "37",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "troph",
            "baseValue": 1
        }),
        new ChipBase(17, <ChipModel>{
            "name": "Silkrode Software",
            "bonus": "Doubles MISC bonuses of keychain equipped in the upper keychain slot. *Can Only Equip 1 per player*",
            "description": "Bolsters equipped keychain",
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "39",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "key1",
            "baseValue": 1
        }),
        new ChipBase(18, <ChipModel>{
            "name": "Silkrode Processor",
            "bonus": "Doubles MISC bonuses of currently equipped Pendant. *Can Only Equip 1 per player*",
            "description": "Bolsters equipped pendant",
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "41",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "pend",
            "baseValue": 1
        }),
        new ChipBase(19, <ChipModel>{
            "name": "Poker Chip",
            "bonus": "Your weapon gives 1.{x more Weapon Power. *Can Only Equip 1 per player*",
            "description": "Bolsters equipped Weapon",
            "requirements": [
                {
                    "item": "CraftMat14",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "43",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "weppow",
            "baseValue": 25
        }),
        new ChipBase(20, <ChipModel>{
            "name": "Omega Nanochip",
            "bonus": "Doubles bonus of card equipped in top left slot. *Can Only Equip 1 per player*",
            "description": "Bolsters an equipped card",
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "45",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "card1",
            "baseValue": 1
        }),
        new ChipBase(21, <ChipModel>{
            "name": "Omega Motherboard",
            "bonus": "Doubles bonus of card equipped in bottom right slot. *Can Only Equip 1 per player*",
            "description": "Bolsters an equipped card",
            "requirements": [
                {
                    "item": "Fish8",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "47",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "16",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": "card2",
            "baseValue": 1
        })    
]
}
