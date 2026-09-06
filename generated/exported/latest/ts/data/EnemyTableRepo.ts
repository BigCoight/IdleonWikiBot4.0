import { DropKindEnum } from '../enum/dropKindEnum';
import { DropModel } from '../model/dropModel';
import { EnemyTableModel } from '../model/enemyTableModel';
import { GameText } from '../model/gameText';

export class EnemyTableBase { constructor(public index: number, public data: EnemyTableModel) { } }



export const initEnemyTableRepo = () => {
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
            "displayName": new GameText("Poisonic_Frog")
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
            "displayName": new GameText("Frog_Nest")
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
            "displayName": new GameText("Globohopper")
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
            "displayName": new GameText("King_Frog")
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
            "displayName": new GameText("Lava_Slimer")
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
            "displayName": new GameText("Chromatium_Frog")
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
            "displayName": new GameText("Eldritch_Croaker")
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
            "displayName": new GameText("Grandfrogger")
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
            "displayName": new GameText("Rotting_Grandfrogger")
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
            "displayName": new GameText("Forlorn_Grandfrogger")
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
            "displayName": new GameText("Vengeful_Grandfrogger")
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
            "displayName": new GameText("Fallen_Meteor")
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
            "displayName": new GameText("Grumblo")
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
            "displayName": new GameText("Cactopunk")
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
            "displayName": new GameText("Target")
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
            "displayName": new GameText("Lazlo")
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
            "displayName": new GameText("Beefie")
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
            "displayName": new GameText("Crescent_Spud")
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
            "displayName": new GameText("Snakenhotep")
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
            "displayName": new GameText("Enraged_Snakenhotep")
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
            "displayName": new GameText("Inevitable_Snakenhotep")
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
            "displayName": new GameText("Ice_Guard")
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
            "displayName": new GameText("Glaciaxus")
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
            "displayName": new GameText("Golden_Glaciaxus")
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
            "displayName": new GameText("Caustic_Glaciaxus")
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
            "displayName": new GameText("Fire_Forge")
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
            "displayName": new GameText("Cinder_Forge")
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
            "displayName": new GameText("Bandit_Bob")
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
            "displayName": new GameText("Verminous")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Crystal_Carrot")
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
            "displayName": new GameText("Crystal_Crabal")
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
            "displayName": new GameText("Crystal_Cattle")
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
            "displayName": new GameText("Crystal_Custard")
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
            "displayName": new GameText("Crystal_Capybara")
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
            "displayName": new GameText("Crystal_Candalight")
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
            "displayName": new GameText("Crystal_Cuttlefish")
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
            "displayName": new GameText("Green_Mushroom")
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
            "displayName": new GameText("Red_Mushroom")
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
            "displayName": new GameText("Wood_Mushroom")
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
            "displayName": new GameText("Frog")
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
            "displayName": new GameText("Bored_Bean")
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
            "displayName": new GameText("Slime")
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
            "displayName": new GameText("Baby_Boa")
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
            "displayName": new GameText("Carrotman")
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
            "displayName": new GameText("Glublin")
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
            "displayName": new GameText("Wode_Board")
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
            "displayName": new GameText("Gigafrog")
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
            "displayName": new GameText("Walking_Stick")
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
            "displayName": new GameText("Nutto")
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
            "displayName": new GameText("Poop")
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
            "displayName": new GameText("Rat")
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
            "displayName": new GameText("Boop")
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
            "displayName": new GameText("Baba_Yaga")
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
            "displayName": new GameText("Dr_Defecaus")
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
            "displayName": new GameText("Glunko_The_Massive")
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
                }
            ],
            "displayName": new GameText("Amarok")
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
                }
            ],
            "displayName": new GameText("Chaotic_Amarok")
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
                }
            ],
            "displayName": new GameText("Radiant_Amarok")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Healing_Rune")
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
            "displayName": new GameText("Shielding_Rune")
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
            "displayName": new GameText("Skeleton_Rune")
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
            "displayName": new GameText("Ice_Ball")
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
            "displayName": new GameText("Sandy_Pot")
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
            "displayName": new GameText("Mimic")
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
            "displayName": new GameText("Crabcake")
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
            "displayName": new GameText("Dig_Doug")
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
            "displayName": new GameText("Mafioso")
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
            "displayName": new GameText("Sand_Castle")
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
            "displayName": new GameText("Pincermin")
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
            "displayName": new GameText("Mashed_Potato")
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
            "displayName": new GameText("Tyson")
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
            "displayName": new GameText("Moonmoon")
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
            "displayName": new GameText("Sand_Giant")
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
            "displayName": new GameText("Snelbie")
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
            "displayName": new GameText("Biggie_Hours")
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
            "displayName": new GameText("King_Doot")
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
                }
            ],
            "displayName": new GameText("Efaunt")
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
                }
            ],
            "displayName": new GameText("Chaotic_Efaunt")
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
                }
            ],
            "displayName": new GameText("Gilded_Efaunt")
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
            "displayName": new GameText("Error")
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
            "displayName": new GameText("Sheepie")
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
            "displayName": new GameText("Frost_Flake")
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
            "displayName": new GameText("Sir_Stache")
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
            "displayName": new GameText("Dedotated_Ram")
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
            "displayName": new GameText("Bloque")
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
            "displayName": new GameText("Mamooth")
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
            "displayName": new GameText("Snowman")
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
            "displayName": new GameText("Penguin")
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
            "displayName": new GameText("Thermister")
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
            "displayName": new GameText("Quenchie")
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
            "displayName": new GameText("Cryosnake")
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
            "displayName": new GameText("Bop_Box")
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
            "displayName": new GameText("Neyeptune")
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
            "displayName": new GameText("Xylobone")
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
            "displayName": new GameText("Bloodbone")
        }),
        new EnemyTableBase(109, <EnemyTableModel>{
            "monster": "Boss3A",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Chizoar")
        }),
        new EnemyTableBase(110, <EnemyTableModel>{
            "monster": "Boss3B",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Chaotic_Chizoar")
        }),
        new EnemyTableBase(111, <EnemyTableModel>{
            "monster": "Boss3C",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Blighted_Chizoar")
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
            "displayName": new GameText("Dilapidated_Slush")
        }),
        new EnemyTableBase(113, <EnemyTableModel>{
            "monster": "Boss4A",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Massive_Troll")
        }),
        new EnemyTableBase(114, <EnemyTableModel>{
            "monster": "Boss4B",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Chaotic_Troll")
        }),
        new EnemyTableBase(115, <EnemyTableModel>{
            "monster": "Boss4C",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Blitzkrieg_Troll")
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
            "displayName": new GameText("Mutated_Mush")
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
            "displayName": new GameText("Domeo_Magmus")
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
            "displayName": new GameText("Demented_Spiritlord")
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
            "displayName": new GameText("Purp_Mushroom")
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
            "displayName": new GameText("TV")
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
            "displayName": new GameText("Donut")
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
            "displayName": new GameText("Demon_Genie")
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
            "displayName": new GameText("Soda_Can")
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
            "displayName": new GameText("Flying_Worm")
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
            "displayName": new GameText("Gelatinous_Cuboid")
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
            "displayName": new GameText("Choccie")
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
            "displayName": new GameText("Biggole_Wurm")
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
            "displayName": new GameText("Clammie")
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
            "displayName": new GameText("Octodar")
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
            "displayName": new GameText("Flombeige")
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
            "displayName": new GameText("Stilted_Seeker")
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
            "displayName": new GameText("Suggma")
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
            "displayName": new GameText("Maccie")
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
            "displayName": new GameText("Mister_Brightside")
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
            "displayName": new GameText("Cheese_Nub")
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
            "displayName": new GameText("Stiltmole")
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
            "displayName": new GameText("Molti")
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
            "displayName": new GameText("Purgatory_Stalker")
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
            "displayName": new GameText("Citringe")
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
            "displayName": new GameText("Lampar")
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
            "displayName": new GameText("Fire_Spirit")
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
            "displayName": new GameText("Biggole_Mole")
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
            "displayName": new GameText("Crawler")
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
            "displayName": new GameText("Tremor_Wurm")
        }),
        new EnemyTableBase(145, <EnemyTableModel>{
            "monster": "Boss5A",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Kattlekruk")
        }),
        new EnemyTableBase(146, <EnemyTableModel>{
            "monster": "Boss5B",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Chaotic_Kattlekruk")
        }),
        new EnemyTableBase(147, <EnemyTableModel>{
            "monster": "Boss5C",
            "drops": [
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
                }
            ],
            "displayName": new GameText("Sacrilegious_Kattlekruk")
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
            "displayName": new GameText("The_Rift")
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
            "displayName": new GameText("Rift_Spooker")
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
            "displayName": new GameText("Rift_Slug")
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
            "displayName": new GameText("Rift_Jocund")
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
            "displayName": new GameText("Rift_Hivemind")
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
            "displayName": new GameText("Rift_Stalker")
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
                    "item": "DropTable29",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Sprout_Spirit")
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
                    "item": "DropTable29",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Ricecake")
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
                    "item": "DropTable29",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("River_Spirit")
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
                    "item": "DropTable29",
                    "chance": 0.0034,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Baby_Troll")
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
                    "item": "DropTable29",
                    "chance": 0.0037,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Woodlin_Spirit")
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
                    "item": "DropTable30",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Bamboo_Spirit")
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
                    "item": "DropTable30",
                    "chance": 0.0025,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Lantern_Spirit")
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
                    "item": "DropTable30",
                    "chance": 0.0029,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Mama_Troll")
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
                    "item": "DropTable30",
                    "chance": 0.0031,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Leek_Spirit")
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
                    "item": "DropTable31",
                    "chance": 0.0033,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Ceramic_Spirit")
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
            "displayName": new GameText("Skydoggie_Spirit")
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
                    "item": "DropTable32",
                    "chance": 0.0028,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Royal_Egg")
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
                    "item": "DropTable32",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Minichief_Spirit")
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
                    "item": "DropTable32",
                    "chance": 0.0035,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ],
            "displayName": new GameText("Samurai_Guardian")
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
            "displayName": new GameText("Spirit_Reindeer")
        }),
        new EnemyTableBase(169, <EnemyTableModel>{
            "monster": "Boss6",
            "drops": [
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
                }
            ],
            "displayName": undefined
        }),
        new EnemyTableBase(170, <EnemyTableModel>{
            "monster": "Boss6A",
            "drops": [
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
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ23",
                    "chance": 0.001,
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
                }
            ],
            "displayName": new GameText("Emperor")
        }),
        new EnemyTableBase(171, <EnemyTableModel>{
            "monster": "Boss6B",
            "drops": [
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
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ23",
                    "chance": 0.001,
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
                }
            ],
            "displayName": new GameText("Chaotic_Emperor")
        }),
        new EnemyTableBase(172, <EnemyTableModel>{
            "monster": "Boss6C",
            "drops": [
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
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Card,
                    "questLink": undefined
                },
                {
                    "item": "CardsZ23",
                    "chance": 0.001,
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
                }
            ],
            "displayName": new GameText("Sovereign_Emperor")
        }),
        new EnemyTableBase(173, <EnemyTableModel>{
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
            "displayName": new GameText("Demon_Hound")
        }),
        new EnemyTableBase(174, <EnemyTableModel>{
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
            "displayName": new GameText("Gloomie_Mushroom")
        }),
        new EnemyTableBase(175, <EnemyTableModel>{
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
            "displayName": new GameText("Ancient_Golem")
        }),
        new EnemyTableBase(176, <EnemyTableModel>{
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
            "displayName": new GameText("Crystal_Glunko")
        }),
        new EnemyTableBase(177, <EnemyTableModel>{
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
            "displayName": new GameText("Equinox_Broadbass")
        }),
        new EnemyTableBase(178, <EnemyTableModel>{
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
            "displayName": new GameText("Doodlefish")
        }),
        new EnemyTableBase(179, <EnemyTableModel>{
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
            "displayName": new GameText("Eamsy_Earl")
        }),
        new EnemyTableBase(180, <EnemyTableModel>{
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
            "displayName": new GameText("Shellslug")
        }),
        new EnemyTableBase(181, <EnemyTableModel>{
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
            "displayName": new GameText("Balloonfish")
        }),
        new EnemyTableBase(182, <EnemyTableModel>{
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
            "displayName": new GameText("Noble_Clam")
        }),
        new EnemyTableBase(183, <EnemyTableModel>{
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
            "displayName": new GameText("Litterfish")
        }),
        new EnemyTableBase(184, <EnemyTableModel>{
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
            "displayName": new GameText("Pufferblob")
        }),
        new EnemyTableBase(185, <EnemyTableModel>{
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
            "displayName": new GameText("Demonblub")
        }),
        new EnemyTableBase(186, <EnemyTableModel>{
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
            "displayName": new GameText("Spearfish")
        }),
        new EnemyTableBase(187, <EnemyTableModel>{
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
            "displayName": new GameText("Coralcave_Crab")
        }),
        new EnemyTableBase(188, <EnemyTableModel>{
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
            "displayName": new GameText("Coralcave_Guardian")
        }),
        new EnemyTableBase(189, <EnemyTableModel>{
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
            "displayName": new GameText("Trench_Fish")
        }),
        new EnemyTableBase(190, <EnemyTableModel>{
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
            "displayName": new GameText("Boomy_Mine")
        }),
        new EnemyTableBase(191, <EnemyTableModel>{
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
            "displayName": new GameText("Pirate_Underling")
        }),
        new EnemyTableBase(192, <EnemyTableModel>{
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
            "displayName": new GameText("Eggroll")
        }),
        new EnemyTableBase(193, <EnemyTableModel>{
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
            "displayName": new GameText("Jellofish")
        }),
        new EnemyTableBase(194, <EnemyTableModel>{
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
            "displayName": new GameText("Kelpfish")
        }),
        new EnemyTableBase(195, <EnemyTableModel>{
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
            "displayName": new GameText("Mantaray")
        }),
        new EnemyTableBase(196, <EnemyTableModel>{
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
            "displayName": new GameText("Glowfish")
        }),
        new EnemyTableBase(197, <EnemyTableModel>{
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
                    "chance": 2e-09,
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
            "displayName": new GameText("Ancientfish")
        }),
        new EnemyTableBase(198, <EnemyTableModel>{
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
                    "chance": 0.0001,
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
            "displayName": new GameText("Magni_Pufferfin")
        }),
        new EnemyTableBase(199, <EnemyTableModel>{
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
            "displayName": new GameText("Pirate_Deckhand")
        }),
        new EnemyTableBase(200, <EnemyTableModel>{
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
            "displayName": new GameText("Dreadnaught_Captain")
        }),
        new EnemyTableBase(201, <EnemyTableModel>{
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
            "displayName": new GameText("RIP_Tide")
        }),
        new EnemyTableBase(202, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W1)")
        }),
        new EnemyTableBase(203, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W1)")
        }),
        new EnemyTableBase(204, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W1)")
        }),
        new EnemyTableBase(205, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(206, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W2)")
        }),
        new EnemyTableBase(207, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W2)")
        }),
        new EnemyTableBase(208, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W2)")
        }),
        new EnemyTableBase(209, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(210, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W3)")
        }),
        new EnemyTableBase(211, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W3)")
        }),
        new EnemyTableBase(212, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W3)")
        }),
        new EnemyTableBase(213, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(214, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W4)")
        }),
        new EnemyTableBase(215, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W4)")
        }),
        new EnemyTableBase(216, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W4)")
        }),
        new EnemyTableBase(217, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(218, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W5)")
        }),
        new EnemyTableBase(219, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W5)")
        }),
        new EnemyTableBase(220, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W5)")
        }),
        new EnemyTableBase(221, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(222, <EnemyTableModel>{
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
            "displayName": new GameText("Bronze_Chest(W6)")
        }),
        new EnemyTableBase(223, <EnemyTableModel>{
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
            "displayName": new GameText("Silver_Chest(W6)")
        }),
        new EnemyTableBase(224, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Chest(W6)")
        }),
        new EnemyTableBase(225, <EnemyTableModel>{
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
            "displayName": new GameText("Legendary_Chest")
        }),
        new EnemyTableBase(226, <EnemyTableModel>{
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
        new EnemyTableBase(227, <EnemyTableModel>{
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
            "displayName": new GameText("Ghost")
        }),
        new EnemyTableBase(228, <EnemyTableModel>{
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
            "displayName": new GameText("Giftmas_Blobulyte")
        }),
        new EnemyTableBase(229, <EnemyTableModel>{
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
            "displayName": new GameText("Meaning_of_Giftmas")
        }),
        new EnemyTableBase(230, <EnemyTableModel>{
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
            "displayName": new GameText("Golden_Giftmas_Box")
        }),
        new EnemyTableBase(231, <EnemyTableModel>{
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
            "displayName": new GameText("Big_Ol_Giftmas_Box")
        }),
        new EnemyTableBase(232, <EnemyTableModel>{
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
            "displayName": new GameText("Valenslime")
        }),
        new EnemyTableBase(233, <EnemyTableModel>{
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
            "displayName": new GameText("Loveulyte")
        }),
        new EnemyTableBase(234, <EnemyTableModel>{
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
            "displayName": new GameText("Chocco_Box")
        }),
        new EnemyTableBase(235, <EnemyTableModel>{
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
            "displayName": new GameText("Giant_Rose")
        }),
        new EnemyTableBase(236, <EnemyTableModel>{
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
            "displayName": new GameText("Floofie")
        }),
        new EnemyTableBase(237, <EnemyTableModel>{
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
            "displayName": new GameText("Shell_Snake")
        }),
        new EnemyTableBase(238, <EnemyTableModel>{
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
            "displayName": new GameText("Egggulyte")
        }),
        new EnemyTableBase(239, <EnemyTableModel>{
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
            "displayName": new GameText("Egg_Capsule")
        }),
        new EnemyTableBase(240, <EnemyTableModel>{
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
            "displayName": new GameText("Mr_Blueberry")
        }),
        new EnemyTableBase(241, <EnemyTableModel>{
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
            "displayName": new GameText("Plasti_Doug")
        }),
        new EnemyTableBase(242, <EnemyTableModel>{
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
            "displayName": new GameText("Coastiolyte")
        }),
        new EnemyTableBase(243, <EnemyTableModel>{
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
            "displayName": new GameText("Summer_Spirit")
        }),
        new EnemyTableBase(244, <EnemyTableModel>{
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
            "displayName": new GameText("Bubbulyte")
        }),
        new EnemyTableBase(245, <EnemyTableModel>{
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
            "displayName": new GameText("Spring_Splendor")
        }),
        new EnemyTableBase(246, <EnemyTableModel>{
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
            "displayName": new GameText("Falloween_Pumpkin")
        }),
        new EnemyTableBase(247, <EnemyTableModel>{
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
            "displayName": new GameText("IdleOn_4th_Anniversary")
        }),
        new EnemyTableBase(248, <EnemyTableModel>{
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
            "displayName": new GameText("Bort_The_Cornhusk")
        }),
        new EnemyTableBase(249, <EnemyTableModel>{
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
            "displayName": new GameText("Luckulyte")
        }),
        new EnemyTableBase(250, <EnemyTableModel>{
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
            "displayName": new GameText("Potluck")
        }),
        new EnemyTableBase(251, <EnemyTableModel>{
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
            "displayName": new GameText("IdleOn_5th_Anniversary")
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
            "displayName": new GameText("Copper")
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
            "displayName": new GameText("Iron")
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
            "displayName": new GameText("Gold")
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
            "displayName": new GameText("Plat")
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
            "displayName": new GameText("Dementia")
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
            "displayName": new GameText("Void")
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
            "displayName": new GameText("Lustre")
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
            "displayName": new GameText("Starfire")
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
            "displayName": new GameText("Dreadlo")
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
            "displayName": new GameText("Marble")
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
            "displayName": new GameText("Godshard")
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
            "displayName": new GameText("Prehistrium")
        }),
        new EnemyTableBase(264, <EnemyTableModel>{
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
            "displayName": new GameText("Motherlode")
        }),
        new EnemyTableBase(265, <EnemyTableModel>{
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
            "displayName": new GameText("Fractalfly")
        }),
        new EnemyTableBase(266, <EnemyTableModel>{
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
            "displayName": new GameText("Evertree")
        }),
        new EnemyTableBase(267, <EnemyTableModel>{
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
            "displayName": new GameText("Trench_Fish")
        }),
        new EnemyTableBase(268, <EnemyTableModel>{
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
            "displayName": new GameText("Oak_Tree")
        }),
        new EnemyTableBase(269, <EnemyTableModel>{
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
            "displayName": new GameText("Birch_Tree")
        }),
        new EnemyTableBase(270, <EnemyTableModel>{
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
            "displayName": new GameText("Jungle_Tree")
        }),
        new EnemyTableBase(271, <EnemyTableModel>{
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
            "displayName": new GameText("Forest_Tree")
        }),
        new EnemyTableBase(272, <EnemyTableModel>{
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
            "displayName": new GameText("Stump_Tree")
        }),
        new EnemyTableBase(273, <EnemyTableModel>{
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
            "displayName": new GameText("Toilet_Tree")
        }),
        new EnemyTableBase(274, <EnemyTableModel>{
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
            "displayName": new GameText("Palm_Tree")
        }),
        new EnemyTableBase(275, <EnemyTableModel>{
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
            "displayName": new GameText("Saharan_Foal")
        }),
        new EnemyTableBase(276, <EnemyTableModel>{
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
            "displayName": new GameText("Wispy_Tree")
        }),
        new EnemyTableBase(277, <EnemyTableModel>{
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
            "displayName": new GameText("Alien_Tree")
        }),
        new EnemyTableBase(278, <EnemyTableModel>{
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
            "displayName": new GameText("Cubed_Tree")
        }),
        new EnemyTableBase(279, <EnemyTableModel>{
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
            "displayName": new GameText("Maple_Tree")
        }),
        new EnemyTableBase(280, <EnemyTableModel>{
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
            "displayName": new GameText("Dandelioli_Tree")
        }),
        new EnemyTableBase(281, <EnemyTableModel>{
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
            "displayName": new GameText("Equinox_Willow")
        }),
        new EnemyTableBase(282, <EnemyTableModel>{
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
            "displayName": new GameText("Bamboo")
        }),
        new EnemyTableBase(283, <EnemyTableModel>{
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
            "displayName": new GameText("Effervescent_Eucalyptus")
        }),
        new EnemyTableBase(284, <EnemyTableModel>{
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
            "displayName": new GameText("Ancient_Seaweed")
        }),
        new EnemyTableBase(285, <EnemyTableModel>{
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
        new EnemyTableBase(286, <EnemyTableModel>{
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
        new EnemyTableBase(287, <EnemyTableModel>{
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
            "displayName": new GameText("Small_Fish")
        }),
        new EnemyTableBase(288, <EnemyTableModel>{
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
            "displayName": new GameText("Medium_Fish")
        }),
        new EnemyTableBase(289, <EnemyTableModel>{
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
            "displayName": new GameText("Large_Fish")
        }),
        new EnemyTableBase(290, <EnemyTableModel>{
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
            "displayName": new GameText("Equinox_Fish")
        }),
        new EnemyTableBase(291, <EnemyTableModel>{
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
            "displayName": new GameText("Goldfish")
        }),
        new EnemyTableBase(292, <EnemyTableModel>{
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
            "displayName": new GameText("Hermit_Can")
        }),
        new EnemyTableBase(293, <EnemyTableModel>{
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
            "displayName": new GameText("Jellyfish")
        }),
        new EnemyTableBase(294, <EnemyTableModel>{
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
            "displayName": new GameText("Bloach")
        }),
        new EnemyTableBase(295, <EnemyTableModel>{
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
            "displayName": new GameText("Skelefish")
        }),
        new EnemyTableBase(296, <EnemyTableModel>{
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
            "displayName": new GameText("Shark")
        }),
        new EnemyTableBase(297, <EnemyTableModel>{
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
            "displayName": new GameText("Manta_Ray")
        }),
        new EnemyTableBase(298, <EnemyTableModel>{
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
            "displayName": new GameText("Kraken")
        }),
        new EnemyTableBase(299, <EnemyTableModel>{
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
            "displayName": new GameText("Icefish")
        }),
        new EnemyTableBase(300, <EnemyTableModel>{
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
            "displayName": new GameText("Shellfish")
        }),
        new EnemyTableBase(301, <EnemyTableModel>{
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
            "displayName": new GameText("Jumbo_Shrimp")
        }),
        new EnemyTableBase(302, <EnemyTableModel>{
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
            "displayName": new GameText("Caulifish")
        }),
        new EnemyTableBase(303, <EnemyTableModel>{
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
            "displayName": new GameText("Equinox_Fish")
        }),
        new EnemyTableBase(304, <EnemyTableModel>{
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
            "displayName": new GameText("Trench_Fish")
        }),
        new EnemyTableBase(305, <EnemyTableModel>{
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
            "displayName": new GameText("Fly_Nest")
        }),
        new EnemyTableBase(306, <EnemyTableModel>{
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
            "displayName": new GameText("Butterfly_Bar")
        }),
        new EnemyTableBase(307, <EnemyTableModel>{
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
            "displayName": new GameText("Sentient_Bowl")
        }),
        new EnemyTableBase(308, <EnemyTableModel>{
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
            "displayName": new GameText("Grocery_Bag")
        }),
        new EnemyTableBase(309, <EnemyTableModel>{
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
            "displayName": new GameText("Snowden")
        }),
        new EnemyTableBase(310, <EnemyTableModel>{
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
            "displayName": new GameText("Icicle_Nest")
        }),
        new EnemyTableBase(311, <EnemyTableModel>{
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
            "displayName": new GameText("Bee_Hive")
        }),
        new EnemyTableBase(312, <EnemyTableModel>{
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
            "displayName": new GameText("Fairy_Hovel")
        }),
        new EnemyTableBase(313, <EnemyTableModel>{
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
            "displayName": new GameText("Scarab_Nest")
        }),
        new EnemyTableBase(314, <EnemyTableModel>{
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
            "displayName": new GameText("Mote_Hovel")
        }),
        new EnemyTableBase(315, <EnemyTableModel>{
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
            "displayName": new GameText("Equinox_Nest")
        }),
        new EnemyTableBase(316, <EnemyTableModel>{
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
            "displayName": new GameText("Ladybug_Nest")
        }),
        new EnemyTableBase(317, <EnemyTableModel>{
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
            "displayName": new GameText("Firefly_Nest")
        }),
        new EnemyTableBase(318, <EnemyTableModel>{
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
            "displayName": new GameText("Fractal_Nest")
        }),
        new EnemyTableBase(319, <EnemyTableModel>{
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
            "displayName": new GameText("Litter_Nest")
        }),
        new EnemyTableBase(320, <EnemyTableModel>{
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
            "displayName": new GameText("Flies")
        }),
        new EnemyTableBase(321, <EnemyTableModel>{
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
            "displayName": new GameText("Butterflies")
        }),
        new EnemyTableBase(322, <EnemyTableModel>{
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
            "displayName": new GameText("Sentient_Cereal")
        }),
        new EnemyTableBase(323, <EnemyTableModel>{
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
            "displayName": new GameText("Fruitflies")
        }),
        new EnemyTableBase(324, <EnemyTableModel>{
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
            "displayName": new GameText("Mosquisnow")
        }),
        new EnemyTableBase(325, <EnemyTableModel>{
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
            "displayName": new GameText("Flycicle")
        }),
        new EnemyTableBase(326, <EnemyTableModel>{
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
            "displayName": new GameText("Bumble_Bee")
        }),
        new EnemyTableBase(327, <EnemyTableModel>{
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
            "displayName": new GameText("Fairy")
        }),
        new EnemyTableBase(328, <EnemyTableModel>{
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
            "displayName": new GameText("Scarab")
        }),
        new EnemyTableBase(329, <EnemyTableModel>{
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
            "displayName": new GameText("Dust_Mote")
        }),
        new EnemyTableBase(330, <EnemyTableModel>{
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
            "displayName": new GameText("Dream_Particulate")
        }),
        new EnemyTableBase(331, <EnemyTableModel>{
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
            "displayName": new GameText("Ladybug")
        }),
        new EnemyTableBase(332, <EnemyTableModel>{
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
            "displayName": new GameText("Firefly")
        }),
        new EnemyTableBase(333, <EnemyTableModel>{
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
            "displayName": new GameText("Litterbug")
        }),
        new EnemyTableBase(334, <EnemyTableModel>{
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
            "displayName": new GameText("Forest_Soul")
        }),
        new EnemyTableBase(335, <EnemyTableModel>{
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
            "displayName": new GameText("Dune_Soul")
        }),
        new EnemyTableBase(336, <EnemyTableModel>{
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
            "displayName": new GameText("Rooted_Soul")
        }),
        new EnemyTableBase(337, <EnemyTableModel>{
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
            "displayName": new GameText("Frigid_Soul")
        }),
        new EnemyTableBase(338, <EnemyTableModel>{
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
            "displayName": new GameText("Squishy_Soul")
        }),
        new EnemyTableBase(339, <EnemyTableModel>{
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
            "displayName": new GameText("Oozie_Soul")
        }),
        new EnemyTableBase(340, <EnemyTableModel>{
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
            "displayName": new GameText("Breezy_Soul")
        }),
        new EnemyTableBase(341, <EnemyTableModel>{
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
            "displayName": new GameText("Deepsea_Soul")
        }),
        new EnemyTableBase(342, <EnemyTableModel>{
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
            "displayName": new GameText("Froge")
        }),
        new EnemyTableBase(343, <EnemyTableModel>{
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
            "displayName": new GameText("Crabbo")
        }),
        new EnemyTableBase(344, <EnemyTableModel>{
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
            "displayName": new GameText("Scorpie")
        }),
        new EnemyTableBase(345, <EnemyTableModel>{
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
            "displayName": new GameText("Mousey")
        }),
        new EnemyTableBase(346, <EnemyTableModel>{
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
            "displayName": new GameText("Owlio")
        }),
        new EnemyTableBase(347, <EnemyTableModel>{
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
            "displayName": new GameText("Pingy")
        }),
        new EnemyTableBase(348, <EnemyTableModel>{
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
            "displayName": new GameText("Bunny")
        }),
        new EnemyTableBase(349, <EnemyTableModel>{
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
            "displayName": new GameText("Dung_Beat")
        }),
        new EnemyTableBase(350, <EnemyTableModel>{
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
            "displayName": new GameText("Honker")
        }),
        new EnemyTableBase(351, <EnemyTableModel>{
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
            "displayName": new GameText("Blobfish")
        }),
        new EnemyTableBase(352, <EnemyTableModel>{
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
            "displayName": new GameText("Tuttle")
        }),
        new EnemyTableBase(353, <EnemyTableModel>{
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
            "displayName": new GameText("Fearful_Tunnel")
        }),
        new EnemyTableBase(354, <EnemyTableModel>{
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
            "displayName": new GameText("Decaying_Crevasse")
        }),
        new EnemyTableBase(355, <EnemyTableModel>{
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
            "displayName": new GameText("Buried_Church")
        }),
        new EnemyTableBase(356, <EnemyTableModel>{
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
            "displayName": new GameText("One_Way_Opening")
        }),
        new EnemyTableBase(357, <EnemyTableModel>{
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
            "displayName": new GameText("Plunder_Cranny")
        }),
        new EnemyTableBase(358, <EnemyTableModel>{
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
            "displayName": new GameText("Kelp_Forest")
        }),
        new EnemyTableBase(359, <EnemyTableModel>{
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
            "displayName": new GameText("Fearful_Tunnel")
        }),
        new EnemyTableBase(360, <EnemyTableModel>{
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
            "displayName": new GameText("Decaying_Crevasse")
        }),
        new EnemyTableBase(361, <EnemyTableModel>{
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
            "displayName": new GameText("Buried_Church")
        }),
        new EnemyTableBase(362, <EnemyTableModel>{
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
            "displayName": new GameText("One_Way_Opening")
        }),
        new EnemyTableBase(363, <EnemyTableModel>{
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
            "displayName": new GameText("Plunder_Cranny")
        }),
        new EnemyTableBase(364, <EnemyTableModel>{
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
            "displayName": new GameText("Kelp_Forest")
        })    
]
}
