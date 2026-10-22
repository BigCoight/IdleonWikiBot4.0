import { EventMinigamePrizeItemModel } from '../model/eventMinigamePrizeItemModel';
import { EventMinigamePrizeModel } from '../model/eventMinigamePrizeModel';

export class EventMinigamePrizeBase { constructor(public index: number, public data: EventMinigamePrizeModel) { } }



export const initEventMinigamePrizeFacts = () => {
    return [    
        new EventMinigamePrizeBase(0, <EventMinigamePrizeModel>{
            "index": 0,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 0,
            "test": "0==this._GenINFO[146]",
            "row": undefined,
            "accountSlots": {
                "310": 15
            },
            "items": [
                {
                    "item": "EquipmentNametag44",
                    "quantity": 1
                },
                {
                    "item": "Quest115",
                    "quantity": 10
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": "1.510%",
            "chance": 0.0151
        }),
        new EventMinigamePrizeBase(1, <EventMinigamePrizeModel>{
            "index": 1,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 1,
            "test": "1==this._GenINFO[146]",
            "row": undefined,
            "accountSlots": {
                "310": 9
            },
            "items": [
                {
                    "item": "EquipmentNametag9",
                    "quantity": 1
                },
                {
                    "item": "Quest115",
                    "quantity": 5
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": "2.706%",
            "chance": 0.02706
        }),
        new EventMinigamePrizeBase(2, <EventMinigamePrizeModel>{
            "index": 2,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 2,
            "test": "2==this._GenINFO[146]",
            "row": undefined,
            "accountSlots": {
                "310": 6
            },
            "items": [
                {
                    "item": "Quest115",
                    "quantity": 3
                },
                {
                    "item": "Quest120",
                    "quantity": 2
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": "8.002%",
            "chance": 0.08002000000000001
        }),
        new EventMinigamePrizeBase(3, <EventMinigamePrizeModel>{
            "index": 3,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 3,
            "test": "3==this._GenINFO[146]",
            "row": undefined,
            "accountSlots": {
                "310": 4
            },
            "items": [
                {
                    "item": "Quest115",
                    "quantity": 2
                },
                {
                    "item": "Quest120",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": "13.004%",
            "chance": 0.13004
        }),
        new EventMinigamePrizeBase(4, <EventMinigamePrizeModel>{
            "index": 4,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 4,
            "test": "4==this._GenINFO[146]",
            "row": undefined,
            "accountSlots": {
                "310": 2
            },
            "items": [
                {
                    "item": "Quest115",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": "24.000%",
            "chance": 0.24
        }),
        new EventMinigamePrizeBase(5, <EventMinigamePrizeModel>{
            "index": 5,
            "minigame": 0,
            "live": true,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 5,
            "test": undefined,
            "row": undefined,
            "accountSlots": {
                "310": 1
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": "50.778%",
            "chance": 0.50778
        }),
        new EventMinigamePrizeBase(6, <EventMinigamePrizeModel>{
            "index": 6,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 0,
            "test": "5555<=Math.ceil(i._DN3*i._DN4)",
            "row": 0,
            "accountSlots": {
                "310": 10,
                "324": 5
            },
            "items": [
                {
                    "item": "EquipmentNametag36",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(7, <EventMinigamePrizeModel>{
            "index": 7,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 1,
            "test": "3500<=Math.ceil(i._DN3*i._DN4)",
            "row": 1,
            "accountSlots": {
                "310": 7,
                "324": 3
            },
            "items": [
                {
                    "item": "EquipmentNametag35",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(8, <EventMinigamePrizeModel>{
            "index": 8,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 2,
            "test": "2e3<=Math.ceil(i._DN3*i._DN4)",
            "row": 2,
            "accountSlots": {
                "310": 4,
                "324": 2
            },
            "items": [
                {
                    "item": "EquipmentNametag18",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(9, <EventMinigamePrizeModel>{
            "index": 9,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 3,
            "test": "1250<=Math.ceil(i._DN3*i._DN4)",
            "row": 3,
            "accountSlots": {
                "310": 3,
                "324": 1
            },
            "items": [
                {
                    "item": "EquipmentNametag10",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(10, <EventMinigamePrizeModel>{
            "index": 10,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 4,
            "test": "750<=Math.ceil(i._DN3*i._DN4)",
            "row": 4,
            "accountSlots": {
                "310": 2,
                "75": 4000
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(11, <EventMinigamePrizeModel>{
            "index": 11,
            "minigame": 1,
            "live": false,
            "method": "_event_Events",
            "trigger": undefined,
            "tier": 5,
            "test": undefined,
            "row": 5,
            "accountSlots": {
                "310": 1,
                "75": 2000
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(12, <EventMinigamePrizeModel>{
            "index": 12,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 0,
            "test": "5==n",
            "row": 0,
            "accountSlots": {
                "310": 10,
                "75": 25000
            },
            "items": [
                {
                    "item": "EquipmentNametag33",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(13, <EventMinigamePrizeModel>{
            "index": 13,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 1,
            "test": "4==n",
            "row": 1,
            "accountSlots": {
                "310": 7,
                "75": 12500
            },
            "items": [
                {
                    "item": "EquipmentNametag34",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(14, <EventMinigamePrizeModel>{
            "index": 14,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 2,
            "test": "3==n",
            "row": 2,
            "accountSlots": {
                "310": 4
            },
            "items": [
                {
                    "item": "GfoodcouponS",
                    "quantity": 3000
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(15, <EventMinigamePrizeModel>{
            "index": 15,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 3,
            "test": "0==n",
            "row": 3,
            "accountSlots": {
                "310": 3,
                "75": 5000
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(16, <EventMinigamePrizeModel>{
            "index": 16,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 4,
            "test": "2==n",
            "row": 4,
            "accountSlots": {
                "310": 2
            },
            "items": [
                {
                    "item": "GfoodcouponS",
                    "quantity": 500
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(17, <EventMinigamePrizeModel>{
            "index": 17,
            "minigame": 3,
            "live": false,
            "method": "_event_7",
            "trigger": undefined,
            "tier": 5,
            "test": undefined,
            "row": 5,
            "accountSlots": {
                "310": 1,
                "75": 1000
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(18, <EventMinigamePrizeModel>{
            "index": 18,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 0,
            "test": "27<=c.asNumber(this._GenINFO[227])",
            "row": 0,
            "accountSlots": {
                "310": 10
            },
            "items": [
                {
                    "item": "EquipmentNametag41",
                    "quantity": 1
                }
            ],
            "ribbons": [
                16
            ],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(19, <EventMinigamePrizeModel>{
            "index": 19,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 1,
            "test": "24<=c.asNumber(this._GenINFO[227])",
            "row": 1,
            "accountSlots": {
                "310": 7
            },
            "items": [
                {
                    "item": "EquipmentNametag21",
                    "quantity": 1
                }
            ],
            "ribbons": [
                14
            ],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(20, <EventMinigamePrizeModel>{
            "index": 20,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 2,
            "test": "20<=c.asNumber(this._GenINFO[227])",
            "row": 2,
            "accountSlots": {
                "310": 4
            },
            "items": [
                {
                    "item": "Quest120",
                    "quantity": 2
                }
            ],
            "ribbons": [
                13
            ],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(21, <EventMinigamePrizeModel>{
            "index": 21,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 3,
            "test": "15<=c.asNumber(this._GenINFO[227])",
            "row": 3,
            "accountSlots": {
                "310": 3
            },
            "items": [
                {
                    "item": "Quest120",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(22, <EventMinigamePrizeModel>{
            "index": 22,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 4,
            "test": "9<=c.asNumber(this._GenINFO[227])",
            "row": 4,
            "accountSlots": {
                "310": 2,
                "75": 2000
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(23, <EventMinigamePrizeModel>{
            "index": 23,
            "minigame": 2,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "j",
            "tier": 5,
            "test": undefined,
            "row": 5,
            "accountSlots": {
                "310": 1
            },
            "items": [],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(24, <EventMinigamePrizeModel>{
            "index": 24,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 0,
            "test": "35<=this._GenINFO[271].length",
            "row": 0,
            "accountSlots": {
                "310": 10,
                "324": 5
            },
            "items": [
                {
                    "item": "EquipmentNametag42",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(25, <EventMinigamePrizeModel>{
            "index": 25,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 1,
            "test": "28<=this._GenINFO[271].length",
            "row": 1,
            "accountSlots": {
                "310": 7,
                "324": 2
            },
            "items": [
                {
                    "item": "Quest120",
                    "quantity": 2
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(26, <EventMinigamePrizeModel>{
            "index": 26,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 2,
            "test": "20<=this._GenINFO[271].length",
            "row": 2,
            "accountSlots": {
                "310": 4,
                "324": 1
            },
            "items": [
                {
                    "item": "Quest120",
                    "quantity": 1
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(27, <EventMinigamePrizeModel>{
            "index": 27,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 3,
            "test": "13<=this._GenINFO[271].length",
            "row": 3,
            "accountSlots": {
                "310": 3
            },
            "items": [
                {
                    "item": "Quest112",
                    "quantity": 12
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(28, <EventMinigamePrizeModel>{
            "index": 28,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 4,
            "test": "8<=this._GenINFO[271].length",
            "row": 4,
            "accountSlots": {
                "310": 2
            },
            "items": [
                {
                    "item": "GfoodcouponS",
                    "quantity": 2500
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        }),
        new EventMinigamePrizeBase(29, <EventMinigamePrizeModel>{
            "index": 29,
            "minigame": 4,
            "live": false,
            "method": "_customEvent_OwlStuffz",
            "trigger": "l",
            "tier": 5,
            "test": undefined,
            "row": 5,
            "accountSlots": {
                "310": 1
            },
            "items": [
                {
                    "item": "GfoodcouponS",
                    "quantity": 1000
                }
            ],
            "ribbons": [],
            "computed": [],
            "chanceShown": undefined,
            "chance": undefined
        })    
]
}
