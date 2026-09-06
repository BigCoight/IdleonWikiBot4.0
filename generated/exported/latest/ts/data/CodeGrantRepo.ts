import { CodeGrantModel } from '../model/codeGrantModel';
import { CodeGrantsModel } from '../model/codeGrantsModel';
import { GameText } from '../model/gameText';

export class CodeGrantsBase { constructor(public id: string, public data: CodeGrantsModel) { } }



export const initCodeGrantRepo = () => {
    return [    
        new CodeGrantsBase("Bone0", <CodeGrantsModel>{
            "item": "Bone0",
            "displayName": new GameText("Femur"),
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
            "displayName": new GameText("Ribcage"),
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
            "displayName": new GameText("Cranium"),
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
            "displayName": new GameText("Bovinae"),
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
            "displayName": new GameText("Coins"),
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
            "displayName": new GameText("Newbie_Card_Pack"),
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
            "displayName": new GameText("Eternal_Card_Pack"),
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
            "displayName": new GameText("Dungeon_Card_Pack"),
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
            "displayName": new GameText("Galaxy_Card_Pack"),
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
            "displayName": new GameText("Smolderin|Card_Pack"),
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
            "displayName": new GameText("Spirit_Card_Pack"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("DONTFILL"),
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
            "displayName": new GameText("Cash"),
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
            "displayName": new GameText("Ice_Dollar"),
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
            "displayName": new GameText("Strange_Gold_Piece"),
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
            "displayName": new GameText("Sub_Class_Swap|Token"),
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
            "displayName": new GameText("Basement_Cube"),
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
            "displayName": new GameText("Dungeon_Credits"),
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
            "displayName": new GameText("Dungeon_Credits|Flurbo_Edition"),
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
            "displayName": new GameText("Weapon_Enhancer"),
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
            "displayName": new GameText("Armor_Enhancer"),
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
            "displayName": new GameText("Jewelry_Enhancer"),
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
            "displayName": new GameText("Common_RNG|Item"),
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
            "displayName": new GameText("Poisoned_Leg"),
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
            "displayName": new GameText("Minced_Bluebeef"),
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
            "displayName": new GameText("Bloated_Cyst"),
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
            "displayName": new GameText("Floppy_Gizard"),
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
            "displayName": new GameText("Molted_Tail"),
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
            "displayName": new GameText("Decomposing_Skull"),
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
            "displayName": new GameText("Giant_Frog_Eye"),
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
            "displayName": new GameText("Eldritch_Ripcage"),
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
            "displayName": new GameText("Stardust"),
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
            "displayName": new GameText("Moondust"),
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
            "displayName": new GameText("Solardust"),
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
            "displayName": new GameText("Cooldust"),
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
            "displayName": new GameText("Novadust"),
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
            "displayName": new GameText("Angel_Wings"),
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
            "displayName": new GameText("Riftwalker_Wings"),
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
            "displayName": new GameText("Blooming_Vine"),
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
            "displayName": new GameText("Phoenix_Wings"),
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
            "displayName": new GameText("Giant_Nightshade"),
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
            "displayName": new GameText("Timeless|Watch"),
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
            "displayName": new GameText("Chains_of_the|Gilded_Vaultguard"),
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
            "displayName": new GameText("Dragonroll|Mantlepiece"),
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
            "displayName": new GameText("Easter_Egg|Backpack"),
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
            "displayName": new GameText("Beeg_Egg"),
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
            "displayName": new GameText("Crystal_Crescent"),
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
            "displayName": new GameText("Bladed_Rucksack"),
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
            "displayName": new GameText("Molten_Cloak"),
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
            "displayName": new GameText("Cobalt_Robe"),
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
            "displayName": new GameText("Abyssal_Robe"),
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
            "displayName": new GameText("Evergreen_Robe"),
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
            "displayName": new GameText("Silkshard_Robe"),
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
            "displayName": new GameText("Corsair_Uniform"),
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
            "displayName": new GameText("Bulwark_Armor"),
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
            "displayName": new GameText("Time_Traveler|Outfit"),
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
            "displayName": new GameText("Arctic_Furcoat"),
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
            "displayName": new GameText("Husky_Hat"),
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
            "displayName": new GameText("True_Crown"),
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
            "displayName": new GameText("Seal_Team|Skipper_Hat"),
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
            "displayName": new GameText("Time_Traveler|Top_Hat"),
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
            "displayName": new GameText("Giftmas_Tree"),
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
            "displayName": new GameText("Steam_Cap"),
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
            "displayName": new GameText("Big_Bunny"),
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
            "displayName": new GameText("Fluffy_Ramsy"),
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
            "displayName": new GameText("Giftmas_Snoozy|Cap"),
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
            "displayName": new GameText("Real_Civil|Engineer_Helmet"),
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
            "displayName": new GameText("Funny_Hat"),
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
            "displayName": new GameText("Corgi_Topper"),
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
            "displayName": new GameText("Borzoi_Topper"),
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
            "displayName": new GameText("Riftwalker|Nametag"),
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
            "displayName": new GameText("3rd_Anniversary|IdleOn_Nametag"),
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
            "displayName": new GameText("Nightshade|Nametag"),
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
            "displayName": new GameText("Timeless|Nametag"),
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
        new CodeGrantsBase("EquipmentNametag18", <CodeGrantsModel>{
            "item": "EquipmentNametag18",
            "displayName": new GameText("4th_Anniversary|IdleOn_Nametag"),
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
            "displayName": new GameText("Aethermoon|Nametag"),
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
        new CodeGrantsBase("EquipmentNametag21", <CodeGrantsModel>{
            "item": "EquipmentNametag21",
            "displayName": new GameText("Treasure|Nametag"),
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
            "displayName": new GameText("Reliquarium|Nametag"),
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
            "displayName": new GameText("Cropfall|Nametag"),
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
        new CodeGrantsBase("EquipmentNametag33", <CodeGrantsModel>{
            "item": "EquipmentNametag33",
            "displayName": new GameText("Pot_of_Gold|Nametag"),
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
            "displayName": new GameText("Emerald|Nametag"),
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
            "displayName": new GameText("5th_Anniversary|IdleOn_Nametag"),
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
            "displayName": new GameText("Wonderful_5th|Year_Nametag"),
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
            "displayName": new GameText("Grand_Egg|Nametag"),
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
            "displayName": new GameText("All_That_Glitters|Nametag"),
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
            "displayName": new GameText("Singed|Nametag"),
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
            "displayName": new GameText("Trash_Tuna|Nametag"),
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
            "displayName": new GameText("Island_Adventurer|Nametag"),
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
            "displayName": new GameText("Strung_Steamy"),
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
            "displayName": new GameText("Sanic_Ring"),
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
            "displayName": new GameText("Dune_Killer|Ring"),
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
            "displayName": new GameText("Equinox_Ring"),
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
            "displayName": new GameText("Power_Statue"),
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
            "displayName": new GameText("Ol_Reliable|Statue"),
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
            "displayName": new GameText("Exp_Book_Statue"),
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
            "displayName": new GameText("Anvil_Statue"),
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
            "displayName": new GameText("Cauldron_Statue"),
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
            "displayName": new GameText("Beholder_Statue"),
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
            "displayName": new GameText("Bullseye_Statue"),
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
            "displayName": new GameText("Box_Statue"),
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
            "displayName": new GameText("Twosoul_Statue"),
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
            "displayName": new GameText("EhExPee_Statue"),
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
            "displayName": new GameText("Seesaw_Statue"),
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
            "displayName": new GameText("Speed_Statue"),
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
            "displayName": new GameText("Pecunia_Statue"),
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
            "displayName": new GameText("Mutton_Statue"),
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
            "displayName": new GameText("Egg_Statue"),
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
            "displayName": new GameText("Battleaxe_Statue"),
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
            "displayName": new GameText("Spiral_Statue"),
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
            "displayName": new GameText("Boat_Statue"),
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
            "displayName": new GameText("Compost_Statue"),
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
            "displayName": new GameText("Stealth_Statue"),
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
            "displayName": new GameText("Essence_Statue"),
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
            "displayName": new GameText("Villager|Statue"),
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
            "displayName": new GameText("Mining_Statue"),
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
            "displayName": new GameText("Dragon_Warrior|Statue"),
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
            "displayName": new GameText("Spelunky|Statue"),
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
            "displayName": new GameText("Reef_Coral|Statue"),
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
            "displayName": new GameText("Feasty_Statue"),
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
            "displayName": new GameText("Health_Statue"),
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
            "displayName": new GameText("Kachow_Statue"),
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
            "displayName": new GameText("Lumberbob_Statue"),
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
            "displayName": new GameText("Thicc_Skin_Statue"),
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
            "displayName": new GameText("Oceanman_Statue"),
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
            "displayName": new GameText("Small_Experience|Balloon"),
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
            "displayName": new GameText("Goldfish"),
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
            "displayName": new GameText("Jellyfish"),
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
            "displayName": new GameText("Golden_Jam"),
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
            "displayName": new GameText("Golden_Hampter|Gummy_Candy"),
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
            "displayName": new GameText("Golden_Nigiri"),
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
            "displayName": new GameText("Golden_Dumpling"),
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
            "displayName": new GameText("Golden_Cake"),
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
            "displayName": new GameText("Golden_Saltwater|Taffy"),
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
            "displayName": new GameText("Golden_Sugar|Cookie"),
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
            "displayName": new GameText("Golden_Kebabs"),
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
            "displayName": new GameText("Golden_Meat_Pie"),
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
            "displayName": new GameText("Golden_Nomwich"),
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
            "displayName": new GameText("Golden_Ham"),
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
            "displayName": new GameText("Golden_Bread"),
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
            "displayName": new GameText("Golden_Ribs"),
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
            "displayName": new GameText("Golden_Cheese"),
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
            "displayName": new GameText("Golden_Grilled|Cheese_Nomwich"),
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
            "displayName": new GameText("Nomwich"),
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
            "displayName": new GameText("Marvelous_Obol|Stack"),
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
            "displayName": new GameText("Dungeon_Loot_Dice"),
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
            "displayName": new GameText("Sand_of_Time"),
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
            "displayName": new GameText("Funny_2hr_Feather"),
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
            "displayName": new GameText("Quality_Obol|Stack"),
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
            "displayName": new GameText("Statue_Coupon"),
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
            "displayName": new GameText("Spore_Cap"),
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
            "displayName": new GameText("Storage_Chest_5"),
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
            "displayName": new GameText("Garbage"),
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
            "displayName": new GameText("Bottle"),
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
            "displayName": new GameText("Forest_Villa_Key"),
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
            "displayName": new GameText("Efaunt's_Tomb_Key"),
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
            "displayName": new GameText("Chizoar's_Cavern|Key"),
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
            "displayName": new GameText("Keychain_Fragment"),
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
            "displayName": new GameText("Loot_Dice"),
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
            "displayName": new GameText("Mayonnaise_Bottle"),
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
            "displayName": new GameText("Krunk_Token"),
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
            "displayName": new GameText("TP_Pete_Token"),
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
            "displayName": new GameText("Toxic_Sludge"),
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
            "displayName": new GameText("Orblet"),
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
            "displayName": new GameText("Palm_Tree_Log"),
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
            "displayName": new GameText("Black_Pearl"),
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
            "displayName": new GameText("Holy_Pearl"),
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
            "displayName": new GameText("Divinity_Pearl"),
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
            "displayName": new GameText("Mob_Egg"),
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
            "displayName": new GameText("Platinum_Ore"),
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
            "displayName": new GameText("Gem"),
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
            "displayName": new GameText("Distilled_Water"),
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
            "displayName": new GameText("Dense_Water"),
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
            "displayName": new GameText("Aether_Fragment"),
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
            "displayName": new GameText("Spirit_Offering"),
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
            "displayName": new GameText("Arcane_Fragment"),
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
            "displayName": new GameText("Forest_Villas|Flyer_Thingy"),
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
            "displayName": new GameText("Zenith_Cluster"),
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
            "displayName": new GameText("Lucky_Candle"),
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
            "displayName": new GameText("Funny_2hr_Slice"),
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
            "displayName": new GameText("Glimmerwick|Candle"),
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
            "displayName": new GameText("Pet_Bonus_Token"),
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
            "displayName": new GameText("Skeleton_Key"),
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
            "displayName": new GameText("Broken_Mic"),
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
            "displayName": new GameText("Pre_Crime_Box"),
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
            "displayName": new GameText("Player_Rating|With_Letter_P"),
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
            "displayName": new GameText("Player_Rating|With_Letter_S"),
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
            "displayName": new GameText("Guild_Giftbox"),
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
            "displayName": new GameText("Egg_Capsule"),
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
            "displayName": new GameText("Goldegg_Capsule"),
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
            "displayName": new GameText("Sesame_Seed"),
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
            "displayName": new GameText("Elderly_Peanut"),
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
            "displayName": new GameText("Skull_Coin"),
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
            "displayName": new GameText("Coin"),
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
            "displayName": new GameText("Meat_Cube"),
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
            "displayName": new GameText("Sand_Pile"),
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
            "displayName": new GameText("Buried_Treasure"),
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
            "displayName": new GameText("Dootophone"),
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
            "displayName": new GameText("Signed_Contract"),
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
            "displayName": new GameText("2021_Giftmas_Box"),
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
            "displayName": new GameText("Skull"),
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
            "displayName": new GameText("Gem_Envelope"),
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
            "displayName": new GameText("Bottled_Wind"),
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
            "displayName": new GameText("Gaming_Fertilizer"),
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
            "displayName": new GameText("Rift_Tear"),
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
            "displayName": new GameText("Gold|Pocketwatch"),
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
            "displayName": new GameText("Compost_Bag"),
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
            "displayName": new GameText("Summoner_Stone"),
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
            "displayName": new GameText("Event_Point"),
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
            "displayName": new GameText("Blinding_Lantern"),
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
            "displayName": new GameText("Worship_Floppy|Disc"),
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
            "displayName": new GameText("Charred_Fragment"),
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
            "displayName": new GameText("Prisma_Bubble"),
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
            "displayName": new GameText("Parchment_of|Enchantment"),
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
            "displayName": new GameText("Parchment_of|Cease_and_Desist"),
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
            "displayName": new GameText("Leafy_Marble"),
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
            "displayName": new GameText("Sandy_Marble"),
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
            "displayName": new GameText("Frosty_Marble"),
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
            "displayName": new GameText("Sparkly_Marble"),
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
            "displayName": new GameText("Toasty_Marble"),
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
            "displayName": new GameText("Wispy_Marble"),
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
            "displayName": new GameText("Briny_Marble"),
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
            "displayName": new GameText("NoNotYety_Marble"),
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
            "displayName": new GameText("Post_Office_Box|Reseto_Magnifico"),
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
            "displayName": new GameText("Beginner_Recipe"),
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
            "displayName": new GameText("Novice_Recipe"),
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
            "displayName": new GameText("Apprentice_Recipe"),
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
            "displayName": new GameText("Forest_Soul"),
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
            "displayName": new GameText("Dune_Soul"),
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
            "displayName": new GameText("Rooted_Soul"),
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
            "displayName": new GameText("Frigid_Soul"),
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
            "displayName": new GameText("Squishy_Soul"),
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
            "displayName": new GameText("Oozie_Soul"),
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
            "displayName": new GameText("Breezy_Soul"),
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
            "displayName": new GameText("Deepsea_Soul"),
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
            "displayName": new GameText("Golden_Sixes|Stamp"),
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
            "displayName": new GameText("Stat_Wallstreet|Stamp"),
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
            "displayName": new GameText("Amplestample_Stamp"),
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
            "displayName": new GameText("Skelefish_Stamp"),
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
            "displayName": new GameText("Singulon"),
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
            "displayName": new GameText("Doubulon"),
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
            "displayName": new GameText("Verdon"),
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
            "displayName": new GameText("Bludon"),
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
            "displayName": new GameText("Massivon"),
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
            "displayName": new GameText("Aurion"),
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
            "displayName": new GameText("Special_Talent|Book"),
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
            "displayName": new GameText("Talent_Point|Tab_1"),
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
            "displayName": new GameText("Talent_Point|Tab_2"),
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
            "displayName": new GameText("Talent_Point|Tab_3"),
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
            "displayName": new GameText("Talent_Point|Tab_4"),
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
            "displayName": new GameText("Talent_Point|Special_Tab"),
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
            "displayName": new GameText("2_HR_Time_Candy"),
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
            "displayName": new GameText("4_HR_Time_Candy"),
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
            "displayName": new GameText("12_HR_Time_Candy"),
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
            "displayName": new GameText("24_HR_Time_Candy"),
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
            "displayName": new GameText("72_HR_Time_Candy"),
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
            "displayName": new GameText("Steamy_Time_Candy"),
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
            "displayName": new GameText("Cosmic_Time_Candy"),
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
            "displayName": new GameText("Colosseum_Ticket"),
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
            "displayName": new GameText("Broken_Weapon"),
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
            "displayName": new GameText("Dried_Paint_Blob"),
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
            "displayName": new GameText("Engraved_Bullet"),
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
            "displayName": new GameText("Wispy_Tree_Log"),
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
            "displayName": new GameText("Megalodon"),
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
            "displayName": new GameText("Beach_Bro"),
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
            "displayName": new GameText("Idle_Skiller"),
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
            "displayName": new GameText("Nine_Dart_Finish"),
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
            "displayName": new GameText("Club_Member"),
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
            "displayName": new GameText("Dice_Dynamo"),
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
            "displayName": new GameText("Original_Gamer"),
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
            "displayName": new GameText("Trailblazer"),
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
            "displayName": new GameText("Experience"),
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
