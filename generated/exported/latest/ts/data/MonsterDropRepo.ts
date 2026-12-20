import { DropKindEnum } from '../enum/dropKindEnum';
import { DropModel } from '../model/dropModel';
import { EnemyTableModel } from '../model/enemyTableModel';

export class EnemyTableBase { constructor(public index: number, public data: EnemyTableModel) { } }



export const initMonsterDropRepo = () => {
    return [    
        new EnemyTableBase(0, <EnemyTableModel>{
            "monster": "frogP",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.0014,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Poisonic Frog"
        }),
        new EnemyTableBase(1, <EnemyTableModel>{
            "monster": "frogNest",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Frog Nest"
        }),
        new EnemyTableBase(2, <EnemyTableModel>{
            "monster": "frogD",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.014,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Globohopper"
        }),
        new EnemyTableBase(3, <EnemyTableModel>{
            "monster": "frogY",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.017,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "King Frog"
        }),
        new EnemyTableBase(4, <EnemyTableModel>{
            "monster": "frogR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Lava Slimer"
        }),
        new EnemyTableBase(5, <EnemyTableModel>{
            "monster": "frogW",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Chromatium Frog"
        }),
        new EnemyTableBase(6, <EnemyTableModel>{
            "monster": "frogGG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Eldritch Croaker"
        }),
        new EnemyTableBase(7, <EnemyTableModel>{
            "monster": "frogGR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Grandfrogger"
        }),
        new EnemyTableBase(8, <EnemyTableModel>{
            "monster": "frogGR2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rotting Grandfrogger"
        }),
        new EnemyTableBase(9, <EnemyTableModel>{
            "monster": "frogGR3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Forlorn Grandfrogger"
        }),
        new EnemyTableBase(10, <EnemyTableModel>{
            "monster": "frogGR4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Vengeful Grandfrogger"
        }),
        new EnemyTableBase(11, <EnemyTableModel>{
            "monster": "frogFiller1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(12, <EnemyTableModel>{
            "monster": "frogFiller1b",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(13, <EnemyTableModel>{
            "monster": "frogFiller1d",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(14, <EnemyTableModel>{
            "monster": "Meteor",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Fallen Meteor"
        }),
        new EnemyTableBase(15, <EnemyTableModel>{
            "monster": "rocky",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.016,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Grumblo"
        }),
        new EnemyTableBase(16, <EnemyTableModel>{
            "monster": "cactus",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.022,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Cactopunk"
        }),
        new EnemyTableBase(17, <EnemyTableModel>{
            "monster": "target",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.0017,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Target"
        }),
        new EnemyTableBase(18, <EnemyTableModel>{
            "monster": "totem",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.016,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Lazlo"
        }),
        new EnemyTableBase(19, <EnemyTableModel>{
            "monster": "steakR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.018,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Beefie"
        }),
        new EnemyTableBase(20, <EnemyTableModel>{
            "monster": "potatoB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Crescent Spud"
        }),
        new EnemyTableBase(21, <EnemyTableModel>{
            "monster": "snakeZ",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Snakenhotep"
        }),
        new EnemyTableBase(22, <EnemyTableModel>{
            "monster": "snakeZ2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Enraged Snakenhotep"
        }),
        new EnemyTableBase(23, <EnemyTableModel>{
            "monster": "snakeZ3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Inevitable Snakenhotep"
        }),
        new EnemyTableBase(24, <EnemyTableModel>{
            "monster": "iceknight",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Ice Guard"
        }),
        new EnemyTableBase(25, <EnemyTableModel>{
            "monster": "iceBossZ",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Glaciaxus"
        }),
        new EnemyTableBase(26, <EnemyTableModel>{
            "monster": "iceBossZ2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Glaciaxus"
        }),
        new EnemyTableBase(27, <EnemyTableModel>{
            "monster": "iceBossZ3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits1",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DungCredits2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Caustic Glaciaxus"
        }),
        new EnemyTableBase(28, <EnemyTableModel>{
            "monster": "frogFiller3de",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(29, <EnemyTableModel>{
            "monster": "frogFiller3fd",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(30, <EnemyTableModel>{
            "monster": "frogFiller3drt",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(31, <EnemyTableModel>{
            "monster": "frogFiller3ed",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(32, <EnemyTableModel>{
            "monster": "ForgeA",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CopperBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats17",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "IronBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats18",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShirts12",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats28",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants4",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Fire Forge"
        }),
        new EnemyTableBase(33, <EnemyTableModel>{
            "monster": "ForgeB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PlatBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants5",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DementiaBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "VoidBar",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Cinder Forge"
        }),
        new EnemyTableBase(34, <EnemyTableModel>{
            "monster": "Bandit_Bob",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 0.2,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 1,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 0.1,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 0.01,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest19",
                    "chance": 0.07,
                    "quantity": 69,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bandit Bob"
        }),
        new EnemyTableBase(35, <EnemyTableModel>{
            "monster": "fm_rat",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Sewers2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ27",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                }
            ],
            "displayName": "Verminous"
        }),
        new EnemyTableBase(36, <EnemyTableModel>{
            "monster": "mushPtutorial",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 50,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(37, <EnemyTableModel>{
            "monster": "demonPtutorial",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.4,
                    "quantity": 250,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(38, <EnemyTableModel>{
            "monster": "behemoth",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(39, <EnemyTableModel>{
            "monster": "AlienTreetutorial",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(40, <EnemyTableModel>{
            "monster": "Starlight",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(41, <EnemyTableModel>{
            "monster": "Crystal0",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsA14",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.005,
                    "quantity": 3618100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5b",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Carrot"
        }),
        new EnemyTableBase(42, <EnemyTableModel>{
            "monster": "Crystal1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsB13",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.005,
                    "quantity": 3618100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable11",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5c",
                    "chance": 1,
                    "quantity": 3,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Crabal"
        }),
        new EnemyTableBase(43, <EnemyTableModel>{
            "monster": "Crystal2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsE15",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.005,
                    "quantity": 3618100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable17",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable18",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5b",
                    "chance": 1,
                    "quantity": 3,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Cattle"
        }),
        new EnemyTableBase(44, <EnemyTableModel>{
            "monster": "Crystal3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsG14",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.005,
                    "quantity": 3618100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable22",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Custard"
        }),
        new EnemyTableBase(45, <EnemyTableModel>{
            "monster": "Crystal4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsH14",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "DropTable25",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable28",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Capybara"
        }),
        new EnemyTableBase(46, <EnemyTableModel>{
            "monster": "Crystal5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsI15",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable30",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable31",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable32",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable33",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Candalight"
        }),
        new EnemyTableBase(47, <EnemyTableModel>{
            "monster": "Crystal6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ99",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea2"
                },
                {
                    "item": "DropTable34",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Cuttlefish"
        }),
        new EnemyTableBase(48, <EnemyTableModel>{
            "monster": "mushG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 5,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands1",
                    "chance": 0.22,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA0",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShirts16",
                    "chance": 0.00035,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.001,
                    "quantity": 3615100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "StoneW2",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Cutter",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Green Mushroom"
        }),
        new EnemyTableBase(49, <EnemyTableModel>{
            "monster": "mushR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 15,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands4",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA1",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 0.0052,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Red Mushroom"
        }),
        new EnemyTableBase(50, <EnemyTableModel>{
            "monster": "mushW",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 440,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest15",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TreeInterior1b",
                    "chance": 7.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA16",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3c",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5b",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Wood Mushroom"
        }),
        new EnemyTableBase(51, <EnemyTableModel>{
            "monster": "frogG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.48,
                    "quantity": 35,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0.21,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA2",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest3",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Picnic_Stowaway2"
                },
                {
                    "item": "Quest4",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Picnic_Stowaway2"
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.002,
                    "quantity": 3615100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr1",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorageF",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats6",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 0.0038,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Frog"
        }),
        new EnemyTableBase(52, <EnemyTableModel>{
            "monster": "beanG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.46,
                    "quantity": 70,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands3",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA3",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StoneA2",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats25",
                    "chance": 3.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.0033,
                    "quantity": 3615100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 0.0045,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bored Bean"
        }),
        new EnemyTableBase(53, <EnemyTableModel>{
            "monster": "slimeG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.44,
                    "quantity": 110,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Jungle1",
                    "chance": 0.19,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA4",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 3e-05,
                    "quantity": 43,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.004,
                    "quantity": 3615100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "OilBarrel2",
                    "chance": 0.0003,
                    "quantity": 10,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 2e-05,
                    "quantity": 47,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Slime"
        }),
        new EnemyTableBase(54, <EnemyTableModel>{
            "monster": "snakeG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.43,
                    "quantity": 150,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Jungle2",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA5",
                    "chance": 0.023,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 0.0005,
                    "quantity": 70,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth2",
                    "chance": 0.0005,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.005,
                    "quantity": 3615100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "Quest7",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Stiltzcho2"
                },
                {
                    "item": "StampA7",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvBag100",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Baby Boa"
        }),
        new EnemyTableBase(55, <EnemyTableModel>{
            "monster": "carrotO",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.41,
                    "quantity": 200,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Jungle3",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA6",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentBows4",
                    "chance": 4e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Carrotman"
        }),
        new EnemyTableBase(56, <EnemyTableModel>{
            "monster": "goblinG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.39,
                    "quantity": 250,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Forest1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA7",
                    "chance": 0.018,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StoneHelm1",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 3e-05,
                    "quantity": 44,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Glublin"
        }),
        new EnemyTableBase(57, <EnemyTableModel>{
            "monster": "plank",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.37,
                    "quantity": 290,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Forest2",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA8",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 3e-05,
                    "quantity": 48,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "Quest12",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Dog_Bone1"
                },
                {
                    "item": "FoodHealth3",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShirts19",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 0.0045,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Wode Board"
        }),
        new EnemyTableBase(58, <EnemyTableModel>{
            "monster": "frogBIG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.35,
                    "quantity": 350,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Forest3",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA9",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampA10",
                    "chance": 3e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth3",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotRe2",
                    "chance": 0.001,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA8",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Papua_Piggea1"
                },
                {
                    "item": "ObolBronzePop",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Gigafrog"
        }),
        new EnemyTableBase(59, <EnemyTableModel>{
            "monster": "branch",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.3,
                    "quantity": 270,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "TreeInterior1",
                    "chance": 0.21,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA12",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "TreeInterior1b",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 0.0002,
                    "quantity": 68,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3c",
                    "chance": 0.0057,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Walking Stick"
        }),
        new EnemyTableBase(60, <EnemyTableModel>{
            "monster": "acorn",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.3,
                    "quantity": 300,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "TreeInterior2",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA13",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3c",
                    "chance": 0.0065,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Nutto"
        }),
        new EnemyTableBase(61, <EnemyTableModel>{
            "monster": "poopSmall",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.3,
                    "quantity": 480,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Sewers1",
                    "chance": 0.24,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA10",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Sewers1b",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 0.0001,
                    "quantity": 69,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "Quest22",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton2"
                },
                {
                    "item": "Quest22",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton3"
                },
                {
                    "item": "Quest22",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "DropTable3b",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Poop"
        }),
        new EnemyTableBase(62, <EnemyTableModel>{
            "monster": "ratB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.3,
                    "quantity": 550,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Sewers2",
                    "chance": 0.19,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA11",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest14",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "TP_Pete2"
                },
                {
                    "item": "Quest23",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton3"
                },
                {
                    "item": "Quest23",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "DropTable3b",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Rat"
        }),
        new EnemyTableBase(63, <EnemyTableModel>{
            "monster": "poopD",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.99,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Sewers3",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsA15",
                    "chance": 0.0015,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                }
            ],
            "displayName": "Boop"
        }),
        new EnemyTableBase(64, <EnemyTableModel>{
            "monster": "babayaga",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 800,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ0",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "BabaYagaETC",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 0.06,
                    "quantity": 63,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "Quest41",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 0.5,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Baba Yaga"
        }),
        new EnemyTableBase(65, <EnemyTableModel>{
            "monster": "poopBig",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "JobApplication",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.06,
                    "quantity": 24,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "Sewers1",
                    "chance": 1,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentToolsHatchet2b",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentTools10",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Sewers1b",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dr Defecaus"
        }),
        new EnemyTableBase(66, <EnemyTableModel>{
            "monster": "slimeB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ26",
                    "chance": 0.99,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant32",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShoes7",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Jungle1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Glunko The Massive"
        }),
        new EnemyTableBase(67, <EnemyTableModel>{
            "monster": "wolfA",
            "drops": [
                {
                    "item": "Crystal1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Meatloaf",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats39",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolAmarokA",
                    "chance": 0.0007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest17",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key1",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Amarok"
        }),
        new EnemyTableBase(68, <EnemyTableModel>{
            "monster": "GrasslandsBoss",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Meatloaf",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ2",
                    "chance": 0.045,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats39",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest17",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(69, <EnemyTableModel>{
            "monster": "wolfB",
            "drops": [
                {
                    "item": "Crystal1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Meatloaf",
                    "chance": 0.1,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ4",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats39",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolAmarokA",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest17",
                    "chance": 0.4,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest29",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 1,
                    "quantity": 4,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 1,
                    "quantity": 4,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 4,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key1",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chaotic Amarok"
        }),
        new EnemyTableBase(70, <EnemyTableModel>{
            "monster": "wolfC",
            "drops": [
                {
                    "item": "Crystal1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Meatloaf",
                    "chance": 0.05,
                    "quantity": 10,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ14",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats39",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolAmarokA",
                    "chance": 0.0085,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape3",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 0.25,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest17",
                    "chance": 0.5,
                    "quantity": 6,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest29",
                    "chance": 0.5,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key1",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Radiant Amarok"
        }),
        new EnemyTableBase(71, <EnemyTableModel>{
            "monster": "BossPart",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(72, <EnemyTableModel>{
            "monster": "rockG",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Healing Rune"
        }),
        new EnemyTableBase(73, <EnemyTableModel>{
            "monster": "rockB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Shielding Rune"
        }),
        new EnemyTableBase(74, <EnemyTableModel>{
            "monster": "rockS",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Skeleton Rune"
        }),
        new EnemyTableBase(75, <EnemyTableModel>{
            "monster": "Iceball",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Ice Ball"
        }),
        new EnemyTableBase(76, <EnemyTableModel>{
            "monster": "jarSand",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 310,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertA1",
                    "chance": 0.22,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB1",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats9",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DesertA1b",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sandy Pot"
        }),
        new EnemyTableBase(77, <EnemyTableModel>{
            "monster": "mimicA",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.47,
                    "quantity": 350,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertA2",
                    "chance": 0.212,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldricP1",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Goldric3"
                },
                {
                    "item": "CardsB2",
                    "chance": 0.009,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "InvBag101",
                    "chance": 2.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 5e-06,
                    "quantity": 16,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mimic"
        }),
        new EnemyTableBase(78, <EnemyTableModel>{
            "monster": "crabcake",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.45,
                    "quantity": 380,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertA3",
                    "chance": 0.205,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB3",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DesertA3b",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 2.5e-05,
                    "quantity": 41,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 0.0036,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crabcake"
        }),
        new EnemyTableBase(79, <EnemyTableModel>{
            "monster": "shovelR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.43,
                    "quantity": 220,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsB12",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dig Doug"
        }),
        new EnemyTableBase(80, <EnemyTableModel>{
            "monster": "coconut",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.43,
                    "quantity": 400,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertB1",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldricP2",
                    "chance": 0.075,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Goldric3"
                },
                {
                    "item": "CardsB4",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 2e-06,
                    "quantity": 17,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mafioso"
        }),
        new EnemyTableBase(81, <EnemyTableModel>{
            "monster": "sandcastle",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.4,
                    "quantity": 430,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertB2",
                    "chance": 0.19,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldricP3",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Goldric3"
                },
                {
                    "item": "CardsB5",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.0008,
                    "quantity": 38,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sand Castle"
        }),
        new EnemyTableBase(82, <EnemyTableModel>{
            "monster": "pincermin",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.38,
                    "quantity": 460,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertB3",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB6",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes4",
                    "chance": 3e-06,
                    "quantity": 53,
                    "kind": DropKindEnum.Recipe,
                    "questLink": "(Enter World 4)"
                },
                {
                    "item": "DropTable7",
                    "chance": 0.0037,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Pincermin"
        }),
        new EnemyTableBase(83, <EnemyTableModel>{
            "monster": "potato",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.37,
                    "quantity": 490,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertB4",
                    "chance": 0.17,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB7",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 0.0039,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mashed Potato"
        }),
        new EnemyTableBase(84, <EnemyTableModel>{
            "monster": "steak",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.36,
                    "quantity": 520,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertC1",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB8",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.0001,
                    "quantity": 79,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Tyson"
        }),
        new EnemyTableBase(85, <EnemyTableModel>{
            "monster": "moonman",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.35,
                    "quantity": 555,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertC2",
                    "chance": 0.165,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DesertC2b",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB9",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest18",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Loominadi1"
                },
                {
                    "item": "EquipmentHats14",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Moonmoon"
        }),
        new EnemyTableBase(86, <EnemyTableModel>{
            "monster": "sandgiant",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.34,
                    "quantity": 610,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertC3",
                    "chance": 0.152,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB10",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 1.7e-05,
                    "quantity": 58,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 0.0037,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sand Giant"
        }),
        new EnemyTableBase(87, <EnemyTableModel>{
            "monster": "snailZ",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.35,
                    "quantity": 670,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DesertC4",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsB11",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant14",
                    "chance": 2e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 0.0039,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Snelbie"
        }),
        new EnemyTableBase(88, <EnemyTableModel>{
            "monster": "babaHour",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 3000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Hgg",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 0.4,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.06,
                    "quantity": 66,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3b",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ5",
                    "chance": 0.024,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.06,
                    "quantity": 75,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Biggie Hours"
        }),
        new EnemyTableBase(89, <EnemyTableModel>{
            "monster": "babaMummy",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 7500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ6",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Key2",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.06,
                    "quantity": 65,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.75,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3b",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants19",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "MidnightCookie",
                    "chance": 0.2,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "King Doot"
        }),
        new EnemyTableBase(90, <EnemyTableModel>{
            "monster": "Boss2A",
            "drops": [
                {
                    "item": "Crystal2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ3",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "MidnightCookie",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolEfauntA",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats2",
                    "chance": 0.000667,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.04,
                    "quantity": 75,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EfauntDrop1",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Efaunt"
        }),
        new EnemyTableBase(91, <EnemyTableModel>{
            "monster": "Boss2B",
            "drops": [
                {
                    "item": "Crystal2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ7",
                    "chance": 0.016,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "MidnightCookie",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolEfauntA",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats2",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EfauntDrop1",
                    "chance": 0.4,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EfauntDrop2",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chaotic Efaunt"
        }),
        new EnemyTableBase(92, <EnemyTableModel>{
            "monster": "Boss2C",
            "drops": [
                {
                    "item": "Crystal2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ15",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "MidnightCookie",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolEfauntA",
                    "chance": 0.018,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats2",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EfauntDrop1",
                    "chance": 0.9,
                    "quantity": 12,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EfauntDrop2",
                    "chance": 0.5,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape4",
                    "chance": 0.0007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Gilded Efaunt"
        }),
        new EnemyTableBase(93, <EnemyTableModel>{
            "monster": "EfauntArm",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ3",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                }
            ],
            "displayName": "Error"
        }),
        new EnemyTableBase(94, <EnemyTableModel>{
            "monster": "sheep",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 730,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowA1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE0",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues16",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB5",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sheepie"
        }),
        new EnemyTableBase(95, <EnemyTableModel>{
            "monster": "flake",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.46,
                    "quantity": 770,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowA2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE1",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampB7",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SnowA2a",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Frost Flake"
        }),
        new EnemyTableBase(96, <EnemyTableModel>{
            "monster": "stache",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.43,
                    "quantity": 800,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowA3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE2",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotGr3",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues17",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sir Stache"
        }),
        new EnemyTableBase(97, <EnemyTableModel>{
            "monster": "ram",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowA4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE14",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentRings23",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats11",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.0034,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dedotated Ram"
        }),
        new EnemyTableBase(98, <EnemyTableModel>{
            "monster": "bloque",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.41,
                    "quantity": 830,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowB1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE3",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues19",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotMana3",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bloque"
        }),
        new EnemyTableBase(99, <EnemyTableModel>{
            "monster": "mamoth",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.39,
                    "quantity": 865,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowB2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE4",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SnowB2a",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvBag110",
                    "chance": 8e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest63",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Shuvelle5"
                },
                {
                    "item": "DropTable15",
                    "chance": 0.0027,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mamooth"
        }),
        new EnemyTableBase(100, <EnemyTableModel>{
            "monster": "snowball",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.37,
                    "quantity": 870,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowB5",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE5",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampB10",
                    "chance": 2.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth10",
                    "chance": 0.009,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest63",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Shuvelle6"
                },
                {
                    "item": "DropTable15",
                    "chance": 0.0029,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Snowman"
        }),
        new EnemyTableBase(101, <EnemyTableModel>{
            "monster": "penguin",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.36,
                    "quantity": 880,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowB3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE6",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues16",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Penguin"
        }),
        new EnemyTableBase(102, <EnemyTableModel>{
            "monster": "thermostat",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.35,
                    "quantity": 920,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowB4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE7",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampB12",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest63",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Shuvelle7"
                },
                {
                    "item": "SmithingRecipes4",
                    "chance": 8e-07,
                    "quantity": 54,
                    "kind": DropKindEnum.Recipe,
                    "questLink": "(Enter World 4)"
                },
                {
                    "item": "DropTable15",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Thermister"
        }),
        new EnemyTableBase(103, <EnemyTableModel>{
            "monster": "glass",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.34,
                    "quantity": 955,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowC1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE8",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues17",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Quenchie"
        }),
        new EnemyTableBase(104, <EnemyTableModel>{
            "monster": "snakeB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.32,
                    "quantity": 985,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowC2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE9",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues19",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Cryosnake"
        }),
        new EnemyTableBase(105, <EnemyTableModel>{
            "monster": "speaker",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.3,
                    "quantity": 1020,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowC3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE10",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth9",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bop Box"
        }),
        new EnemyTableBase(106, <EnemyTableModel>{
            "monster": "eye",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.28,
                    "quantity": 1075,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowC4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE11",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SnowC4a",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Neyeptune"
        }),
        new EnemyTableBase(107, <EnemyTableModel>{
            "monster": "skele",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 100,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsE12",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Xylobone"
        }),
        new EnemyTableBase(108, <EnemyTableModel>{
            "monster": "skele2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SnowC5",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest78",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsE13",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bloodbone"
        }),
        new EnemyTableBase(109, <EnemyTableModel>{
            "monster": "Boss3A",
            "drops": [
                {
                    "item": "Crystal3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ8",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolChizoarA",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant24",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Chiz0",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key3",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chizoar"
        }),
        new EnemyTableBase(110, <EnemyTableModel>{
            "monster": "Boss3B",
            "drops": [
                {
                    "item": "Crystal3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ9",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolChizoarA",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant24",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Chiz0",
                    "chance": 0.4,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Chiz1",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key3",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chaotic Chizoar"
        }),
        new EnemyTableBase(111, <EnemyTableModel>{
            "monster": "Boss3C",
            "drops": [
                {
                    "item": "Crystal3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ16",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolChizoarA",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant24",
                    "chance": 0.014,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape5",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Chiz0",
                    "chance": 0.5,
                    "quantity": 7,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Chiz1",
                    "chance": 0.5,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ2",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key3",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Blighted Chizoar"
        }),
        new EnemyTableBase(112, <EnemyTableModel>{
            "monster": "mini3a",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 13000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ12",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "WorshipSkull8",
                    "chance": 0.009,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolSlush",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key3",
                    "chance": 0.8,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes3",
                    "chance": 0.06,
                    "quantity": 20,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3b",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3b",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dilapidated Slush"
        }),
        new EnemyTableBase(113, <EnemyTableModel>{
            "monster": "Boss4A",
            "drops": [
                {
                    "item": "Crystal4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ10",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolTroll",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TrollPart",
                    "chance": 0.13,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Massive Troll"
        }),
        new EnemyTableBase(114, <EnemyTableModel>{
            "monster": "Boss4B",
            "drops": [
                {
                    "item": "Crystal4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ11",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolTroll",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TrollPart",
                    "chance": 0.3,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chaotic Troll"
        }),
        new EnemyTableBase(115, <EnemyTableModel>{
            "monster": "Boss4C",
            "drops": [
                {
                    "item": "Crystal4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 20000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ17",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ObolTroll",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TrollPart",
                    "chance": 0.5,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape6",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ2",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Blitzkrieg Troll"
        }),
        new EnemyTableBase(116, <EnemyTableModel>{
            "monster": "mini4a",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ13",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Key4",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes3",
                    "chance": 0.02,
                    "quantity": 21,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3b",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PetEgg",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Ladle",
                    "chance": 1,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes4",
                    "chance": 0.008,
                    "quantity": 50,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mutated Mush"
        }),
        new EnemyTableBase(117, <EnemyTableModel>{
            "monster": "mini5a",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 20000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ24",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 0.001,
                    "quantity": 33,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "ObolLava",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 0.002,
                    "quantity": 34,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "Key5",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 0.0005,
                    "quantity": 35,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "FoodG13",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Domeo Magmus"
        }),
        new EnemyTableBase(118, <EnemyTableModel>{
            "monster": "mini6a",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 100000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ25",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 0.0008,
                    "quantity": 22,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentKeychain29",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 0.0008,
                    "quantity": 46,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "FoodG13",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Demented Spiritlord"
        }),
        new EnemyTableBase(119, <EnemyTableModel>{
            "monster": "mushP",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1100,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShoes30",
                    "chance": 6e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG1",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Purp Mushroom"
        }),
        new EnemyTableBase(120, <EnemyTableModel>{
            "monster": "w4a2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1260,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA2b",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Line12",
                    "chance": 2.2e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorage22",
                    "chance": 8e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG2",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "TV"
        }),
        new EnemyTableBase(121, <EnemyTableModel>{
            "monster": "w4a3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1430,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShoes32",
                    "chance": 6e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG3",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Donut"
        }),
        new EnemyTableBase(122, <EnemyTableModel>{
            "monster": "demonP",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1660,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentRings24",
                    "chance": 4e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG4",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 0.0034,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Demon Genie"
        }),
        new EnemyTableBase(123, <EnemyTableModel>{
            "monster": "w4b2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1850,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyB1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Weight3",
                    "chance": 1.9e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG6",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.0027,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Soda Can"
        }),
        new EnemyTableBase(124, <EnemyTableModel>{
            "monster": "w4b1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2100,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyB2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA29",
                    "chance": 3.8e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG5",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Flying Worm"
        }),
        new EnemyTableBase(125, <EnemyTableModel>{
            "monster": "w4b3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2300,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyB3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorageS",
                    "chance": 3.8e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG7",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats13",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.0029,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Gelatinous Cuboid"
        }),
        new EnemyTableBase(126, <EnemyTableModel>{
            "monster": "w4b4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyB4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentRings25",
                    "chance": 4e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG8",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Choccie"
        }),
        new EnemyTableBase(127, <EnemyTableModel>{
            "monster": "w4b5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2700,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyB5",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorage23",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG9",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Biggole Wurm"
        }),
        new EnemyTableBase(128, <EnemyTableModel>{
            "monster": "w4c1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3100,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyC1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyC1b",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG10",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Clammie"
        }),
        new EnemyTableBase(129, <EnemyTableModel>{
            "monster": "w4c2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyC2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG11",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes4",
                    "chance": 3e-07,
                    "quantity": 55,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Octodar"
        }),
        new EnemyTableBase(130, <EnemyTableModel>{
            "monster": "w4c3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 4500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyC3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Line3",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG12",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Flombeige"
        }),
        new EnemyTableBase(131, <EnemyTableModel>{
            "monster": "w4c4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyC4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key4",
                    "chance": 6.667e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsG13",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 0.0032,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Stilted Seeker"
        }),
        new EnemyTableBase(132, <EnemyTableModel>{
            "monster": "w5a1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaA1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "LavaA1b",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 2e-08,
                    "quantity": 4,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsH1",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Suggma"
        }),
        new EnemyTableBase(133, <EnemyTableModel>{
            "monster": "w5a2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 7000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaA2",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 1e-05,
                    "quantity": 20,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsH2",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampC16",
                    "chance": 3e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Maccie"
        }),
        new EnemyTableBase(134, <EnemyTableModel>{
            "monster": "w5a3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 8500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaA3",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH3",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 4e-06,
                    "quantity": 21,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mister Brightside"
        }),
        new EnemyTableBase(135, <EnemyTableModel>{
            "monster": "w5a4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaA4",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 1e-06,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsH4",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "InvStorageC",
                    "chance": 1.01e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 0.0034,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Cheese Nub"
        }),
        new EnemyTableBase(136, <EnemyTableModel>{
            "monster": "w5a5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 12500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaA5",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "LavaA5b",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 6e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsH5",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 0.0037,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Stiltmole"
        }),
        new EnemyTableBase(137, <EnemyTableModel>{
            "monster": "w5b1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 15000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH6",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 4e-07,
                    "quantity": 2,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Molti"
        }),
        new EnemyTableBase(138, <EnemyTableModel>{
            "monster": "w5b2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 17000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH7",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 2e-07,
                    "quantity": 3,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Purgatory Stalker"
        }),
        new EnemyTableBase(139, <EnemyTableModel>{
            "monster": "w5b3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 19000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB3",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "LavaB3b",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH8",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 1e-06,
                    "quantity": 5,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0029,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Citringe"
        }),
        new EnemyTableBase(140, <EnemyTableModel>{
            "monster": "w5b4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 22000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB4",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH9",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 1e-06,
                    "quantity": 6,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats12",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Lampar"
        }),
        new EnemyTableBase(141, <EnemyTableModel>{
            "monster": "w5b5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 25000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB5",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH10",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 1e-06,
                    "quantity": 7,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Fire Spirit"
        }),
        new EnemyTableBase(142, <EnemyTableModel>{
            "monster": "w5b6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 29000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaB6",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key5",
                    "chance": 1.333334e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH11",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes5",
                    "chance": 5e-07,
                    "quantity": 22,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Biggole Mole"
        }),
        new EnemyTableBase(143, <EnemyTableModel>{
            "monster": "w5c1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 36000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaC1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key5",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH12",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crawler"
        }),
        new EnemyTableBase(144, <EnemyTableModel>{
            "monster": "w5c2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 50000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "LavaC2",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key5",
                    "chance": 4e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsH13",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StampA37",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Tremor Wurm"
        }),
        new EnemyTableBase(145, <EnemyTableModel>{
            "monster": "Boss5A",
            "drops": [
                {
                    "item": "Crystal5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "KrukPart",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ18",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant29",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolKruk",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA6",
                    "chance": 0.05,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Kattlekruk"
        }),
        new EnemyTableBase(146, <EnemyTableModel>{
            "monster": "Boss5B",
            "drops": [
                {
                    "item": "Crystal5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "KrukPart",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "KrukPart2",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant29",
                    "chance": 3.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolKruk",
                    "chance": 0.00022,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT6",
                    "chance": 0.05,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ19",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Chaotic Kattlekruk"
        }),
        new EnemyTableBase(147, <EnemyTableModel>{
            "monster": "Boss5C",
            "drops": [
                {
                    "item": "Crystal5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 20000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "KrukPart",
                    "chance": 0.4,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "KrukPart2",
                    "chance": 0.08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPendant29",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolKruk",
                    "chance": 0.0014,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW7",
                    "chance": 0.05,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneHelm7",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ20",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape13",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                },
                {
                    "item": "Key5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: Bosses can now drop Boss Keys, 1/25 per level)"
                }
            ],
            "displayName": "Sacrilegious Kattlekruk"
        }),
        new EnemyTableBase(148, <EnemyTableModel>{
            "monster": "riftAll",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "The Rift"
        }),
        new EnemyTableBase(149, <EnemyTableModel>{
            "monster": "rift1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rift Spooker"
        }),
        new EnemyTableBase(150, <EnemyTableModel>{
            "monster": "rift2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rift Slug"
        }),
        new EnemyTableBase(151, <EnemyTableModel>{
            "monster": "rift3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rift Jocund"
        }),
        new EnemyTableBase(152, <EnemyTableModel>{
            "monster": "rift4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rift Hivemind"
        }),
        new EnemyTableBase(153, <EnemyTableModel>{
            "monster": "rift5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 6000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest74",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rift Stalker"
        }),
        new EnemyTableBase(154, <EnemyTableModel>{
            "monster": "w6a1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 65000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI1",
                    "chance": 2.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2e-08,
                    "quantity": 4,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats90",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Straw Hat found in the Ninja Castle)"
                },
                {
                    "item": "EquipmentHats91",
                    "chance": 3.4000000000000003e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Wig Bandana found in the Ninja Castle)"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sprout Spirit"
        }),
        new EnemyTableBase(155, <EnemyTableModel>{
            "monster": "w6a2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 72000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA2",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SpiA2b",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 6e-07,
                    "quantity": 5,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsI2",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats104",
                    "chance": 4e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Charcoal Hat found in the Ninja Castle)"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Ricecake"
        }),
        new EnemyTableBase(156, <EnemyTableModel>{
            "monster": "w6a3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 80000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA3",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI3",
                    "chance": 1.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 5e-07,
                    "quantity": 6,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats92",
                    "chance": 2.3120000000000003e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Funky Hat found in the Ninja Castle)"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "River Spirit"
        }),
        new EnemyTableBase(157, <EnemyTableModel>{
            "monster": "w6a4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 89000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA4",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI4",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 4e-07,
                    "quantity": 7,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats93",
                    "chance": 1.5721600000000002e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Reinforced Headband found in the Ninja Castle)"
                },
                {
                    "item": "EquipmentHats94",
                    "chance": 1.0690688000000003e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Shogun Helmet found in the Ninja Castle)"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.0034,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Baby Troll"
        }),
        new EnemyTableBase(158, <EnemyTableModel>{
            "monster": "w6a5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 98500,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA5",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorageD",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI5",
                    "chance": 8e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats95",
                    "chance": 7.269667840000002e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Gilded Headband found in the Ninja Castle)"
                },
                {
                    "item": "DropTable29",
                    "chance": 0.0037,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Woodlin Spirit"
        }),
        new EnemyTableBase(159, <EnemyTableModel>{
            "monster": "w6b1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 130000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiB1",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI6",
                    "chance": 6e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats96",
                    "chance": 4.943374131200002e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Bamboo Hat found in the Ninja Castle)"
                },
                {
                    "item": "DropTable30",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bamboo Spirit"
        }),
        new EnemyTableBase(160, <EnemyTableModel>{
            "monster": "w6b2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 145000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiB2",
                    "chance": 0.14,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SpiB2b",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 5e-09,
                    "quantity": 28,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsI7",
                    "chance": 5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats97",
                    "chance": 3.361494409216001e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Festive Beast Mask found in the Ninja Castle)"
                },
                {
                    "item": "DropTable30",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Lantern Spirit"
        }),
        new EnemyTableBase(161, <EnemyTableModel>{
            "monster": "w6b3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 160000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiB3",
                    "chance": 0.13,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI8",
                    "chance": 3e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 3.4e-07,
                    "quantity": 27,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats98",
                    "chance": 2.2858161982668813e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Heiress Headdress found in the Ninja Castle)"
                },
                {
                    "item": "DropTable30",
                    "chance": 0.0029,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mama Troll"
        }),
        new EnemyTableBase(162, <EnemyTableModel>{
            "monster": "w6b4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 175000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiB4",
                    "chance": 0.13,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI9",
                    "chance": 2e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2.5e-07,
                    "quantity": 26,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats99",
                    "chance": 1.5543550148214793e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Spirited Mane found in the Ninja Castle)"
                },
                {
                    "item": "DropTable30",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Leek Spirit"
        }),
        new EnemyTableBase(163, <EnemyTableModel>{
            "monster": "w6c1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 200000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiC1",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI10",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2.5e-07,
                    "quantity": 25,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats100",
                    "chance": 1.056961410078606e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Fiery Mane found in the Ninja Castle)"
                },
                {
                    "item": "DropTable31",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Ceramic Spirit"
        }),
        new EnemyTableBase(164, <EnemyTableModel>{
            "monster": "w6c2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 230000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiC2",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2.5e-07,
                    "quantity": 29,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "CardsI11",
                    "chance": 8e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Line9",
                    "chance": 9.999e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotGr4",
                    "chance": 0.001,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2.5e-07,
                    "quantity": 30,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth17",
                    "chance": 0.0025,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 2.5e-07,
                    "quantity": 31,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable31",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Skydoggie Spirit"
        }),
        new EnemyTableBase(165, <EnemyTableModel>{
            "monster": "w6d1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 350000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiD1",
                    "chance": 0.11,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI12",
                    "chance": 6e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats102",
                    "chance": 4.887389560203475e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Fanned Blossomage found in the Ninja Castle)"
                },
                {
                    "item": "DropTable32",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Royal Egg"
        }),
        new EnemyTableBase(166, <EnemyTableModel>{
            "monster": "w6d2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 400000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiD2",
                    "chance": 0.11,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI13",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes6",
                    "chance": 1e-07,
                    "quantity": 24,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats103",
                    "chance": 3.323424900938363e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Dainty Brim found in the Ninja Castle)"
                },
                {
                    "item": "DropTable32",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Minichief Spirit"
        }),
        new EnemyTableBase(167, <EnemyTableModel>{
            "monster": "w6d3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 500000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiD3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI14",
                    "chance": 4e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Line14",
                    "chance": 3.3e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest95",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats101",
                    "chance": 7.187337588534522e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Mob Cosplay Craze, and the Guardian Mane found in the Ninja Castle)"
                },
                {
                    "item": "DropTable32",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Samurai Guardian"
        }),
        new EnemyTableBase(168, <EnemyTableModel>{
            "monster": "reindeer",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiD3",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Spirit Reindeer"
        }),
        new EnemyTableBase(169, <EnemyTableModel>{
            "monster": "Boss6A",
            "drops": [
                {
                    "item": "Crystal6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EmpPart",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ21",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ22",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ23",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape17",
                    "chance": 2.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolEmp",
                    "chance": 4e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable30",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable31",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "DropTable32",
                    "chance": 1,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.08333333333333333,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "(Merit: World bosses can now drop gems, 1/12 per level; the first 150 boss fights)"
                }
            ],
            "displayName": "Emperor"
        }),
        new EnemyTableBase(170, <EnemyTableModel>{
            "monster": "caveA",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiD3",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Demon Hound"
        }),
        new EnemyTableBase(171, <EnemyTableModel>{
            "monster": "caveB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsH15",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues29",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Gloomie Mushroom"
        }),
        new EnemyTableBase(172, <EnemyTableModel>{
            "monster": "caveC",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsH16",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues30",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampC24",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest94",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampC25",
                    "chance": 5e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Ancient Golem"
        }),
        new EnemyTableBase(173, <EnemyTableModel>{
            "monster": "caveD",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsH17",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape0",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape1",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape2",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape3",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape4",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape5",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable39",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Crystal Glunko"
        }),
        new EnemyTableBase(174, <EnemyTableModel>{
            "monster": "w7a1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1100000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A1",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ1",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Equinox Broadbass"
        }),
        new EnemyTableBase(175, <EnemyTableModel>{
            "monster": "w7a2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 1600000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A2",
                    "chance": 0.0009,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ2",
                    "chance": 6e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 5e-07,
                    "quantity": 5,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Doodlefish"
        }),
        new EnemyTableBase(176, <EnemyTableModel>{
            "monster": "w7a3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2500000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A3",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ3",
                    "chance": 2.5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 3e-07,
                    "quantity": 6,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Eamsy Earl"
        }),
        new EnemyTableBase(177, <EnemyTableModel>{
            "monster": "w7a4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3500000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A4",
                    "chance": 0.00075,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ4",
                    "chance": 1.5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral1",
                    "chance": 4e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 1e-07,
                    "quantity": 7,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Shellslug"
        }),
        new EnemyTableBase(178, <EnemyTableModel>{
            "monster": "w7a5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 4700000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A5",
                    "chance": 0.0007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ5",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 5e-08,
                    "quantity": 2,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Balloonfish"
        }),
        new EnemyTableBase(179, <EnemyTableModel>{
            "monster": "w7a6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1e-06,
                    "quantity": 7000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A6",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ6",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "ClamPearl0",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Noble Clam"
        }),
        new EnemyTableBase(180, <EnemyTableModel>{
            "monster": "w7a7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A7",
                    "chance": 0.00055,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ7",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral2",
                    "chance": 2e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 4e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Litterfish"
        }),
        new EnemyTableBase(181, <EnemyTableModel>{
            "monster": "w7a8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 13000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A8",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ8",
                    "chance": 4e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Pufferblob"
        }),
        new EnemyTableBase(182, <EnemyTableModel>{
            "monster": "w7a9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 17000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A9",
                    "chance": 0.00045,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ9",
                    "chance": 3e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Demonblub"
        }),
        new EnemyTableBase(183, <EnemyTableModel>{
            "monster": "w7a10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 25300000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A10",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ10",
                    "chance": 2e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Spearfish"
        }),
        new EnemyTableBase(184, <EnemyTableModel>{
            "monster": "w7a11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 35000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A11",
                    "chance": 0.00033,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ11",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral3",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 1e-08,
                    "quantity": 3,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Coralcave Crab"
        }),
        new EnemyTableBase(185, <EnemyTableModel>{
            "monster": "w7a12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 50000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7A12",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ12",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 5e-09,
                    "quantity": 4,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Coralcave Guardian"
        }),
        new EnemyTableBase(186, <EnemyTableModel>{
            "monster": "w7b1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 12500000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B1",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "w7B1b",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ13",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Trench Fish"
        }),
        new EnemyTableBase(187, <EnemyTableModel>{
            "monster": "w7b2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 35000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B2",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ14",
                    "chance": 7e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Boomy Mine"
        }),
        new EnemyTableBase(188, <EnemyTableModel>{
            "monster": "w7b3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 50000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B3",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ15",
                    "chance": 5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Pirate Underling"
        }),
        new EnemyTableBase(189, <EnemyTableModel>{
            "monster": "w7b4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 70000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B4",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ16",
                    "chance": 3e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral4",
                    "chance": 4e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Eggroll"
        }),
        new EnemyTableBase(190, <EnemyTableModel>{
            "monster": "w7b5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 150000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B5",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ17",
                    "chance": 1.5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Jellofish"
        }),
        new EnemyTableBase(191, <EnemyTableModel>{
            "monster": "w7b6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 250000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B6",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ18",
                    "chance": 7e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Kelpfish"
        }),
        new EnemyTableBase(192, <EnemyTableModel>{
            "monster": "w7b7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 600000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B7",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ19",
                    "chance": 5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mantaray"
        }),
        new EnemyTableBase(193, <EnemyTableModel>{
            "monster": "w7b8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2500000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B8",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ20",
                    "chance": 2e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Glowfish"
        }),
        new EnemyTableBase(194, <EnemyTableModel>{
            "monster": "w7b9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 3500000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B9",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ21",
                    "chance": 1.5e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral5",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Ancientfish"
        }),
        new EnemyTableBase(195, <EnemyTableModel>{
            "monster": "w7b10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 5000000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B10",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ22",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral6",
                    "chance": 4e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Magni Pufferfin"
        }),
        new EnemyTableBase(196, <EnemyTableModel>{
            "monster": "w7b11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 500000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B11",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "w7B11b",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ23",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Pirate Deckhand"
        }),
        new EnemyTableBase(197, <EnemyTableModel>{
            "monster": "w7b12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 2000000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "w7B12",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "w7B12b",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ24",
                    "chance": 3e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dreadnaught Captain"
        }),
        new EnemyTableBase(198, <EnemyTableModel>{
            "monster": "w7c3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 5000000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsJ22",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Coral6",
                    "chance": 4e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes7",
                    "chance": 8e-07,
                    "quantity": 0,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Guppy"
        }),
        new EnemyTableBase(199, <EnemyTableModel>{
            "monster": "w7d1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 65000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SpiA1",
                    "chance": 0.16,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardsI1",
                    "chance": 2.5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable34",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "RIP Tide"
        }),
        new EnemyTableBase(200, <EnemyTableModel>{
            "monster": "ChestA1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 100,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW1",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA1",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "OakTree",
                    "chance": 0.6,
                    "quantity": 40,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Copper",
                    "chance": 0.6,
                    "quantity": 30,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CopperBar",
                    "chance": 0.2,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                },
                {
                    "item": "Key1",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W1)"
        }),
        new EnemyTableBase(201, <EnemyTableModel>{
            "monster": "ChestB1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 400,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats17",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA2",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG4",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Iron",
                    "chance": 0.6,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CopperBar",
                    "chance": 0.35,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key1",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "JungleTree",
                    "chance": 0.4,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "BirchTree",
                    "chance": 0.1,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W1)"
        }),
        new EnemyTableBase(202, <EnemyTableModel>{
            "monster": "ChestC1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1250,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.8,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG1",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "IronBar",
                    "chance": 0.1,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gold",
                    "chance": 0.1,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ToiletTree",
                    "chance": 0.5,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key1",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StumpTree",
                    "chance": 0.5,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShirts12",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W1)"
        }),
        new EnemyTableBase(203, <EnemyTableModel>{
            "monster": "ChestD1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(204, <EnemyTableModel>{
            "monster": "ChestA2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW2",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA2",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Fish1",
                    "chance": 0.6,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Fish2",
                    "chance": 0.4,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug1",
                    "chance": 0.6,
                    "quantity": 65,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gold",
                    "chance": 0.6,
                    "quantity": 75,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key2",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldBar",
                    "chance": 0.2,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W2)"
        }),
        new EnemyTableBase(205, <EnemyTableModel>{
            "monster": "ChestB2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats18",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW3",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Fish3",
                    "chance": 0.4,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug3",
                    "chance": 0.4,
                    "quantity": 125,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key2",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG2",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Plat",
                    "chance": 0.6,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GoldBar",
                    "chance": 0.35,
                    "quantity": 60,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PalmTree",
                    "chance": 0.5,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable7",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W2)"
        }),
        new EnemyTableBase(206, <EnemyTableModel>{
            "monster": "ChestC2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 10000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG3",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PlatBar",
                    "chance": 0.2,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Dementia",
                    "chance": 0.1,
                    "quantity": 80,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Fish4",
                    "chance": 0.2,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug4",
                    "chance": 0.2,
                    "quantity": 169,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key2",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable8",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W2)"
        }),
        new EnemyTableBase(207, <EnemyTableModel>{
            "monster": "ChestD2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(208, <EnemyTableModel>{
            "monster": "ChestA3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 10000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW3",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SnowA2a",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul1",
                    "chance": 0.6,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Critter1",
                    "chance": 0.6,
                    "quantity": 65,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PlatBar",
                    "chance": 0.35,
                    "quantity": 60,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key3",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PlatBar",
                    "chance": 0.2,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable14",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W3)"
        }),
        new EnemyTableBase(209, <EnemyTableModel>{
            "monster": "ChestB3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 40000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats28",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW3",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA3",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Critter2",
                    "chance": 0.4,
                    "quantity": 350,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug5",
                    "chance": 0.4,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG5",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Dementia",
                    "chance": 0.6,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SaharanFoal",
                    "chance": 0.5,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable15",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W3)"
        }),
        new EnemyTableBase(210, <EnemyTableModel>{
            "monster": "ChestC3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 100000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.45,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DementiaBar",
                    "chance": 0.2,
                    "quantity": 80,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul2",
                    "chance": 0.4,
                    "quantity": 400,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Void",
                    "chance": 0.1,
                    "quantity": 120,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug6",
                    "chance": 0.2,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key3",
                    "chance": 0.18,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG6",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable16",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W3)"
        }),
        new EnemyTableBase(211, <EnemyTableModel>{
            "monster": "ChestD3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(212, <EnemyTableModel>{
            "monster": "ChestA4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 800000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW4",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GalaxyA2b",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul3",
                    "chance": 0.6,
                    "quantity": 250,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Critter6",
                    "chance": 0.6,
                    "quantity": 200,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "VoidBar",
                    "chance": 0.35,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable19",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W4)"
        }),
        new EnemyTableBase(213, <EnemyTableModel>{
            "monster": "ChestB4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 1500000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA4",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Critter8",
                    "chance": 0.4,
                    "quantity": 600,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug7",
                    "chance": 0.4,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key4",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG7",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Lustre",
                    "chance": 0.6,
                    "quantity": 1000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "AlienTree",
                    "chance": 0.5,
                    "quantity": 750,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable20",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W4)"
        }),
        new EnemyTableBase(214, <EnemyTableModel>{
            "monster": "ChestC4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 4000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.45,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "LustreBar",
                    "chance": 0.05,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Starfire",
                    "chance": 0.03,
                    "quantity": 2000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug8",
                    "chance": 0.02,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Key4",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG7",
                    "chance": 0.025,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable21",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W4)"
        }),
        new EnemyTableBase(215, <EnemyTableModel>{
            "monster": "ChestD4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(216, <EnemyTableModel>{
            "monster": "ChestA5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW5",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "LavaA1b",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG9",
                    "chance": 0.25,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul4",
                    "chance": 0.6,
                    "quantity": 450,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable25",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W5)"
        }),
        new EnemyTableBase(217, <EnemyTableModel>{
            "monster": "ChestB5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW5",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA5",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug9",
                    "chance": 0.4,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 9,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG2",
                    "chance": 0.25,
                    "quantity": 40,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Starfire",
                    "chance": 0.6,
                    "quantity": 5000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Tree9",
                    "chance": 0.5,
                    "quantity": 2500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable26",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W5)"
        }),
        new EnemyTableBase(218, <EnemyTableModel>{
            "monster": "ChestC5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.45,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DreadloBar",
                    "chance": 0.05,
                    "quantity": 300,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Dreadlo",
                    "chance": 0.03,
                    "quantity": 3000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug10",
                    "chance": 0.02,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 12,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG6",
                    "chance": 0.25,
                    "quantity": 100,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG2",
                    "chance": 0.25,
                    "quantity": 40,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable27",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W5)"
        }),
        new EnemyTableBase(219, <EnemyTableModel>{
            "monster": "ChestD5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(220, <EnemyTableModel>{
            "monster": "ChestA6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW8",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SpiA2b",
                    "chance": 0.1,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA7",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG11",
                    "chance": 0.25,
                    "quantity": 60,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul5",
                    "chance": 0.6,
                    "quantity": 1450,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul6",
                    "chance": 0.6,
                    "quantity": 1450,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable29",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bronze Chest(W6)"
        }),
        new EnemyTableBase(221, <EnemyTableModel>{
            "monster": "ChestB6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.23,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW8",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA7",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug12",
                    "chance": 0.4,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 30,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG2",
                    "chance": 0.25,
                    "quantity": 200,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Tree12",
                    "chance": 0.5,
                    "quantity": 12500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable29",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Silver Chest(W6)"
        }),
        new EnemyTableBase(222, <EnemyTableModel>{
            "monster": "ChestC6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 8000000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.45,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GodshardBar",
                    "chance": 0.05,
                    "quantity": 1000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Godshard",
                    "chance": 0.03,
                    "quantity": 30000,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Bug13",
                    "chance": 0.02,
                    "quantity": 1500,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.99,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG1",
                    "chance": 0.25,
                    "quantity": 320,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG2",
                    "chance": 0.25,
                    "quantity": 150,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable29",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Chest(W6)"
        }),
        new EnemyTableBase(223, <EnemyTableModel>{
            "monster": "ChestD6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 1,
                    "quantity": 5000,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                }
            ],
            "displayName": "Legendary Chest"
        }),
        new EnemyTableBase(224, <EnemyTableModel>{
            "monster": "GiantMobzz69",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable13",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(225, <EnemyTableModel>{
            "monster": "ghost",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY0",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest30",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent1",
                    "chance": 0.3,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent2",
                    "chance": 0.3,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent3",
                    "chance": 0.3,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent4",
                    "chance": 0.3,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Ghost"
        }),
        new EnemyTableBase(226, <EnemyTableModel>{
            "monster": "xmasEvent",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY0",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest30",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent1",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent2",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent3",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent4",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Giftmas Blobulyte"
        }),
        new EnemyTableBase(227, <EnemyTableModel>{
            "monster": "xmasEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY0",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest30",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent1",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent2",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent3",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent4",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Meaning of Giftmas"
        }),
        new EnemyTableBase(228, <EnemyTableModel>{
            "monster": "xmasEvent3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY0",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest30",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent1",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent2",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent3",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent4",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Golden Giftmas Box"
        }),
        new EnemyTableBase(229, <EnemyTableModel>{
            "monster": "xmasEvent4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY21",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag11",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag14",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats125",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats126",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats42",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats88",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats85",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats111",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Big Ol Giftmas Box"
        }),
        new EnemyTableBase(230, <EnemyTableModel>{
            "monster": "slimeR",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY3",
                    "chance": 0.085,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent5",
                    "chance": 0.25,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent6",
                    "chance": 0.25,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent7",
                    "chance": 0.25,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent8",
                    "chance": 0.25,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Valenslime"
        }),
        new EnemyTableBase(231, <EnemyTableModel>{
            "monster": "loveEvent",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY3",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest40",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent5",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent6",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent7",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodEvent8",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Loveulyte"
        }),
        new EnemyTableBase(232, <EnemyTableModel>{
            "monster": "loveEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY3",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats51",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats128",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats129",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats47",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats48",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Chocco Box"
        }),
        new EnemyTableBase(233, <EnemyTableModel>{
            "monster": "loveEvent3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY3",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape8",
                    "chance": 0.001429,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape9",
                    "chance": 0.001429,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentCape10",
                    "chance": 0.001429,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Giant Rose"
        }),
        new EnemyTableBase(234, <EnemyTableModel>{
            "monster": "sheepB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY6",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy1",
                    "chance": 0.6,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy2",
                    "chance": 0.15,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy4",
                    "chance": 0.01,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneTe",
                    "chance": 0.07,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAe",
                    "chance": 0.08,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWe",
                    "chance": 0.04,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Floofie"
        }),
        new EnemyTableBase(235, <EnemyTableModel>{
            "monster": "snakeY",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY7",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy1",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy2",
                    "chance": 0.05,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneTe",
                    "chance": 0.04,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAe",
                    "chance": 0.05,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWe",
                    "chance": 0.02,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Shell Snake"
        }),
        new EnemyTableBase(236, <EnemyTableModel>{
            "monster": "EasterEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY6",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest42",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneTe",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAe",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWe",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Egggulyte"
        }),
        new EnemyTableBase(237, <EnemyTableModel>{
            "monster": "EasterEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY6",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest42",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest44",
                    "chance": 0.13,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneTe",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAe",
                    "chance": 0.25,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWe",
                    "chance": 0.25,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Egg Capsule"
        }),
        new EnemyTableBase(238, <EnemyTableModel>{
            "monster": "crabcakeB",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY10",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1eb",
                    "chance": 0.012,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAeB",
                    "chance": 0.02,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWeb",
                    "chance": 0.01,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Mr Blueberry"
        }),
        new EnemyTableBase(239, <EnemyTableModel>{
            "monster": "shovelY",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY13",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1eb",
                    "chance": 0.012,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneAeB",
                    "chance": 0.02,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneWeb",
                    "chance": 0.01,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Plasti Doug"
        }),
        new EnemyTableBase(240, <EnemyTableModel>{
            "monster": "SummerEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY11",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest49",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest50",
                    "chance": 0.13,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Coastiolyte"
        }),
        new EnemyTableBase(241, <EnemyTableModel>{
            "monster": "SummerEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats139",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats63",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats46",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats120",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats110",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag8",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats121",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Summer Spirit"
        }),
        new EnemyTableBase(242, <EnemyTableModel>{
            "monster": "springEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Quest71",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "CardPack6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bubbulyte"
        }),
        new EnemyTableBase(243, <EnemyTableModel>{
            "monster": "springEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy1",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats38",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats32",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats56",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ClassSwap",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetBox",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetCompletedS",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Spring Splendor"
        }),
        new EnemyTableBase(244, <EnemyTableModel>{
            "monster": "fallEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy8",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats85",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats86",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats87",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats88",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats31",
                    "chance": 0.0007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats32",
                    "chance": 0.0007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Halloween Pumpkin"
        }),
        new EnemyTableBase(245, <EnemyTableModel>{
            "monster": "anni4Event1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats108",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats116",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats115",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats24",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats117",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats47",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "IdleOn 4th Anniversary"
        }),
        new EnemyTableBase(246, <EnemyTableModel>{
            "monster": "cropfallEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Gfoodcoupon",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats141",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats117",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag12",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats46",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats73",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bort The Cornhusk"
        }),
        new EnemyTableBase(247, <EnemyTableModel>{
            "monster": "luckEvent1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats50",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats96",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats130",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats131",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats87",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Luckulyte"
        }),
        new EnemyTableBase(248, <EnemyTableModel>{
            "monster": "luckEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag33",
                    "chance": 0.01804,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag34",
                    "chance": 0.0336,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest89",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "GfoodcouponS",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Potluck"
        }),
        new EnemyTableBase(249, <EnemyTableModel>{
            "monster": "anni5Event1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats135",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats133",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats134",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats117",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats115",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats109",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats80",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "IdleOn 5th Anniversary"
        }),
        new EnemyTableBase(250, <EnemyTableModel>{
            "monster": "fallEvent2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY2",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 0.2,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats145",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats146",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats85",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats87",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats88",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats86",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats36",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Halloween Grave"
        }),
        new EnemyTableBase(251, <EnemyTableModel>{
            "monster": "xmasEvent5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0.5,
                    "quantity": 69,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsY21",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag11",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentNametag14",
                    "chance": 0.0005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats153",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats111",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats124",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats125",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats126",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Giftmas Snowman Friend"
        }),
        new EnemyTableBase(252, <EnemyTableModel>{
            "monster": "Copper",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC1",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.0065,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Copper"
        }),
        new EnemyTableBase(253, <EnemyTableModel>{
            "monster": "Iron",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC2",
                    "chance": 0.00013,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Iron"
        }),
        new EnemyTableBase(254, <EnemyTableModel>{
            "monster": "Gold",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC3",
                    "chance": 0.00011,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.005,
                    "quantity": 48,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.0075,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Gold"
        }),
        new EnemyTableBase(255, <EnemyTableModel>{
            "monster": "Plat",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD2",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.0077,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Plat"
        }),
        new EnemyTableBase(256, <EnemyTableModel>{
            "monster": "Dementia",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD1",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.0082,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dementia"
        }),
        new EnemyTableBase(257, <EnemyTableModel>{
            "monster": "Void",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD3",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.009,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Void"
        }),
        new EnemyTableBase(258, <EnemyTableModel>{
            "monster": "Lustre",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD4",
                    "chance": 6e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.0095,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Lustre"
        }),
        new EnemyTableBase(259, <EnemyTableModel>{
            "monster": "Starfire",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF16",
                    "chance": 3e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.011,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Starfire"
        }),
        new EnemyTableBase(260, <EnemyTableModel>{
            "monster": "Dreadlo",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF29",
                    "chance": 3e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.013,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dreadlo"
        }),
        new EnemyTableBase(261, <EnemyTableModel>{
            "monster": "Marble",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF29",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.014,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Marble"
        }),
        new EnemyTableBase(262, <EnemyTableModel>{
            "monster": "Godshard",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF39",
                    "chance": 2e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Godshard"
        }),
        new EnemyTableBase(263, <EnemyTableModel>{
            "monster": "Prehistrium",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF44",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Prehistrium"
        }),
        new EnemyTableBase(264, <EnemyTableModel>{
            "monster": "Ore1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK1",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sparkie"
        }),
        new EnemyTableBase(265, <EnemyTableModel>{
            "monster": "Ore2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK2",
                    "chance": 6e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Flintil"
        }),
        new EnemyTableBase(266, <EnemyTableModel>{
            "monster": "Ore3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK3",
                    "chance": 4e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Lunarite"
        }),
        new EnemyTableBase(267, <EnemyTableModel>{
            "monster": "Ore4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK4",
                    "chance": 2e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Celestium"
        }),
        new EnemyTableBase(268, <EnemyTableModel>{
            "monster": "Ore5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK5",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Faberge"
        }),
        new EnemyTableBase(269, <EnemyTableModel>{
            "monster": "Ore6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK6",
                    "chance": 5e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Vampirium"
        }),
        new EnemyTableBase(270, <EnemyTableModel>{
            "monster": "Ore7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK7",
                    "chance": 2e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Glausse"
        }),
        new EnemyTableBase(271, <EnemyTableModel>{
            "monster": "Ore8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK8",
                    "chance": 8e-10,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Evermere"
        }),
        new EnemyTableBase(272, <EnemyTableModel>{
            "monster": "Ore9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK9",
                    "chance": 5e-10,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Molt"
        }),
        new EnemyTableBase(273, <EnemyTableModel>{
            "monster": "Ore10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK10",
                    "chance": 1e-10,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bauble"
        }),
        new EnemyTableBase(274, <EnemyTableModel>{
            "monster": "Ore11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK11",
                    "chance": 2e-11,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Gemerald"
        }),
        new EnemyTableBase(275, <EnemyTableModel>{
            "monster": "Ore12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK12",
                    "chance": 1e-11,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Topazium"
        }),
        new EnemyTableBase(276, <EnemyTableModel>{
            "monster": "Ore13",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK13",
                    "chance": 7e-12,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Quartz"
        }),
        new EnemyTableBase(277, <EnemyTableModel>{
            "monster": "Ore14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsK14",
                    "chance": 3e-12,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Behemoure"
        }),
        new EnemyTableBase(278, <EnemyTableModel>{
            "monster": "Motherlode",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF39",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 1e-08,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Motherlode"
        }),
        new EnemyTableBase(279, <EnemyTableModel>{
            "monster": "Bug14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF39",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 1e-08,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Fractalfly"
        }),
        new EnemyTableBase(280, <EnemyTableModel>{
            "monster": "MotherlodeTREE",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF39",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 1e-08,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Evertree"
        }),
        new EnemyTableBase(281, <EnemyTableModel>{
            "monster": "MotherlodeFISH",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF39",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 1e-08,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Trench Fish"
        }),
        new EnemyTableBase(282, <EnemyTableModel>{
            "monster": "OakTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC4",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Oak Tree"
        }),
        new EnemyTableBase(283, <EnemyTableModel>{
            "monster": "BirchTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC5",
                    "chance": 0.00029,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.0085,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Birch Tree"
        }),
        new EnemyTableBase(284, <EnemyTableModel>{
            "monster": "JungleTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC6",
                    "chance": 0.00021,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.009,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Jungle Tree"
        }),
        new EnemyTableBase(285, <EnemyTableModel>{
            "monster": "ForestTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC7",
                    "chance": 0.00017,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.0095,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Forest Tree"
        }),
        new EnemyTableBase(286, <EnemyTableModel>{
            "monster": "StumpTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD6",
                    "chance": 0.00013,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.0102,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Stump Tree"
        }),
        new EnemyTableBase(287, <EnemyTableModel>{
            "monster": "ToiletTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD5",
                    "chance": 0.00012,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable5",
                    "chance": 0.0106,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Toilet Tree"
        }),
        new EnemyTableBase(288, <EnemyTableModel>{
            "monster": "PalmTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD7",
                    "chance": 0.00011,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable11",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Palm Tree"
        }),
        new EnemyTableBase(289, <EnemyTableModel>{
            "monster": "SaharanFoal",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD8",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable17",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Saharan Foal"
        }),
        new EnemyTableBase(290, <EnemyTableModel>{
            "monster": "Tree7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF2",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable17",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Wispy Tree"
        }),
        new EnemyTableBase(291, <EnemyTableModel>{
            "monster": "AlienTree",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF13",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable22",
                    "chance": 0.00815,
                    "quantity": 2,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Alien Tree"
        }),
        new EnemyTableBase(292, <EnemyTableModel>{
            "monster": "Tree8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF12",
                    "chance": 4e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable22",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Cubed Tree"
        }),
        new EnemyTableBase(293, <EnemyTableModel>{
            "monster": "Tree9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF24",
                    "chance": 1e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Leaf5",
                    "chance": 0.0049,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Maple Tree"
        }),
        new EnemyTableBase(294, <EnemyTableModel>{
            "monster": "Tree10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF25",
                    "chance": 5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable28",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dandelioli Tree"
        }),
        new EnemyTableBase(295, <EnemyTableModel>{
            "monster": "Tree11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF25",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable28",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Equinox Willow"
        }),
        new EnemyTableBase(296, <EnemyTableModel>{
            "monster": "Tree12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF34",
                    "chance": 4e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable33",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bamboo"
        }),
        new EnemyTableBase(297, <EnemyTableModel>{
            "monster": "Tree13",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF35",
                    "chance": 4e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable33",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Effervescent Eucalyptus"
        }),
        new EnemyTableBase(298, <EnemyTableModel>{
            "monster": "Tree14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF40",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable33",
                    "chance": 0.0089,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Ancient Seaweed"
        }),
        new EnemyTableBase(299, <EnemyTableModel>{
            "monster": "BirchTree2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(300, <EnemyTableModel>{
            "monster": "BirchTree3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0.015,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(301, <EnemyTableModel>{
            "monster": "FishSmall",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Small Fish"
        }),
        new EnemyTableBase(302, <EnemyTableModel>{
            "monster": "FishMed",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Medium Fish"
        }),
        new EnemyTableBase(303, <EnemyTableModel>{
            "monster": "FishBig",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Large Fish"
        }),
        new EnemyTableBase(304, <EnemyTableModel>{
            "monster": "FishEquinox",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Equinox Fish"
        }),
        new EnemyTableBase(305, <EnemyTableModel>{
            "monster": "Fish1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Goldfish"
        }),
        new EnemyTableBase(306, <EnemyTableModel>{
            "monster": "Fish2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Hermit Can"
        }),
        new EnemyTableBase(307, <EnemyTableModel>{
            "monster": "Fish3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Jellyfish"
        }),
        new EnemyTableBase(308, <EnemyTableModel>{
            "monster": "Fish4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bloach"
        }),
        new EnemyTableBase(309, <EnemyTableModel>{
            "monster": "Fish5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Skelefish"
        }),
        new EnemyTableBase(310, <EnemyTableModel>{
            "monster": "Fish6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Shark"
        }),
        new EnemyTableBase(311, <EnemyTableModel>{
            "monster": "Fish7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Manta Ray"
        }),
        new EnemyTableBase(312, <EnemyTableModel>{
            "monster": "Fish8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Kraken"
        }),
        new EnemyTableBase(313, <EnemyTableModel>{
            "monster": "Fish9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Icefish"
        }),
        new EnemyTableBase(314, <EnemyTableModel>{
            "monster": "Fish10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Shellfish"
        }),
        new EnemyTableBase(315, <EnemyTableModel>{
            "monster": "Fish11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Jumbo Shrimp"
        }),
        new EnemyTableBase(316, <EnemyTableModel>{
            "monster": "Fish12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Caulifish"
        }),
        new EnemyTableBase(317, <EnemyTableModel>{
            "monster": "Fish13",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Equinox Fish"
        }),
        new EnemyTableBase(318, <EnemyTableModel>{
            "monster": "Fish14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "DropTable9",
                    "chance": 0.012,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Trench Fish"
        }),
        new EnemyTableBase(319, <EnemyTableModel>{
            "monster": "BugNest1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Fly Nest"
        }),
        new EnemyTableBase(320, <EnemyTableModel>{
            "monster": "BugNest2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Butterfly Bar"
        }),
        new EnemyTableBase(321, <EnemyTableModel>{
            "monster": "BugNest3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Sentient Bowl"
        }),
        new EnemyTableBase(322, <EnemyTableModel>{
            "monster": "BugNest4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Grocery Bag"
        }),
        new EnemyTableBase(323, <EnemyTableModel>{
            "monster": "BugNest5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Snowden"
        }),
        new EnemyTableBase(324, <EnemyTableModel>{
            "monster": "BugNest6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Icicle Nest"
        }),
        new EnemyTableBase(325, <EnemyTableModel>{
            "monster": "BugNest7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bee Hive"
        }),
        new EnemyTableBase(326, <EnemyTableModel>{
            "monster": "BugNest8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Fairy Hovel"
        }),
        new EnemyTableBase(327, <EnemyTableModel>{
            "monster": "BugNest9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Scarab Nest"
        }),
        new EnemyTableBase(328, <EnemyTableModel>{
            "monster": "BugNest10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Mote Hovel"
        }),
        new EnemyTableBase(329, <EnemyTableModel>{
            "monster": "BugNest11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Equinox Nest"
        }),
        new EnemyTableBase(330, <EnemyTableModel>{
            "monster": "BugNest12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Ladybug Nest"
        }),
        new EnemyTableBase(331, <EnemyTableModel>{
            "monster": "BugNest13",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Firefly Nest"
        }),
        new EnemyTableBase(332, <EnemyTableModel>{
            "monster": "BugNest14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Fractal Nest"
        }),
        new EnemyTableBase(333, <EnemyTableModel>{
            "monster": "BugNest15",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Grasslands2",
                    "chance": 0,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Litter Nest"
        }),
        new EnemyTableBase(334, <EnemyTableModel>{
            "monster": "Bug1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC11",
                    "chance": 0.00042,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable12",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Flies"
        }),
        new EnemyTableBase(335, <EnemyTableModel>{
            "monster": "Bug2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC12",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes2",
                    "chance": 0.005,
                    "quantity": 67,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "ButterBar",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "DropTable12",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Butterflies"
        }),
        new EnemyTableBase(336, <EnemyTableModel>{
            "monster": "Bug3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0.00028,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable12",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Sentient Cereal"
        }),
        new EnemyTableBase(337, <EnemyTableModel>{
            "monster": "Bug4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable12",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Fruitflies"
        }),
        new EnemyTableBase(338, <EnemyTableModel>{
            "monster": "Bug5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF8",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable18",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Mosquisnow"
        }),
        new EnemyTableBase(339, <EnemyTableModel>{
            "monster": "Bug6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF9",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable18",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Flycicle"
        }),
        new EnemyTableBase(340, <EnemyTableModel>{
            "monster": "Bug7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF14",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Bumble Bee"
        }),
        new EnemyTableBase(341, <EnemyTableModel>{
            "monster": "Bug8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF15",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Fairy"
        }),
        new EnemyTableBase(342, <EnemyTableModel>{
            "monster": "Bug9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF26",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Scarab"
        }),
        new EnemyTableBase(343, <EnemyTableModel>{
            "monster": "Bug10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF27",
                    "chance": 2e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dust Mote"
        }),
        new EnemyTableBase(344, <EnemyTableModel>{
            "monster": "Bug11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF27",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Dream Particulate"
        }),
        new EnemyTableBase(345, <EnemyTableModel>{
            "monster": "Bug12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF37",
                    "chance": 5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Ladybug"
        }),
        new EnemyTableBase(346, <EnemyTableModel>{
            "monster": "Bug13",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF38",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Firefly"
        }),
        new EnemyTableBase(347, <EnemyTableModel>{
            "monster": "Bug15",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF46",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Litterbug"
        }),
        new EnemyTableBase(348, <EnemyTableModel>{
            "monster": "SoulCard1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC11",
                    "chance": 0.00022,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Forest Soul"
        }),
        new EnemyTableBase(349, <EnemyTableModel>{
            "monster": "SoulCard2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC12",
                    "chance": 0.00018,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Dune Soul"
        }),
        new EnemyTableBase(350, <EnemyTableModel>{
            "monster": "SoulCard3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0.00016,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Rooted Soul"
        }),
        new EnemyTableBase(351, <EnemyTableModel>{
            "monster": "SoulCard4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Frigid Soul"
        }),
        new EnemyTableBase(352, <EnemyTableModel>{
            "monster": "SoulCard5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Squishy Soul"
        }),
        new EnemyTableBase(353, <EnemyTableModel>{
            "monster": "SoulCard6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Oozie Soul"
        }),
        new EnemyTableBase(354, <EnemyTableModel>{
            "monster": "SoulCard7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul7",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul7",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul7",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul7",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Breezy Soul"
        }),
        new EnemyTableBase(355, <EnemyTableModel>{
            "monster": "SoulCard8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Soul8",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul8",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul8",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Soul8",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Deepsea Soul"
        }),
        new EnemyTableBase(356, <EnemyTableModel>{
            "monster": "CritterCard1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC11",
                    "chance": 0.00022,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Froge"
        }),
        new EnemyTableBase(357, <EnemyTableModel>{
            "monster": "CritterCard2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsC12",
                    "chance": 0.00018,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter2",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Crabbo"
        }),
        new EnemyTableBase(358, <EnemyTableModel>{
            "monster": "CritterCard3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0.00016,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter3",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Scorpie"
        }),
        new EnemyTableBase(359, <EnemyTableModel>{
            "monster": "CritterCard4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter4",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Mousey"
        }),
        new EnemyTableBase(360, <EnemyTableModel>{
            "monster": "CritterCard5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter5",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Owlio"
        }),
        new EnemyTableBase(361, <EnemyTableModel>{
            "monster": "CritterCard6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter6",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Pingy"
        }),
        new EnemyTableBase(362, <EnemyTableModel>{
            "monster": "CritterCard7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter7",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Bunny"
        }),
        new EnemyTableBase(363, <EnemyTableModel>{
            "monster": "CritterCard8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter8",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Dung Beat"
        }),
        new EnemyTableBase(364, <EnemyTableModel>{
            "monster": "CritterCard9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD9",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter9",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Honker"
        }),
        new EnemyTableBase(365, <EnemyTableModel>{
            "monster": "CritterCard10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter10",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Blobfish"
        }),
        new EnemyTableBase(366, <EnemyTableModel>{
            "monster": "CritterCard11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0.00014,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Critter11",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Tuttle"
        }),
        new EnemyTableBase(367, <EnemyTableModel>{
            "monster": "Spelunking0",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF41",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Fearful Tunnel"
        }),
        new EnemyTableBase(368, <EnemyTableModel>{
            "monster": "Spelunking1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF42",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Decaying Crevasse"
        }),
        new EnemyTableBase(369, <EnemyTableModel>{
            "monster": "Spelunking2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF43",
                    "chance": 3e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Buried Church"
        }),
        new EnemyTableBase(370, <EnemyTableModel>{
            "monster": "Spelunking3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF48",
                    "chance": 5e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "One Way Opening"
        }),
        new EnemyTableBase(371, <EnemyTableModel>{
            "monster": "Spelunking4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF49",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Plunder Cranny"
        }),
        new EnemyTableBase(372, <EnemyTableModel>{
            "monster": "Spelunking5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF50",
                    "chance": 3e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Kelp Forest"
        }),
        new EnemyTableBase(373, <EnemyTableModel>{
            "monster": "Spelunking6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsF51",
                    "chance": 2e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "DropTable4",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": "Burned Tunnel"
        }),
        new EnemyTableBase(374, <EnemyTableModel>{
            "monster": "SpelunkingCard0",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking0",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Fearful Tunnel"
        }),
        new EnemyTableBase(375, <EnemyTableModel>{
            "monster": "SpelunkingCard1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking1",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Decaying Crevasse"
        }),
        new EnemyTableBase(376, <EnemyTableModel>{
            "monster": "SpelunkingCard2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking2",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Buried Church"
        }),
        new EnemyTableBase(377, <EnemyTableModel>{
            "monster": "SpelunkingCard3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking3",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "One Way Opening"
        }),
        new EnemyTableBase(378, <EnemyTableModel>{
            "monster": "SpelunkingCard4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking4",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Plunder Cranny"
        }),
        new EnemyTableBase(379, <EnemyTableModel>{
            "monster": "SpelunkingCard5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking5",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Kelp Forest"
        }),
        new EnemyTableBase(380, <EnemyTableModel>{
            "monster": "SpelunkingCard6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 0,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "CardsD10",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "Spelunking6",
                    "chance": 1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ],
            "displayName": "Burned Tunnel"
        })    
]
}
