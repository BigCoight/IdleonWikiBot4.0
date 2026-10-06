import { ArcadeGrantItemModel } from '../model/arcadeGrantItemModel';
import { ArcadeGrantModel } from '../model/arcadeGrantModel';

export class ArcadeGrantBase { constructor(public index: number, public data: ArcadeGrantModel) { } }



export const initArcadeGrantFacts = () => {
    return [    
        new ArcadeGrantBase(0, <ArcadeGrantModel>{
            "id": "a0",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": "d0"
        }),
        new ArcadeGrantBase(1, <ArcadeGrantModel>{
            "id": "a1",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": "d1"
        }),
        new ArcadeGrantBase(2, <ArcadeGrantModel>{
            "id": "a2",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": "d2"
        }),
        new ArcadeGrantBase(3, <ArcadeGrantModel>{
            "id": "a3",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": "d3"
        }),
        new ArcadeGrantBase(4, <ArcadeGrantModel>{
            "id": "a4",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": "PachiDice",
            "portal": undefined
        }),
        new ArcadeGrantBase(5, <ArcadeGrantModel>{
            "id": "a5",
            "items": [],
            "upper": undefined,
            "slots": [
                74
            ],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(6, <ArcadeGrantModel>{
            "id": "a7",
            "items": [],
            "upper": undefined,
            "slots": [
                75
            ],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(7, <ArcadeGrantModel>{
            "id": "a8",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": true,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(8, <ArcadeGrantModel>{
            "id": "a9",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [
                "ObolFragments"
            ],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(9, <ArcadeGrantModel>{
            "id": "a10",
            "items": [
                {
                    "item": "Timecandy1",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(10, <ArcadeGrantModel>{
            "id": "a11",
            "items": [
                {
                    "item": "Timecandy2",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(11, <ArcadeGrantModel>{
            "id": "a12",
            "items": [
                {
                    "item": "Timecandy3",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(12, <ArcadeGrantModel>{
            "id": "a13",
            "items": [
                {
                    "item": "Timecandy4",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(13, <ArcadeGrantModel>{
            "id": "a14",
            "items": [
                {
                    "item": "Timecandy6",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(14, <ArcadeGrantModel>{
            "id": "a15",
            "items": [
                {
                    "item": "Gfoodcoupon",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(15, <ArcadeGrantModel>{
            "id": "a16",
            "items": [],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": true,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(16, <ArcadeGrantModel>{
            "id": "a17",
            "items": [
                {
                    "item": "ItemsCoupon1",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(17, <ArcadeGrantModel>{
            "id": "a18",
            "items": [
                {
                    "item": "ItemsCoupon2",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(18, <ArcadeGrantModel>{
            "id": "a19",
            "items": [
                {
                    "item": "StampC4",
                    "qty": 1,
                    "below": undefined,
                    "chance": 0.08
                },
                {
                    "item": "StampC5",
                    "qty": 1,
                    "below": undefined,
                    "chance": 0.2
                },
                {
                    "item": "StampC8",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": 0.5539,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(19, <ArcadeGrantModel>{
            "id": "a20",
            "items": [
                {
                    "item": "ExpBalloon2",
                    "qty": 2,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(20, <ArcadeGrantModel>{
            "id": "a21",
            "items": [
                {
                    "item": "StonePremSTR",
                    "qty": 1,
                    "below": 0.35,
                    "chance": undefined
                },
                {
                    "item": "StonePremWIS",
                    "qty": 1,
                    "below": 0.37,
                    "chance": undefined
                },
                {
                    "item": "StonePremAGI",
                    "qty": 1,
                    "below": 0.39,
                    "chance": undefined
                },
                {
                    "item": "StonePremLUK",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": 0.41,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(21, <ArcadeGrantModel>{
            "id": "a22",
            "items": [
                {
                    "item": "EquipmentHats65",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(22, <ArcadeGrantModel>{
            "id": "a23",
            "items": [
                {
                    "item": "GemP9",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(23, <ArcadeGrantModel>{
            "id": "a24",
            "items": [
                {
                    "item": "GemP10",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(24, <ArcadeGrantModel>{
            "id": "a25",
            "items": [
                {
                    "item": "ExpBalloon3",
                    "qty": 3,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(25, <ArcadeGrantModel>{
            "id": "a26",
            "items": [
                {
                    "item": "CardPack2",
                    "qty": 1,
                    "below": 0.99,
                    "chance": undefined
                },
                {
                    "item": "CardPack3",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": 1,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(26, <ArcadeGrantModel>{
            "id": "a27",
            "items": [
                {
                    "item": "BallJoePickle",
                    "qty": 1,
                    "below": undefined,
                    "chance": undefined
                }
            ],
            "upper": undefined,
            "slots": [],
            "currencies": [],
            "gems": false,
            "money": false,
            "placed": undefined,
            "portal": undefined
        }),
        new ArcadeGrantBase(27, <ArcadeGrantModel>{
            "id": "a28",
            "items": [],
            "upper": undefined,
            "slots": [
                75,
                199
            ],
            "currencies": [],
            "gems": true,
            "money": false,
            "placed": undefined,
            "portal": undefined
        })    
]
}
