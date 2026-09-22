import { CodeGrantModel } from '../model/codeGrantModel';
import { CodeGrantsModel } from '../model/codeGrantsModel';

export class CodeGrantsBase { constructor(public id: string, public data: CodeGrantsModel) { } }



export const initCodeGrantRepo = () => {
    return [    
        new CodeGrantsBase("Bone0", <CodeGrantsModel>{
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
        new CodeGrantsBase("Bone1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Bone2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Bone3", <CodeGrantsModel>{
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
        new CodeGrantsBase("COIN", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack1", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack3", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack4", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack5", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack6", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardPack7", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsB14", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX0", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX1", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX10", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX11", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX12", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX13", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX14", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX15", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX16", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX17", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX18", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX19", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX2", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX20", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX21", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX22", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX3", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX4", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX5", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX6", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX7", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX8", <CodeGrantsModel>{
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
        new CodeGrantsBase("CardsX9", <CodeGrantsModel>{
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
        new CodeGrantsBase("Cash", <CodeGrantsModel>{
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
        new CodeGrantsBase("Cashb", <CodeGrantsModel>{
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
        new CodeGrantsBase("CaveGoldPiece", <CodeGrantsModel>{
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
        new CodeGrantsBase("ClassSwap", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dung3Ice", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungCredits1", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungCredits2", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungEnhancer0", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungEnhancer1", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungEnhancer2", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungRNG0", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA1", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA2", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA3", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA4", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA5", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA6", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA7", <CodeGrantsModel>{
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
        new CodeGrantsBase("DungeonA8", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dust0", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dust1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dust2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dust3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Dust4", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape0", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape11", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape12", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape14", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape15", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape16", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape18", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape19", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape2", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape20", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape21", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape22", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentCape7", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown1", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown2", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown3", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown4", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown5", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown6", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown7", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentGown8", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats109", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats114", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats127", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats132", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats45", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats55", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats57", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats62", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats69", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats73", <CodeGrantsModel>{
            "item": "EquipmentHats73",
            "displayName": "Real Civil Engineer Helmet",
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
        new CodeGrantsBase("EquipmentHats76", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats80", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentHats89", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag1", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag10", <CodeGrantsModel>{
            "item": "EquipmentNametag10",
            "displayName": "3rd Anniversary IdleOn Nametag",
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
        new CodeGrantsBase("EquipmentNametag11", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag13", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag15", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag16", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag17", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag18", <CodeGrantsModel>{
            "item": "EquipmentNametag18",
            "displayName": "4th Anniversary IdleOn Nametag",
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
        new CodeGrantsBase("EquipmentNametag19", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag20", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag21", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag29", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag30", <CodeGrantsModel>{
            "item": "EquipmentNametag30",
            "displayName": "Cropfall Nametag",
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
        new CodeGrantsBase("EquipmentNametag31", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag33", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag34", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag35", <CodeGrantsModel>{
            "item": "EquipmentNametag35",
            "displayName": "5th Anniversary IdleOn Nametag",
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
        new CodeGrantsBase("EquipmentNametag36", <CodeGrantsModel>{
            "item": "EquipmentNametag36",
            "displayName": "Wonderful 5th Year Nametag",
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
        new CodeGrantsBase("EquipmentNametag37", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag41", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag42", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag6b", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentNametag7", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentPendant18", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentRings15", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentRings33", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentRingsChat11", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues1", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues10", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues11", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues12", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues13", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues14", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues15", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues16", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues17", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues18", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues19", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues2", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues20", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues21", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues22", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues23", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues24", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues25", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues26", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues27", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues28", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues29", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues3", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues30", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues31", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues32", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues4", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues5", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues6", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues7", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues8", <CodeGrantsModel>{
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
        new CodeGrantsBase("EquipmentStatues9", <CodeGrantsModel>{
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
        new CodeGrantsBase("ExpBalloon1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Fish1D", <CodeGrantsModel>{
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
        new CodeGrantsBase("Fish3D", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG1", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG10", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG11", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG12", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG13", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG14", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG15", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG2", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG3", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG4", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG5", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG6", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG7", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG8", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodG9", <CodeGrantsModel>{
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
        new CodeGrantsBase("FoodHealth1d", <CodeGrantsModel>{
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
        new CodeGrantsBase("GemP10", <CodeGrantsModel>{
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
        new CodeGrantsBase("GemP16", <CodeGrantsModel>{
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
        new CodeGrantsBase("GemP30", <CodeGrantsModel>{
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
        new CodeGrantsBase("GemP37", <CodeGrantsModel>{
            "item": "GemP37",
            "displayName": "Funny 2hr Feather",
            "grants": [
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
                    "quantity": 30,
                    "runtime": false
                }
            ]
        }),
        new CodeGrantsBase("GemP9", <CodeGrantsModel>{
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
        new CodeGrantsBase("GfoodcouponS", <CodeGrantsModel>{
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
        new CodeGrantsBase("Grasslands1", <CodeGrantsModel>{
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
        new CodeGrantsBase("InvStorage5", <CodeGrantsModel>{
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
        new CodeGrantsBase("Island0", <CodeGrantsModel>{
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
        new CodeGrantsBase("Island1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Key1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Key2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Key3", <CodeGrantsModel>{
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
        new CodeGrantsBase("KeyFrag", <CodeGrantsModel>{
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
        new CodeGrantsBase("LootDice", <CodeGrantsModel>{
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
        new CodeGrantsBase("Mayo", <CodeGrantsModel>{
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
        new CodeGrantsBase("NPCtoken10", <CodeGrantsModel>{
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
        new CodeGrantsBase("NPCtoken15", <CodeGrantsModel>{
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
        new CodeGrantsBase("OilBarrel2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Orblet", <CodeGrantsModel>{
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
        new CodeGrantsBase("PalmTreeD", <CodeGrantsModel>{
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
        new CodeGrantsBase("Pearl4", <CodeGrantsModel>{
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
        new CodeGrantsBase("Pearl5", <CodeGrantsModel>{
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
        new CodeGrantsBase("Pearl6", <CodeGrantsModel>{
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
        new CodeGrantsBase("PetEgg", <CodeGrantsModel>{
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
        new CodeGrantsBase("PlatD", <CodeGrantsModel>{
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
        new CodeGrantsBase("PremiumGem", <CodeGrantsModel>{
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
        new CodeGrantsBase("PureWater", <CodeGrantsModel>{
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
        new CodeGrantsBase("PureWater2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest100", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest102", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest107", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest11", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest110", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest111", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest112", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest114", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest119", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest120", <CodeGrantsModel>{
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
                }
            ]
        }),
        new CodeGrantsBase("Quest16", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest26", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest33", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest34", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest38", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest42", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest44", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest45", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest47", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest51", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest52", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest53", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest54", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest55", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest56", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest62", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest64", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest69", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest71", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest72", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest73", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest74", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest77", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest81", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest82", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest89", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest90", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest93", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest98", <CodeGrantsModel>{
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
        new CodeGrantsBase("Quest99", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGenh", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGenhB", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard0", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard1", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard2", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard3", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard4", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard5", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard6", <CodeGrantsModel>{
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
        new CodeGrantsBase("RGshard7", <CodeGrantsModel>{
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
        new CodeGrantsBase("ResetBox", <CodeGrantsModel>{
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
        new CodeGrantsBase("SmithingRecipes1", <CodeGrantsModel>{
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
        new CodeGrantsBase("SmithingRecipes2", <CodeGrantsModel>{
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
        new CodeGrantsBase("SmithingRecipes3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul4", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul5", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul6", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul7", <CodeGrantsModel>{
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
        new CodeGrantsBase("Soul8", <CodeGrantsModel>{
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
        new CodeGrantsBase("StampA38", <CodeGrantsModel>{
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
        new CodeGrantsBase("StampA39", <CodeGrantsModel>{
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
        new CodeGrantsBase("StampB32", <CodeGrantsModel>{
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
        new CodeGrantsBase("StampB47", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach0", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach1", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach4", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tach5", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentBook1", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentPoint1", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentPoint2", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentPoint3", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentPoint4", <CodeGrantsModel>{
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
        new CodeGrantsBase("TalentPoint6", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy4", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy5", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy6", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy7", <CodeGrantsModel>{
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
        new CodeGrantsBase("Timecandy9", <CodeGrantsModel>{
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
        new CodeGrantsBase("TixCol", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trash", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trash2", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trash3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Tree7D", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy12", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy14", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy16", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy24", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy3", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy5", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy7", <CodeGrantsModel>{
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
        new CodeGrantsBase("Trophy8", <CodeGrantsModel>{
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
        new CodeGrantsBase("XP", <CodeGrantsModel>{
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
