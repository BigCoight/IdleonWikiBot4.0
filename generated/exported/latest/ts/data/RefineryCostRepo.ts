import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ComponentModel } from '../model/componentModel';
import { GameText } from '../model/gameText';
import { RefineryCostModel } from '../model/refineryCostModel';

export class RefineryCostBase { constructor(public index: number, public data: RefineryCostModel) { } }



export const initRefineryCostRepo = () => {
    return [    
        new RefineryCostBase(0, <RefineryCostModel>{
            "name": new GameText("Refinery1"),
            "cost": [
                {
                    "item": "Grasslands1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Copper",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Redox_Salts")
        }),
        new RefineryCostBase(1, <RefineryCostModel>{
            "name": new GameText("Refinery2"),
            "cost": [
                {
                    "item": "Forest3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "ForestTree",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Explosive_Salts")
        }),
        new RefineryCostBase(2, <RefineryCostModel>{
            "name": new GameText("Refinery3"),
            "cost": [
                {
                    "item": "DesertA1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Fish1",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Bug1",
                    "quantity": 40,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Spontaneity_Salts")
        }),
        new RefineryCostBase(3, <RefineryCostModel>{
            "name": new GameText("Refinery4"),
            "cost": [
                {
                    "item": "SnowA1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Soul2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Critter3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Dioxide_Synthesis")
        }),
        new RefineryCostBase(4, <RefineryCostModel>{
            "name": new GameText("Refinery5"),
            "cost": [
                {
                    "item": "SnowB4",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Fish4",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Bug3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Critter4",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery4",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Purple_Salt")
        }),
        new RefineryCostBase(5, <RefineryCostModel>{
            "name": new GameText("Refinery6"),
            "cost": [
                {
                    "item": "SnowC4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "VoidBar",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Tree7",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Bug6",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Soul4",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery5",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Nullo_Salt")
        }),
        new RefineryCostBase(6, <RefineryCostModel>{
            "name": new GameText("Refinery7"),
            "cost": [
                {
                    "item": "SpiB2",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Soul7",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Critter11",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery6",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Crosslink_Salt")
        }),
        new RefineryCostBase(7, <RefineryCostModel>{
            "name": new GameText("Refinery8"),
            "cost": [
                {
                    "item": "w7A1",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Fish12",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Bug15",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "PrehistriumBar",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery7",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Propagated_Salt")
        }),
        new RefineryCostBase(8, <RefineryCostModel>{
            "name": new GameText("Refinery9"),
            "cost": [
                {
                    "item": "w7B10",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "FillerMaterial",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "FillerMaterial",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "FillerMaterial",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Soul8",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "Refinery8",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "displayName": new GameText("Anionic_Salt")
        })    
]
}
