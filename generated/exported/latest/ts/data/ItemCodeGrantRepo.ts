import { ItemCodeGrantModel } from '../model/itemCodeGrantModel';
import { ItemCodeGrantsModel } from '../model/itemCodeGrantsModel';

export class ItemCodeGrantsBase { constructor(public id: string, public data: ItemCodeGrantsModel) { } }



export const initItemCodeGrantRepo = () => {
    return [    
        new ItemCodeGrantsBase("ArcBallOmega", <ItemCodeGrantsModel>{
            "item": "ArcBallOmega",
            "displayName": "Omega Arcade Ball",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Bone0", <ItemCodeGrantsModel>{
            "item": "Bone0",
            "displayName": "Femur",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Bone1", <ItemCodeGrantsModel>{
            "item": "Bone1",
            "displayName": "Ribcage",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Bone2", <ItemCodeGrantsModel>{
            "item": "Bone2",
            "displayName": "Cranium",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Bone3", <ItemCodeGrantsModel>{
            "item": "Bone3",
            "displayName": "Bovinae",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CKsing", <ItemCodeGrantsModel>{
            "item": "CKsing",
            "displayName": "Singularity Spiral",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_713._event_10",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("COIN", <ItemCodeGrantsModel>{
            "item": "COIN",
            "displayName": "Coins",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_38._event_EveryNsecs",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack1", <ItemCodeGrantsModel>{
            "item": "CardPack1",
            "displayName": "Newbie Card Pack",
            "grants": [
                {
                    "reference": "bun_c",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_c",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_c",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_c",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 4,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack3", <ItemCodeGrantsModel>{
            "item": "CardPack3",
            "displayName": "Eternal Card Pack",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack4", <ItemCodeGrantsModel>{
            "item": "CardPack4",
            "displayName": "Dungeon Card Pack",
            "grants": [
                {
                    "reference": "bun_g",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_g",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_g",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_g",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack5", <ItemCodeGrantsModel>{
            "item": "CardPack5",
            "displayName": "Galaxy Card Pack",
            "grants": [
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_j",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_j",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_j",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_j",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack6", <ItemCodeGrantsModel>{
            "item": "CardPack6",
            "displayName": "Smolderin Card Pack",
            "grants": [
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardPack7", <ItemCodeGrantsModel>{
            "item": "CardPack7",
            "displayName": "Spirit Card Pack",
            "grants": [
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsB14", <ItemCodeGrantsModel>{
            "item": "CardsB14",
            "displayName": "Bandit Bob Card",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_45._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 10,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX0", <ItemCodeGrantsModel>{
            "item": "CardsX0",
            "displayName": "Poisonic Frog Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX1", <ItemCodeGrantsModel>{
            "item": "CardsX1",
            "displayName": "Globohopper Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX10", <ItemCodeGrantsModel>{
            "item": "CardsX10",
            "displayName": "Crescent Spud Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX11", <ItemCodeGrantsModel>{
            "item": "CardsX11",
            "displayName": "Snakenhotep Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX12", <ItemCodeGrantsModel>{
            "item": "CardsX12",
            "displayName": "Enraged Snakenhotep Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX13", <ItemCodeGrantsModel>{
            "item": "CardsX13",
            "displayName": "Inevitable Snakenhotep Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX14", <ItemCodeGrantsModel>{
            "item": "CardsX14",
            "displayName": "Lava Slimer Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX15", <ItemCodeGrantsModel>{
            "item": "CardsX15",
            "displayName": "Chromatium Frog Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX16", <ItemCodeGrantsModel>{
            "item": "CardsX16",
            "displayName": "Lazlo Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX17", <ItemCodeGrantsModel>{
            "item": "CardsX17",
            "displayName": "Ice Guard Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX18", <ItemCodeGrantsModel>{
            "item": "CardsX18",
            "displayName": "Glaciaxus Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX19", <ItemCodeGrantsModel>{
            "item": "CardsX19",
            "displayName": "Golden Glaciaxus Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX2", <ItemCodeGrantsModel>{
            "item": "CardsX2",
            "displayName": "King Frog Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX20", <ItemCodeGrantsModel>{
            "item": "CardsX20",
            "displayName": "Caustic Glaciaxus Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX21", <ItemCodeGrantsModel>{
            "item": "CardsX21",
            "displayName": "Vengeful Grandfrogger Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX22", <ItemCodeGrantsModel>{
            "item": "CardsX22",
            "displayName": "Eldritch Croaker Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX3", <ItemCodeGrantsModel>{
            "item": "CardsX3",
            "displayName": "Grandfrogger Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX4", <ItemCodeGrantsModel>{
            "item": "CardsX4",
            "displayName": "Rotting Grandfrogger Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX5", <ItemCodeGrantsModel>{
            "item": "CardsX5",
            "displayName": "Forlorn Grandfrogger Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX6", <ItemCodeGrantsModel>{
            "item": "CardsX6",
            "displayName": "Target Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX7", <ItemCodeGrantsModel>{
            "item": "CardsX7",
            "displayName": "Grumblo Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX8", <ItemCodeGrantsModel>{
            "item": "CardsX8",
            "displayName": "Cactopunk Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("CardsX9", <ItemCodeGrantsModel>{
            "item": "CardsX9",
            "displayName": "Beefie Card",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Cash", <ItemCodeGrantsModel>{
            "item": "Cash",
            "displayName": "Cash",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Cashb", <ItemCodeGrantsModel>{
            "item": "Cashb",
            "displayName": "Ice Dollar",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon3EventsA",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon3EventsA",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon3EventsA",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("CaveGoldPiece", <ItemCodeGrantsModel>{
            "item": "CaveGoldPiece",
            "displayName": "Strange Gold Piece",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_713._customEvent_SpelunkStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("ClassSwap", <ItemCodeGrantsModel>{
            "item": "ClassSwap",
            "displayName": "Sub Class Swap Token",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Dung3Ice", <ItemCodeGrantsModel>{
            "item": "Dung3Ice",
            "displayName": "Basement Cube",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungCredits1", <ItemCodeGrantsModel>{
            "item": "DungCredits1",
            "displayName": "Dungeon Credits",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungCredits2", <ItemCodeGrantsModel>{
            "item": "DungCredits2",
            "displayName": "Dungeon Credits Flurbo Edition",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungEnhancer0", <ItemCodeGrantsModel>{
            "item": "DungEnhancer0",
            "displayName": "Weapon Enhancer",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498._customEvent_DungeonStuffs2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("DungEnhancer1", <ItemCodeGrantsModel>{
            "item": "DungEnhancer1",
            "displayName": "Armor Enhancer",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498._customEvent_DungeonStuffs2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("DungEnhancer2", <ItemCodeGrantsModel>{
            "item": "DungEnhancer2",
            "displayName": "Jewelry Enhancer",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498._customEvent_DungeonStuffs2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("DungRNG0", <ItemCodeGrantsModel>{
            "item": "DungRNG0",
            "displayName": "Common RNG Item",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon2Event",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon2Event",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._customEvent_Dungeon2Event",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_03sec",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_03sec",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA1", <ItemCodeGrantsModel>{
            "item": "DungeonA1",
            "displayName": "Poisoned Leg",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA2", <ItemCodeGrantsModel>{
            "item": "DungeonA2",
            "displayName": "Minced Bluebeef",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA3", <ItemCodeGrantsModel>{
            "item": "DungeonA3",
            "displayName": "Bloated Cyst",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA4", <ItemCodeGrantsModel>{
            "item": "DungeonA4",
            "displayName": "Floppy Gizard",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA5", <ItemCodeGrantsModel>{
            "item": "DungeonA5",
            "displayName": "Molted Tail",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA6", <ItemCodeGrantsModel>{
            "item": "DungeonA6",
            "displayName": "Decomposing Skull",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA7", <ItemCodeGrantsModel>{
            "item": "DungeonA7",
            "displayName": "Giant Frog Eye",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("DungeonA8", <ItemCodeGrantsModel>{
            "item": "DungeonA8",
            "displayName": "Eldritch Ripcage",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Dust0", <ItemCodeGrantsModel>{
            "item": "Dust0",
            "displayName": "Stardust",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Dust1", <ItemCodeGrantsModel>{
            "item": "Dust1",
            "displayName": "Moondust",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Dust2", <ItemCodeGrantsModel>{
            "item": "Dust2",
            "displayName": "Solardust",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Dust3", <ItemCodeGrantsModel>{
            "item": "Dust3",
            "displayName": "Cooldust",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Dust4", <ItemCodeGrantsModel>{
            "item": "Dust4",
            "displayName": "Novadust",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape0", <ItemCodeGrantsModel>{
            "item": "EquipmentCape0",
            "displayName": "Angel Wings",
            "grants": [
                {
                    "reference": "bun_j",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_j",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_j",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_j",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape11", <ItemCodeGrantsModel>{
            "item": "EquipmentCape11",
            "displayName": "Riftwalker Wings",
            "grants": [
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape12", <ItemCodeGrantsModel>{
            "item": "EquipmentCape12",
            "displayName": "Blooming Vine",
            "grants": [
                {
                    "reference": "bun_o",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_o",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_o",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_o",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape14", <ItemCodeGrantsModel>{
            "item": "EquipmentCape14",
            "displayName": "Phoenix Wings",
            "grants": [
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape15", <ItemCodeGrantsModel>{
            "item": "EquipmentCape15",
            "displayName": "Giant Nightshade",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape16", <ItemCodeGrantsModel>{
            "item": "EquipmentCape16",
            "displayName": "Timeless Watch",
            "grants": [
                {
                    "reference": "bun_t",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_t",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_t",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_t",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape18", <ItemCodeGrantsModel>{
            "item": "EquipmentCape18",
            "displayName": "Chains of the Gilded Vaultguard",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape19", <ItemCodeGrantsModel>{
            "item": "EquipmentCape19",
            "displayName": "Dragonroll Mantlepiece",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape2", <ItemCodeGrantsModel>{
            "item": "EquipmentCape2",
            "displayName": "Easter Egg Backpack",
            "grants": [
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape20", <ItemCodeGrantsModel>{
            "item": "EquipmentCape20",
            "displayName": "Beeg Egg",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape21", <ItemCodeGrantsModel>{
            "item": "EquipmentCape21",
            "displayName": "Crystal Crescent",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape22", <ItemCodeGrantsModel>{
            "item": "EquipmentCape22",
            "displayName": "Bladed Rucksack",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape23", <ItemCodeGrantsModel>{
            "item": "EquipmentCape23",
            "displayName": "Lovely Balloon",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape24", <ItemCodeGrantsModel>{
            "item": "EquipmentCape24",
            "displayName": "Haven Pickaxe",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentCape7", <ItemCodeGrantsModel>{
            "item": "EquipmentCape7",
            "displayName": "Molten Cloak",
            "grants": [
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown1", <ItemCodeGrantsModel>{
            "item": "EquipmentGown1",
            "displayName": "Cobalt Robe",
            "grants": [
                {
                    "reference": "bun_u",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_u",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_u",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_u",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown2", <ItemCodeGrantsModel>{
            "item": "EquipmentGown2",
            "displayName": "Abyssal Robe",
            "grants": [
                {
                    "reference": "bun_v",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_v",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_v",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_v",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown3", <ItemCodeGrantsModel>{
            "item": "EquipmentGown3",
            "displayName": "Evergreen Robe",
            "grants": [
                {
                    "reference": "bun_w",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_w",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_w",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_w",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown4", <ItemCodeGrantsModel>{
            "item": "EquipmentGown4",
            "displayName": "Silkshard Robe",
            "grants": [
                {
                    "reference": "bun_x",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_x",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_x",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_x",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown5", <ItemCodeGrantsModel>{
            "item": "EquipmentGown5",
            "displayName": "Corsair Uniform",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown6", <ItemCodeGrantsModel>{
            "item": "EquipmentGown6",
            "displayName": "Bulwark Armor",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown7", <ItemCodeGrantsModel>{
            "item": "EquipmentGown7",
            "displayName": "Time Traveler Outfit",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown8", <ItemCodeGrantsModel>{
            "item": "EquipmentGown8",
            "displayName": "Arctic Furcoat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentGown9", <ItemCodeGrantsModel>{
            "item": "EquipmentGown9",
            "displayName": "Celebration Gown",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats109", <ItemCodeGrantsModel>{
            "item": "EquipmentHats109",
            "displayName": "Husky Hat",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats114", <ItemCodeGrantsModel>{
            "item": "EquipmentHats114",
            "displayName": "True Crown",
            "grants": [
                {
                    "reference": "bun_z",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_z",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_z",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_z",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats127", <ItemCodeGrantsModel>{
            "item": "EquipmentHats127",
            "displayName": "Seal Team Skipper Hat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats132", <ItemCodeGrantsModel>{
            "item": "EquipmentHats132",
            "displayName": "Time Traveler Top Hat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats147", <ItemCodeGrantsModel>{
            "item": "EquipmentHats147",
            "displayName": "Warlock Hat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats152", <ItemCodeGrantsModel>{
            "item": "EquipmentHats152",
            "displayName": "Diggy Diggy Hat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats45", <ItemCodeGrantsModel>{
            "item": "EquipmentHats45",
            "displayName": "Giftmas Tree",
            "grants": [
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats55", <ItemCodeGrantsModel>{
            "item": "EquipmentHats55",
            "displayName": "Steam Cap",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats57", <ItemCodeGrantsModel>{
            "item": "EquipmentHats57",
            "displayName": "Big Bunny",
            "grants": [
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats62", <ItemCodeGrantsModel>{
            "item": "EquipmentHats62",
            "displayName": "Fluffy Ramsy",
            "grants": [
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats69", <ItemCodeGrantsModel>{
            "item": "EquipmentHats69",
            "displayName": "Giftmas Snoozy Cap",
            "grants": [
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats73", <ItemCodeGrantsModel>{
            "item": "EquipmentHats73",
            "displayName": "Engineer Helmet",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats76", <ItemCodeGrantsModel>{
            "item": "EquipmentHats76",
            "displayName": "Funny Hat",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats80", <ItemCodeGrantsModel>{
            "item": "EquipmentHats80",
            "displayName": "Corgi Topper",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentHats89", <ItemCodeGrantsModel>{
            "item": "EquipmentHats89",
            "displayName": "Borzoi Topper",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag1", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag1",
            "displayName": "Riftwalker Nametag",
            "grants": [
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_n",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_n",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag11", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag11",
            "displayName": "Nightshade Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag13", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag13",
            "displayName": "Timeless Nametag",
            "grants": [
                {
                    "reference": "bun_t",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_t",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_t",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_t",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag15", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag15",
            "displayName": "Frostyman Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag16", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag16",
            "displayName": "Lovely Day Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag17", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag17",
            "displayName": "Spectacular 4th Year Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag19", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag19",
            "displayName": "Aethermoon Nametag",
            "grants": [
                {
                    "reference": "bun_w",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_w",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_w",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_w",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag20", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag20",
            "displayName": "Deadbones Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag21", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag21",
            "displayName": "Treasure Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag29", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag29",
            "displayName": "Reliquarium Nametag",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_149._event_clicknotice",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag31", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag31",
            "displayName": "Gingerbread Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag33", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag33",
            "displayName": "Pot of Gold Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_7",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag34", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag34",
            "displayName": "Emerald Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_7",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag37", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag37",
            "displayName": "Grand Egg Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag41", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag41",
            "displayName": "All That Glitters Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag42", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag42",
            "displayName": "Singed Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag44", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag44",
            "displayName": "Spooky Scary Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag45", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag45",
            "displayName": "Evermine Nametag",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag46", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag46",
            "displayName": "Wreath Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag6b", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag6b",
            "displayName": "Trash Tuna Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag7", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag7",
            "displayName": "Island Adventurer Nametag",
            "grants": [
                {
                    "reference": "bun_p",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_p",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_p",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_p",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametag9", <ItemCodeGrantsModel>{
            "item": "EquipmentNametag9",
            "displayName": "Falloween Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentNametagReplica43", <ItemCodeGrantsModel>{
            "item": "EquipmentNametagReplica43",
            "displayName": "Tome Immortal Nametag",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_672._event_Click",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentPendant18", <ItemCodeGrantsModel>{
            "item": "EquipmentPendant18",
            "displayName": "Strung Steamy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentRings15", <ItemCodeGrantsModel>{
            "item": "EquipmentRings15",
            "displayName": "Sanic Ring",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentRings33", <ItemCodeGrantsModel>{
            "item": "EquipmentRings33",
            "displayName": "Dune Killer Ring",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Press",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentRingsChat11", <ItemCodeGrantsModel>{
            "item": "EquipmentRingsChat11",
            "displayName": "Equinox Ring",
            "grants": [
                {
                    "reference": "bun_q",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_q",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_q",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_q",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues1", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues1",
            "displayName": "Power Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues10", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues10",
            "displayName": "Ol Reliable Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues11", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues11",
            "displayName": "Exp Book Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues12", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues12",
            "displayName": "Anvil Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues13", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues13",
            "displayName": "Cauldron Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues14", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues14",
            "displayName": "Beholder Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues15", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues15",
            "displayName": "Bullseye Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues16", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues16",
            "displayName": "Box Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues17", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues17",
            "displayName": "Twosoul Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues18", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues18",
            "displayName": "EhExPee Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues19", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues19",
            "displayName": "Seesaw Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues2", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues2",
            "displayName": "Speed Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues20", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues20",
            "displayName": "Pecunia Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues21", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues21",
            "displayName": "Mutton Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues22", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues22",
            "displayName": "Egg Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues23", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues23",
            "displayName": "Battleaxe Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues24", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues24",
            "displayName": "Spiral Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues25", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues25",
            "displayName": "Boat Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues26", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues26",
            "displayName": "Compost Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues27", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues27",
            "displayName": "Stealth Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues28", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues28",
            "displayName": "Essence Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues29", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues29",
            "displayName": "Villager Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues3", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues3",
            "displayName": "Mining Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues30", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues30",
            "displayName": "Dragon Warrior Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues31", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues31",
            "displayName": "Spelunky Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues32", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues32",
            "displayName": "Reef Coral Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues4", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues4",
            "displayName": "Feasty Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues5", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues5",
            "displayName": "Health Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues6", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues6",
            "displayName": "Kachow Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues7", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues7",
            "displayName": "Lumberbob Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues8", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues8",
            "displayName": "Thicc Skin Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("EquipmentStatues9", <ItemCodeGrantsModel>{
            "item": "EquipmentStatues9",
            "displayName": "Oceanman Statue",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("ExpBalloon1", <ItemCodeGrantsModel>{
            "item": "ExpBalloon1",
            "displayName": "Small Experience Balloon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Fish1D", <ItemCodeGrantsModel>{
            "item": "Fish1D",
            "displayName": "Goldfish",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_40.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Fish3D", <ItemCodeGrantsModel>{
            "item": "Fish3D",
            "displayName": "Jellyfish",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_40.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG1", <ItemCodeGrantsModel>{
            "item": "FoodG1",
            "displayName": "Golden Jam",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG10", <ItemCodeGrantsModel>{
            "item": "FoodG10",
            "displayName": "Golden Hampter Gummy Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG11", <ItemCodeGrantsModel>{
            "item": "FoodG11",
            "displayName": "Golden Nigiri",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG12", <ItemCodeGrantsModel>{
            "item": "FoodG12",
            "displayName": "Golden Dumpling",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG13", <ItemCodeGrantsModel>{
            "item": "FoodG13",
            "displayName": "Golden Cake",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG14", <ItemCodeGrantsModel>{
            "item": "FoodG14",
            "displayName": "Golden Saltwater Taffy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG15", <ItemCodeGrantsModel>{
            "item": "FoodG15",
            "displayName": "Golden Sugar Cookie",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG2", <ItemCodeGrantsModel>{
            "item": "FoodG2",
            "displayName": "Golden Kebabs",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG3", <ItemCodeGrantsModel>{
            "item": "FoodG3",
            "displayName": "Golden Meat Pie",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG4", <ItemCodeGrantsModel>{
            "item": "FoodG4",
            "displayName": "Golden Nomwich",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG5", <ItemCodeGrantsModel>{
            "item": "FoodG5",
            "displayName": "Golden Ham",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG6", <ItemCodeGrantsModel>{
            "item": "FoodG6",
            "displayName": "Golden Bread",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG7", <ItemCodeGrantsModel>{
            "item": "FoodG7",
            "displayName": "Golden Ribs",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG8", <ItemCodeGrantsModel>{
            "item": "FoodG8",
            "displayName": "Golden Cheese",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodG9", <ItemCodeGrantsModel>{
            "item": "FoodG9",
            "displayName": "Golden Grilled Cheese Nomwich",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("FoodHealth1d", <ItemCodeGrantsModel>{
            "item": "FoodHealth1d",
            "displayName": "Nomwich",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("GemP10", <ItemCodeGrantsModel>{
            "item": "GemP10",
            "displayName": "Marvelous Obol Stack",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("GemP16", <ItemCodeGrantsModel>{
            "item": "GemP16",
            "displayName": "Dungeon Loot Dice",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("GemP30", <ItemCodeGrantsModel>{
            "item": "GemP30",
            "displayName": "Sand of Time",
            "grants": [
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("GemP9", <ItemCodeGrantsModel>{
            "item": "GemP9",
            "displayName": "Quality Obol Stack",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Gfoodcoupon", <ItemCodeGrantsModel>{
            "item": "Gfoodcoupon",
            "displayName": "Gold Food Coupon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 200,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("GfoodcouponS", <ItemCodeGrantsModel>{
            "item": "GfoodcouponS",
            "displayName": "Statue Coupon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1000,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2500,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_7",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 500,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_7",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 3000,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Grasslands1", <ItemCodeGrantsModel>{
            "item": "Grasslands1",
            "displayName": "Spore Cap",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_38._event_InvItem6custom",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("InvStorage5", <ItemCodeGrantsModel>{
            "item": "InvStorage5",
            "displayName": "Storage Chest 5",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Island0", <ItemCodeGrantsModel>{
            "item": "Island0",
            "displayName": "Garbage",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_579._customBlock_RandomEvent",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_113.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Island1", <ItemCodeGrantsModel>{
            "item": "Island1",
            "displayName": "Bottle",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_358._event_press",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Key1", <ItemCodeGrantsModel>{
            "item": "Key1",
            "displayName": "Forest Villa Key",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_27._event_KeyDrop",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Key2", <ItemCodeGrantsModel>{
            "item": "Key2",
            "displayName": "Efaunt's Tomb Key",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_44._event_keydrops",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Key3", <ItemCodeGrantsModel>{
            "item": "Key3",
            "displayName": "Chizoar's Cavern Key",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_65._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("KeyFrag", <ItemCodeGrantsModel>{
            "item": "KeyFrag",
            "displayName": "Keychain Fragment",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_209._event_Click",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("LootDice", <ItemCodeGrantsModel>{
            "item": "LootDice",
            "displayName": "Loot Dice",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_94._customEvent_Minigame_start",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Mayo", <ItemCodeGrantsModel>{
            "item": "Mayo",
            "displayName": "Mayonnaise Bottle",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("NPCtoken10", <ItemCodeGrantsModel>{
            "item": "NPCtoken10",
            "displayName": "Krunk Token",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_5._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("NPCtoken15", <ItemCodeGrantsModel>{
            "item": "NPCtoken15",
            "displayName": "TP Pete Token",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_15._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("OilBarrel2", <ItemCodeGrantsModel>{
            "item": "OilBarrel2",
            "displayName": "Toxic Sludge",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Orblet", <ItemCodeGrantsModel>{
            "item": "Orblet",
            "displayName": "Orblet",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_575.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PalmTreeD", <ItemCodeGrantsModel>{
            "item": "PalmTreeD",
            "displayName": "Palm Tree Log",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_DungAction",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Pearl4", <ItemCodeGrantsModel>{
            "item": "Pearl4",
            "displayName": "Black Pearl",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 25,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Pearl5", <ItemCodeGrantsModel>{
            "item": "Pearl5",
            "displayName": "Holy Pearl",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Pearl6", <ItemCodeGrantsModel>{
            "item": "Pearl6",
            "displayName": "Divinity Pearl",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_LevelUp",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PetEgg", <ItemCodeGrantsModel>{
            "item": "PetEgg",
            "displayName": "Mob Egg",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_78.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PlatD", <ItemCodeGrantsModel>{
            "item": "PlatD",
            "displayName": "Platinum Ore",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_DungAction",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PremiumGem", <ItemCodeGrantsModel>{
            "item": "PremiumGem",
            "displayName": "Gem",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_SteamAchieveDrops",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 70,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 50,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 30,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_38._event_InvItem5custom",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_RateGame",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 100,
                    "runtime": false
                },
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PureWater", <ItemCodeGrantsModel>{
            "item": "PureWater",
            "displayName": "Distilled Water",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("PureWater2", <ItemCodeGrantsModel>{
            "item": "PureWater2",
            "displayName": "Dense Water",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest100", <ItemCodeGrantsModel>{
            "item": "Quest100",
            "displayName": "Aether Fragment",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest102", <ItemCodeGrantsModel>{
            "item": "Quest102",
            "displayName": "Spirit Offering",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_713._customEvent_SpelunkStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest107", <ItemCodeGrantsModel>{
            "item": "Quest107",
            "displayName": "Arcane Fragment",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest11", <ItemCodeGrantsModel>{
            "item": "Quest11",
            "displayName": "Forest Villas Flyer Thingy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest110", <ItemCodeGrantsModel>{
            "item": "Quest110",
            "displayName": "Zenith Cluster",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_713.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_713.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest111", <ItemCodeGrantsModel>{
            "item": "Quest111",
            "displayName": "Lucky Candle",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest112", <ItemCodeGrantsModel>{
            "item": "Quest112",
            "displayName": "Funny 2hr Slice",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 12,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest113", <ItemCodeGrantsModel>{
            "item": "Quest113",
            "displayName": "Giftmas Gift",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 500,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 500,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest114", <ItemCodeGrantsModel>{
            "item": "Quest114",
            "displayName": "Glimmerwick Candle",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest115", <ItemCodeGrantsModel>{
            "item": "Quest115",
            "displayName": "Half Finished Research Papers",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 5,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 10,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest119", <ItemCodeGrantsModel>{
            "item": "Quest119",
            "displayName": "Pet Bonus Token",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest120", <ItemCodeGrantsModel>{
            "item": "Quest120",
            "displayName": "Skeleton Key",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_OwlStuffz",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._event_Events",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 2,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest121", <ItemCodeGrantsModel>{
            "item": "Quest121",
            "displayName": "Crystal Skull",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest16", <ItemCodeGrantsModel>{
            "item": "Quest16",
            "displayName": "Broken Mic",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest26", <ItemCodeGrantsModel>{
            "item": "Quest26",
            "displayName": "Pre Crime Box",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_29._event_LevelUps",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest33", <ItemCodeGrantsModel>{
            "item": "Quest33",
            "displayName": "Player Rating With Letter P",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest34", <ItemCodeGrantsModel>{
            "item": "Quest34",
            "displayName": "Player Rating With Letter S",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest38", <ItemCodeGrantsModel>{
            "item": "Quest38",
            "displayName": "Guild Giftbox",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_Every5secs",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest42", <ItemCodeGrantsModel>{
            "item": "Quest42",
            "displayName": "Egg Capsule",
            "grants": [
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 250,
                    "runtime": false
                },
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 250,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest44", <ItemCodeGrantsModel>{
            "item": "Quest44",
            "displayName": "Goldegg Capsule",
            "grants": [
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 60,
                    "runtime": false
                },
                {
                    "reference": "bun_k",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_k",
                    "quantity": 60,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest45", <ItemCodeGrantsModel>{
            "item": "Quest45",
            "displayName": "Sesame Seed",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest47", <ItemCodeGrantsModel>{
            "item": "Quest47",
            "displayName": "Elderly Peanut",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest51", <ItemCodeGrantsModel>{
            "item": "Quest51",
            "displayName": "Skull Coin",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest52", <ItemCodeGrantsModel>{
            "item": "Quest52",
            "displayName": "Coin",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest53", <ItemCodeGrantsModel>{
            "item": "Quest53",
            "displayName": "Meat Cube",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest54", <ItemCodeGrantsModel>{
            "item": "Quest54",
            "displayName": "Sand Pile",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest55", <ItemCodeGrantsModel>{
            "item": "Quest55",
            "displayName": "Buried Treasure",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest56", <ItemCodeGrantsModel>{
            "item": "Quest56",
            "displayName": "Dootophone",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest62", <ItemCodeGrantsModel>{
            "item": "Quest62",
            "displayName": "Signed Contract",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest64", <ItemCodeGrantsModel>{
            "item": "Quest64",
            "displayName": "2021 Giftmas Box",
            "grants": [
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 250,
                    "runtime": false
                },
                {
                    "reference": "bun_h",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_h",
                    "quantity": 250,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest69", <ItemCodeGrantsModel>{
            "item": "Quest69",
            "displayName": "Skull",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest71", <ItemCodeGrantsModel>{
            "item": "Quest71",
            "displayName": "Gem Envelope",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_m",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_m",
                    "quantity": 100,
                    "runtime": false
                },
                {
                    "reference": "bun_m",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_m",
                    "quantity": 100,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest72", <ItemCodeGrantsModel>{
            "item": "Quest72",
            "displayName": "Bottled Wind",
            "grants": [
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest73", <ItemCodeGrantsModel>{
            "item": "Quest73",
            "displayName": "Gaming Fertilizer",
            "grants": [
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 3,
                    "runtime": false
                },
                {
                    "reference": "bun_l",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_l",
                    "quantity": 3,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest74", <ItemCodeGrantsModel>{
            "item": "Quest74",
            "displayName": "Rift Tear",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest77", <ItemCodeGrantsModel>{
            "item": "Quest77",
            "displayName": "Gold Pocketwatch",
            "grants": [
                {
                    "reference": "bun_s",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_s",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_s",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_s",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest79", <ItemCodeGrantsModel>{
            "item": "Quest79",
            "displayName": "Halloween Treat",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene._event_MultiplayerCheck",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 500,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_46._event_Updating",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 500,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest81", <ItemCodeGrantsModel>{
            "item": "Quest81",
            "displayName": "Compost Bag",
            "grants": [
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest82", <ItemCodeGrantsModel>{
            "item": "Quest82",
            "displayName": "Summoner Stone",
            "grants": [
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_r",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_r",
                    "quantity": 4,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest89", <ItemCodeGrantsModel>{
            "item": "Quest89",
            "displayName": "Event Point",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest90", <ItemCodeGrantsModel>{
            "item": "Quest90",
            "displayName": "Blinding Lantern",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_670._customEvent_CavernStuffz3",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_713._customEvent_SpelunkStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest93", <ItemCodeGrantsModel>{
            "item": "Quest93",
            "displayName": "Worship Floppy Disc",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest98", <ItemCodeGrantsModel>{
            "item": "Quest98",
            "displayName": "Charred Fragment",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Quest99", <ItemCodeGrantsModel>{
            "item": "Quest99",
            "displayName": "Prisma Bubble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("RGenh", <ItemCodeGrantsModel>{
            "item": "RGenh",
            "displayName": "Parchment of Enchantment",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("RGenhB", <ItemCodeGrantsModel>{
            "item": "RGenhB",
            "displayName": "Parchment of Cease and Desist",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard0", <ItemCodeGrantsModel>{
            "item": "RGshard0",
            "displayName": "Leafy Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard1", <ItemCodeGrantsModel>{
            "item": "RGshard1",
            "displayName": "Sandy Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard2", <ItemCodeGrantsModel>{
            "item": "RGshard2",
            "displayName": "Frosty Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard3", <ItemCodeGrantsModel>{
            "item": "RGshard3",
            "displayName": "Sparkly Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard4", <ItemCodeGrantsModel>{
            "item": "RGshard4",
            "displayName": "Toasty Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard5", <ItemCodeGrantsModel>{
            "item": "RGshard5",
            "displayName": "Wispy Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard6", <ItemCodeGrantsModel>{
            "item": "RGshard6",
            "displayName": "Briny Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("RGshard7", <ItemCodeGrantsModel>{
            "item": "RGshard7",
            "displayName": "NoNotYety Marble",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("ResetBox", <ItemCodeGrantsModel>{
            "item": "ResetBox",
            "displayName": "Post Office Box Reseto Magnifico",
            "grants": [
                {
                    "reference": "scripts.Design_23_23_EveryScene.init",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 5,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("SmithingRecipes1", <ItemCodeGrantsModel>{
            "item": "SmithingRecipes1",
            "displayName": "Beginner Recipe",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_MonsterKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_38._event_InvItem6custom",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("SmithingRecipes2", <ItemCodeGrantsModel>{
            "item": "SmithingRecipes2",
            "displayName": "Novice Recipe",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("SmithingRecipes3", <ItemCodeGrantsModel>{
            "item": "SmithingRecipes3",
            "displayName": "Apprentice Recipe",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_189._customBlock_QuestStarted",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 0,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul1", <ItemCodeGrantsModel>{
            "item": "Soul1",
            "displayName": "Forest Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul2", <ItemCodeGrantsModel>{
            "item": "Soul2",
            "displayName": "Dune Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul3", <ItemCodeGrantsModel>{
            "item": "Soul3",
            "displayName": "Rooted Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul4", <ItemCodeGrantsModel>{
            "item": "Soul4",
            "displayName": "Frigid Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul5", <ItemCodeGrantsModel>{
            "item": "Soul5",
            "displayName": "Squishy Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul6", <ItemCodeGrantsModel>{
            "item": "Soul6",
            "displayName": "Oozie Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul7", <ItemCodeGrantsModel>{
            "item": "Soul7",
            "displayName": "Breezy Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Soul8", <ItemCodeGrantsModel>{
            "item": "Soul8",
            "displayName": "Deepsea Soul",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._customEvent_TrapStuff",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_340._event_4",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("StampA38", <ItemCodeGrantsModel>{
            "item": "StampA38",
            "displayName": "Golden Sixes Stamp",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("StampA39", <ItemCodeGrantsModel>{
            "item": "StampA39",
            "displayName": "Stat Wallstreet Stamp",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("StampB32", <ItemCodeGrantsModel>{
            "item": "StampB32",
            "displayName": "Amplestample Stamp",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("StampB47", <ItemCodeGrantsModel>{
            "item": "StampB47",
            "displayName": "Skelefish Stamp",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach0", <ItemCodeGrantsModel>{
            "item": "Tach0",
            "displayName": "Singulon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach1", <ItemCodeGrantsModel>{
            "item": "Tach1",
            "displayName": "Doubulon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach2", <ItemCodeGrantsModel>{
            "item": "Tach2",
            "displayName": "Verdon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach3", <ItemCodeGrantsModel>{
            "item": "Tach3",
            "displayName": "Bludon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach4", <ItemCodeGrantsModel>{
            "item": "Tach4",
            "displayName": "Massivon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("Tach5", <ItemCodeGrantsModel>{
            "item": "Tach5",
            "displayName": "Aurion",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentBook1", <ItemCodeGrantsModel>{
            "item": "TalentBook1",
            "displayName": "Special Talent Book",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_481._event_3dPrinterLib",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_498._event_4",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_623._event_2",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_623._event_Released",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_53.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_53.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": undefined,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentPoint1", <ItemCodeGrantsModel>{
            "item": "TalentPoint1",
            "displayName": "Talent Point Tab 1",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentPoint2", <ItemCodeGrantsModel>{
            "item": "TalentPoint2",
            "displayName": "Talent Point Tab 2",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentPoint3", <ItemCodeGrantsModel>{
            "item": "TalentPoint3",
            "displayName": "Talent Point Tab 3",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                },
                {
                    "reference": "scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentPoint4", <ItemCodeGrantsModel>{
            "item": "TalentPoint4",
            "displayName": "Talent Point Tab 4",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": true
                }
            ]
        }),
        new ItemCodeGrantsBase("TalentPoint6", <ItemCodeGrantsModel>{
            "item": "TalentPoint6",
            "displayName": "Talent Point Special Tab",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_1._event_KILL",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy2", <ItemCodeGrantsModel>{
            "item": "Timecandy2",
            "displayName": "2 HR Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 20,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 5,
                    "runtime": false
                },
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 20,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 5,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy3", <ItemCodeGrantsModel>{
            "item": "Timecandy3",
            "displayName": "4 HR Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_a",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_a",
                    "quantity": 7,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 2,
                    "runtime": false
                },
                {
                    "reference": "bun_a",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_a",
                    "quantity": 7,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy4", <ItemCodeGrantsModel>{
            "item": "Timecandy4",
            "displayName": "12 HR Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_b",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_b",
                    "quantity": 4,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy5", <ItemCodeGrantsModel>{
            "item": "Timecandy5",
            "displayName": "24 HR Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_e",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_e",
                    "quantity": 4,
                    "runtime": false
                },
                {
                    "reference": "bun_d",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_d",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy6", <ItemCodeGrantsModel>{
            "item": "Timecandy6",
            "displayName": "72 HR Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy7", <ItemCodeGrantsModel>{
            "item": "Timecandy7",
            "displayName": "Steamy Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_12._customBlock_ArbitraryCode",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_93._customEvent_ChatSend",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Timecandy9", <ItemCodeGrantsModel>{
            "item": "Timecandy9",
            "displayName": "Cosmic Time Candy",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 5,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("TixCol", <ItemCodeGrantsModel>{
            "item": "TixCol",
            "displayName": "Colosseum Ticket",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_510._event_EZAccessClick",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_13._event_OnActor2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_32._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.SceneEvents_55._event_OnActor",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trash", <ItemCodeGrantsModel>{
            "item": "Trash",
            "displayName": "Broken Weapon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trash2", <ItemCodeGrantsModel>{
            "item": "Trash2",
            "displayName": "Dried Paint Blob",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trash3", <ItemCodeGrantsModel>{
            "item": "Trash3",
            "displayName": "Engraved Bullet",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_91._event_Updating2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Tree7D", <ItemCodeGrantsModel>{
            "item": "Tree7D",
            "displayName": "Wispy Tree Log",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_DungAction",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy12", <ItemCodeGrantsModel>{
            "item": "Trophy12",
            "displayName": "Megalodon",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_229._event_Minigames1",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy14", <ItemCodeGrantsModel>{
            "item": "Trophy14",
            "displayName": "Beach Bro",
            "grants": [
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_f",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_f",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy16", <ItemCodeGrantsModel>{
            "item": "Trophy16",
            "displayName": "Idle Skiller",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_345._customBlock_ActionBlock",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy24", <ItemCodeGrantsModel>{
            "item": "Trophy24",
            "displayName": "Nine Dart Finish",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_510._event_Darts",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_510._event_Darts",
                    "call": "_customBlock_GiveItem",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy3", <ItemCodeGrantsModel>{
            "item": "Trophy3",
            "displayName": "Club Member",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_116._event_Quests2",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy5", <ItemCodeGrantsModel>{
            "item": "Trophy5",
            "displayName": "Dice Dynamo",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_209.init",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy7", <ItemCodeGrantsModel>{
            "item": "Trophy7",
            "displayName": "Original Gamer",
            "grants": [
                {
                    "reference": "scripts.SceneEvents_4._event_OGgamer",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("Trophy8", <ItemCodeGrantsModel>{
            "item": "Trophy8",
            "displayName": "Trailblazer",
            "grants": [
                {
                    "reference": "bun_a",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_a",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "bun_a",
                    "call": "_customBlock_GiveItem",
                    "bundle": "bun_a",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        }),
        new ItemCodeGrantsBase("XP", <ItemCodeGrantsModel>{
            "item": "XP",
            "displayName": "Experience",
            "grants": [
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                },
                {
                    "reference": "scripts.ActorEvents_124._customBlock_dungeonKill",
                    "call": "_customBlock_DropSomething",
                    "bundle": "",
                    "quantity": 1,
                    "runtime": false
                }
            ]
        })    
]
}
