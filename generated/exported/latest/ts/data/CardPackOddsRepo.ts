import { SlotComparisonEnum } from '../enum/slotComparisonEnum';
import { CardPackOddsModel } from '../model/cardPackOddsModel';
import { CardPullModel } from '../model/cardPullModel';
import { PlayerStateChanceModel } from '../model/playerStateChanceModel';

export class CardPackOddsBase { constructor(public index: number, public data: CardPackOddsModel) { } }



export const initCardPackOddsRepo = () => {
    return [    
        new CardPackOddsBase(0, <CardPackOddsModel>{
            "item": "CardsA16",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(1, <CardPackOddsModel>{
            "item": "CardsA0",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 6,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(2, <CardPackOddsModel>{
            "item": "CardsA1",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(3, <CardPackOddsModel>{
            "item": "CardsA2",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 25,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(4, <CardPackOddsModel>{
            "item": "CardsA3",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 8,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 29,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(5, <CardPackOddsModel>{
            "item": "CardsA4",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 9,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 33,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(6, <CardPackOddsModel>{
            "item": "CardsA5",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 10,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(7, <CardPackOddsModel>{
            "item": "CardsA6",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(8, <CardPackOddsModel>{
            "item": "CardsA7",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(9, <CardPackOddsModel>{
            "item": "CardsA8",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(10, <CardPackOddsModel>{
            "item": "CardsA9",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(11, <CardPackOddsModel>{
            "item": "CardsA10",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(12, <CardPackOddsModel>{
            "item": "CardsA11",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(13, <CardPackOddsModel>{
            "item": "CardsA12",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(14, <CardPackOddsModel>{
            "item": "CardsA13",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(15, <CardPackOddsModel>{
            "item": "CardsA14",
            "category": "Blunder Hills",
            "chance": 0.03503125,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(16, <CardPackOddsModel>{
            "item": "CardsC1",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(17, <CardPackOddsModel>{
            "item": "CardsC2",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(18, <CardPackOddsModel>{
            "item": "CardsC3",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(19, <CardPackOddsModel>{
            "item": "CardsC4",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(20, <CardPackOddsModel>{
            "item": "CardsC5",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(21, <CardPackOddsModel>{
            "item": "CardsC6",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(22, <CardPackOddsModel>{
            "item": "CardsC7",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(23, <CardPackOddsModel>{
            "item": "CardsC8",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(24, <CardPackOddsModel>{
            "item": "CardsC9",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(25, <CardPackOddsModel>{
            "item": "CardsC10",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(26, <CardPackOddsModel>{
            "item": "CardsC11",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(27, <CardPackOddsModel>{
            "item": "CardsC12",
            "category": "Easy Resources",
            "chance": 0.029291666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.49999999999999994,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(28, <CardPackOddsModel>{
            "item": "CardsC16",
            "category": "Easy Resources",
            "chance": 0.03799999999999999,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5000000000000001,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15000000000000005,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(29, <CardPackOddsModel>{
            "item": "CardsZ14",
            "category": "Bosses",
            "chance": 0.004500000000000004,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "wolfB",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        }
                    ],
                    "chance": 0.04550000000000004
                }
            ],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(30, <CardPackOddsModel>{
            "item": "CardsZ0",
            "category": "Bosses",
            "chance": 0.015000000000000013,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "wolfB",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.015000000000000013
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.015000000000000013
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.015000000000000013
                }
            ],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(31, <CardPackOddsModel>{
            "item": "CardsZ1",
            "category": "Bosses",
            "chance": 0.017500000000000016,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "wolfB",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.017500000000000016
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.017500000000000016
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.017500000000000016
                }
            ],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(32, <CardPackOddsModel>{
            "item": "CardsZ2",
            "category": "Bosses",
            "chance": 0.013000000000000012,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.5,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.35,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.15,
                    "code": "_*Math.pow(2,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "wolfB",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.013000000000000012
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "wolfA",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.013000000000000012
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "wolfC",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.013000000000000012
                }
            ],
            "pack": "CardPack1",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.5,
                0.35,
                0.15
            ],
            "readsCards": [
                "wolfA",
                "wolfB",
                "wolfC"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(33, <CardPackOddsModel>{
            "item": "CardsB1",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(34, <CardPackOddsModel>{
            "item": "CardsB2",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(35, <CardPackOddsModel>{
            "item": "CardsB3",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(36, <CardPackOddsModel>{
            "item": "CardsB4",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(37, <CardPackOddsModel>{
            "item": "CardsB5",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(38, <CardPackOddsModel>{
            "item": "CardsB6",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(39, <CardPackOddsModel>{
            "item": "CardsB7",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(40, <CardPackOddsModel>{
            "item": "CardsB8",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(41, <CardPackOddsModel>{
            "item": "CardsB9",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(42, <CardPackOddsModel>{
            "item": "CardsB10",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(43, <CardPackOddsModel>{
            "item": "CardsB11",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(44, <CardPackOddsModel>{
            "item": "CardsB12",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(45, <CardPackOddsModel>{
            "item": "CardsB13",
            "category": "Yum-Yum Desert",
            "chance": 0.027438461538461537,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(46, <CardPackOddsModel>{
            "item": "CardsD1",
            "category": "Medium Resources",
            "chance": 0.045797402597402594,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(47, <CardPackOddsModel>{
            "item": "CardsD2",
            "category": "Medium Resources",
            "chance": 0.045797402597402594,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(48, <CardPackOddsModel>{
            "item": "CardsD3",
            "category": "Medium Resources",
            "chance": 0.045797402597402594,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(49, <CardPackOddsModel>{
            "item": "CardsD5",
            "category": "Medium Resources",
            "chance": 0.03434805194805195,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.29999999999999993,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(50, <CardPackOddsModel>{
            "item": "CardsD6",
            "category": "Medium Resources",
            "chance": 0.03434805194805195,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.29999999999999993,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(51, <CardPackOddsModel>{
            "item": "CardsD7",
            "category": "Medium Resources",
            "chance": 0.03434805194805195,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.29999999999999993,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(52, <CardPackOddsModel>{
            "item": "CardsD9",
            "category": "Medium Resources",
            "chance": 0.030054545454545452,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(53, <CardPackOddsModel>{
            "item": "CardsD10",
            "category": "Medium Resources",
            "chance": 0.030054545454545452,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(54, <CardPackOddsModel>{
            "item": "CardsD11",
            "category": "Medium Resources",
            "chance": 0.030054545454545452,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(55, <CardPackOddsModel>{
            "item": "CardsD16",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 11,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(56, <CardPackOddsModel>{
            "item": "CardsD17",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(57, <CardPackOddsModel>{
            "item": "CardsD18",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(58, <CardPackOddsModel>{
            "item": "CardsD19",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(59, <CardPackOddsModel>{
            "item": "CardsD20",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(60, <CardPackOddsModel>{
            "item": "CardsD21",
            "category": "Medium Resources",
            "chance": 0.030449999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(61, <CardPackOddsModel>{
            "item": "CardsZ15",
            "category": "Bosses",
            "chance": 0.005200000000000001,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 12,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 45,
                    "share": 0.26999999999999996,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 100,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        }
                    ],
                    "chance": 0.12480000000000001
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(62, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.006500000000000001,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 2,
                    "share": 0.29999999999999993,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.16999999999999998,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006500000000000001
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006500000000000001
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.006500000000000001
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(63, <CardPackOddsModel>{
            "item": "CardsZ0",
            "category": "Bosses",
            "chance": 0.019499999999999997,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26000000000000006,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.30000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2700000000000001,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019499999999999997
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019499999999999997
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.019499999999999997
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(64, <CardPackOddsModel>{
            "item": "CardsZ1",
            "category": "Bosses",
            "chance": 0.028600000000000004,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.26999999999999996,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.028600000000000004
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.028600000000000004
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.028600000000000004
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(65, <CardPackOddsModel>{
            "item": "CardsZ2",
            "category": "Bosses",
            "chance": 0.024700000000000003,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.25999999999999995,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29999999999999993,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16999999999999998,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.024700000000000003
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.024700000000000003
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.024700000000000003
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(66, <CardPackOddsModel>{
            "item": "CardsZ4",
            "category": "Bosses",
            "chance": 0.0091,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.26,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0091
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0091
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.0091
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(67, <CardPackOddsModel>{
            "item": "CardsZ6",
            "category": "Bosses",
            "chance": 0.006066666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.25999999999999995,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006066666666666667
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006066666666666667
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.006066666666666667
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(68, <CardPackOddsModel>{
            "item": "CardsZ5",
            "category": "Bosses",
            "chance": 0.012133333333333336,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.25999999999999995,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.012133333333333336
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.012133333333333336
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.012133333333333336
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(69, <CardPackOddsModel>{
            "item": "CardsZ7",
            "category": "Bosses",
            "chance": 0.006066666666666667,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.25999999999999995,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006066666666666667
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006066666666666667
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.006066666666666667
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(70, <CardPackOddsModel>{
            "item": "CardsZ3",
            "category": "Bosses",
            "chance": 0.012133333333333336,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.25999999999999995,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.3,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.27,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.17000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss2B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.012133333333333336
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss2A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.012133333333333336
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss2C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.012133333333333336
                }
            ],
            "pack": "CardPack2",
            "roll": 0,
            "passes": [
                0,
                1,
                2,
                3
            ],
            "borders": [
                0.26000000000000006,
                0.3,
                0.2700000000000001,
                0.17
            ],
            "readsCards": [
                "Boss2A",
                "Boss2B",
                "Boss2C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(71, <CardPackOddsModel>{
            "item": "CardsE0",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 12,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 45,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 100,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(72, <CardPackOddsModel>{
            "item": "CardsE1",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(73, <CardPackOddsModel>{
            "item": "CardsE2",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 14,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 53,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 118,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(74, <CardPackOddsModel>{
            "item": "CardsE3",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 15,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 57,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 127,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(75, <CardPackOddsModel>{
            "item": "CardsE4",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(76, <CardPackOddsModel>{
            "item": "CardsE5",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(77, <CardPackOddsModel>{
            "item": "CardsE6",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(78, <CardPackOddsModel>{
            "item": "CardsE7",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(79, <CardPackOddsModel>{
            "item": "CardsE8",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 18,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 69,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 154,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(80, <CardPackOddsModel>{
            "item": "CardsE9",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 18,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 69,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 154,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(81, <CardPackOddsModel>{
            "item": "CardsE10",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 18,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 69,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 154,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(82, <CardPackOddsModel>{
            "item": "CardsE11",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 18,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 69,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 154,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(83, <CardPackOddsModel>{
            "item": "CardsE12",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(84, <CardPackOddsModel>{
            "item": "CardsE13",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(85, <CardPackOddsModel>{
            "item": "CardsE14",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 21,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 81,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 181,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(86, <CardPackOddsModel>{
            "item": "CardsE15",
            "category": "Frostbite Tundra",
            "chance": 0.034312499999999996,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(87, <CardPackOddsModel>{
            "item": "CardsD4",
            "category": "Medium Resources",
            "chance": 0.027,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(88, <CardPackOddsModel>{
            "item": "CardsD8",
            "category": "Medium Resources",
            "chance": 0.027,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(89, <CardPackOddsModel>{
            "item": "CardsF2",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(90, <CardPackOddsModel>{
            "item": "CardsF3",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 4,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(91, <CardPackOddsModel>{
            "item": "CardsF4",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(92, <CardPackOddsModel>{
            "item": "CardsF5",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(93, <CardPackOddsModel>{
            "item": "CardsF6",
            "category": "Hard Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(94, <CardPackOddsModel>{
            "item": "CardsF7",
            "category": "Hard Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 7,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 25,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 55,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(95, <CardPackOddsModel>{
            "item": "CardsF8",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(96, <CardPackOddsModel>{
            "item": "CardsF9",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(97, <CardPackOddsModel>{
            "item": "CardsF10",
            "category": "Medium Resources",
            "chance": 0.02772,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(98, <CardPackOddsModel>{
            "item": "CardsF17",
            "category": "Hard Resources",
            "chance": 0.023760000000000003,
            "pulls": [
                {
                    "cards": 8,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 29,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 64,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(99, <CardPackOddsModel>{
            "item": "CardsF18",
            "category": "Hard Resources",
            "chance": 0.023760000000000003,
            "pulls": [
                {
                    "cards": 10,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 82,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(100, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.0019801980198019794,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        }
                    ],
                    "chance": 0.09801980198019798
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(101, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.0019801980198019794,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0019801980198019794
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0019801980198019794
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.0019801980198019794
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(102, <CardPackOddsModel>{
            "item": "CardsZ0",
            "category": "Bosses",
            "chance": 0.0019801980198019794,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0019801980198019794
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0019801980198019794
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.0019801980198019794
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(103, <CardPackOddsModel>{
            "item": "CardsZ1",
            "category": "Bosses",
            "chance": 0.0029702970297029695,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0029702970297029695
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0029702970297029695
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.0029702970297029695
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(104, <CardPackOddsModel>{
            "item": "CardsZ2",
            "category": "Bosses",
            "chance": 0.004950495049504949,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.004950495049504949
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.004950495049504949
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.004950495049504949
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(105, <CardPackOddsModel>{
            "item": "CardsZ3",
            "category": "Bosses",
            "chance": 0.003960396039603959,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.003960396039603959
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.003960396039603959
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.003960396039603959
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(106, <CardPackOddsModel>{
            "item": "CardsZ4",
            "category": "Bosses",
            "chance": 0.008910891089108908,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.008910891089108908
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.008910891089108908
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.008910891089108908
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(107, <CardPackOddsModel>{
            "item": "CardsZ5",
            "category": "Bosses",
            "chance": 0.017821782178217817,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.017821782178217817
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.017821782178217817
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.017821782178217817
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(108, <CardPackOddsModel>{
            "item": "CardsZ6",
            "category": "Bosses",
            "chance": 0.018811881188118804,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.018811881188118804
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.018811881188118804
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.018811881188118804
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(109, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.006930693069306929,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006930693069306929
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006930693069306929
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.006930693069306929
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(110, <CardPackOddsModel>{
            "item": "CardsZ7",
            "category": "Bosses",
            "chance": 0.011881188118811878,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.011881188118811878
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.011881188118811878
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.011881188118811878
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(111, <CardPackOddsModel>{
            "item": "CardsZ8",
            "category": "Bosses",
            "chance": 0.010891089108910889,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.010891089108910889
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.010891089108910889
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.010891089108910889
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(112, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.006930693069306929,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006930693069306929
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.006930693069306929
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.006930693069306929
                }
            ],
            "pack": "CardPack3",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(113, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.019801980198019802,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        }
                    ],
                    "chance": 0.9801980198019804
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(114, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.019801980198019802,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019801980198019802
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019801980198019802
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.019801980198019802
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(115, <CardPackOddsModel>{
            "item": "CardsZ0",
            "category": "Bosses",
            "chance": 0.019801980198019802,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019801980198019802
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.019801980198019802
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.019801980198019802
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(116, <CardPackOddsModel>{
            "item": "CardsZ1",
            "category": "Bosses",
            "chance": 0.0297029702970297,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0297029702970297
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.0297029702970297
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.0297029702970297
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(117, <CardPackOddsModel>{
            "item": "CardsZ2",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.04950495049504951
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.04950495049504951
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.04950495049504951
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(118, <CardPackOddsModel>{
            "item": "CardsZ3",
            "category": "Bosses",
            "chance": 0.039603960396039604,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.039603960396039604
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.039603960396039604
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.039603960396039604
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(119, <CardPackOddsModel>{
            "item": "CardsZ4",
            "category": "Bosses",
            "chance": 0.08910891089108912,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.08910891089108912
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.08910891089108912
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.08910891089108912
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(120, <CardPackOddsModel>{
            "item": "CardsZ5",
            "category": "Bosses",
            "chance": 0.17821782178217824,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.17821782178217824
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.17821782178217824
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.17821782178217824
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(121, <CardPackOddsModel>{
            "item": "CardsZ6",
            "category": "Bosses",
            "chance": 0.18811881188118812,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.18811881188118812
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.18811881188118812
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.18811881188118812
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(122, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.06930693069306933,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.06930693069306933
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.06930693069306933
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.06930693069306933
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(123, <CardPackOddsModel>{
            "item": "CardsZ7",
            "category": "Bosses",
            "chance": 0.1188118811881188,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.1188118811881188
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.1188118811881188
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.1188118811881188
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(124, <CardPackOddsModel>{
            "item": "CardsZ8",
            "category": "Bosses",
            "chance": 0.10891089108910892,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.10891089108910892
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.10891089108910892
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.10891089108910892
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(125, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.06930693069306933,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.Above,
                            "level": 2
                        },
                        {
                            "card": "Boss3B",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.06930693069306933
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 4
                        },
                        {
                            "card": "Boss3A",
                            "comparison": SlotComparisonEnum.AtMost,
                            "level": 2
                        }
                    ],
                    "chance": 0.06930693069306933
                },
                {
                    "accountTests": [],
                    "cardTests": [
                        {
                            "card": "Boss3C",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 4
                        }
                    ],
                    "chance": 0.06930693069306933
                }
            ],
            "pack": "CardPack3",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [
                "Boss3A",
                "Boss3B",
                "Boss3C"
            ],
            "readsSlots": []
        }),
        new CardPackOddsBase(126, <CardPackOddsModel>{
            "item": "CardsX0",
            "category": "Dungeons",
            "chance": 0.15,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(127, <CardPackOddsModel>{
            "item": "CardsX17",
            "category": "Dungeons",
            "chance": 0.04,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 9,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 33,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(128, <CardPackOddsModel>{
            "item": "CardsX1",
            "category": "Dungeons",
            "chance": 0.1,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.3499999999999999,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(129, <CardPackOddsModel>{
            "item": "CardsX2",
            "category": "Dungeons",
            "chance": 0.11999999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(130, <CardPackOddsModel>{
            "item": "CardsX14",
            "category": "Dungeons",
            "chance": 0.1,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.3499999999999999,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(131, <CardPackOddsModel>{
            "item": "CardsX22",
            "category": "Dungeons",
            "chance": 0.029999999999999995,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 3
                        }
                    ],
                    "chance": 0.11499999999999999
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(132, <CardPackOddsModel>{
            "item": "CardsX15",
            "category": "Dungeons",
            "chance": 0.07,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.017500000000000005
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.017500000000000005
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(133, <CardPackOddsModel>{
            "item": "CardsX6",
            "category": "Dungeons",
            "chance": 0.08,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.02
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.02
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(134, <CardPackOddsModel>{
            "item": "CardsX9",
            "category": "Dungeons",
            "chance": 0.08,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.02
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.02
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(135, <CardPackOddsModel>{
            "item": "CardsX7",
            "category": "Dungeons",
            "chance": 0.08,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.02
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.02
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(136, <CardPackOddsModel>{
            "item": "CardsX16",
            "category": "Dungeons",
            "chance": 0.06,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.014999999999999998
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.014999999999999998
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(137, <CardPackOddsModel>{
            "item": "CardsX8",
            "category": "Dungeons",
            "chance": 0.049999999999999996,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000007,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.0125
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.0125
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(138, <CardPackOddsModel>{
            "item": "CardsX10",
            "category": "Dungeons",
            "chance": 0.04,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.01
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.01
                }
            ],
            "pack": "CardPack4",
            "roll": 0,
            "passes": [
                0,
                1
            ],
            "borders": [
                0.35000000000000003,
                0.29,
                0.2,
                0.16
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(139, <CardPackOddsModel>{
            "item": "CardsX18",
            "category": "Dungeons",
            "chance": 0.054868,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.15999999999999998,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(140, <CardPackOddsModel>{
            "item": "CardsX19",
            "category": "Dungeons",
            "chance": 0.039903999999999995,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(141, <CardPackOddsModel>{
            "item": "CardsX20",
            "category": "Dungeons",
            "chance": 0.029927999999999996,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.19999999999999998,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(142, <CardPackOddsModel>{
            "item": "CardsX3",
            "category": "Dungeons",
            "chance": 0.07327199999999999,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(143, <CardPackOddsModel>{
            "item": "CardsX4",
            "category": "Dungeons",
            "chance": 0.051901,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.15999999999999998,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(144, <CardPackOddsModel>{
            "item": "CardsX21",
            "category": "Dungeons",
            "chance": 0.027476999999999998,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.19999999999999998,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGR4",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 3
                        }
                    ],
                    "chance": 0.076325
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(145, <CardPackOddsModel>{
            "item": "CardsX5",
            "category": "Dungeons",
            "chance": 0.03663599999999999,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.2900000000000001,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGR4",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.018317999999999997
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.018317999999999997
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(146, <CardPackOddsModel>{
            "item": "CardsX11",
            "category": "Dungeons",
            "chance": 0.051901,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.15999999999999998,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGR4",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.0259505
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.0259505
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(147, <CardPackOddsModel>{
            "item": "CardsX12",
            "category": "Dungeons",
            "chance": 0.03968899999999999,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.20000000000000007,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16000000000000006,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGR4",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.019844499999999998
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.019844499999999998
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(148, <CardPackOddsModel>{
            "item": "CardsX13",
            "category": "Dungeons",
            "chance": 0.024424,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.19999999999999998,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGR4",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.012211999999999999
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.012211999999999999
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(149, <CardPackOddsModel>{
            "item": "CardsX0",
            "category": "Dungeons",
            "chance": 0.0855,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.19999999999999998,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(150, <CardPackOddsModel>{
            "item": "CardsX17",
            "category": "Dungeons",
            "chance": 0.022800000000000004,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.3499999999999999,
                    "code": undefined
                },
                {
                    "cards": 9,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 33,
                    "share": 0.19999999999999998,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(151, <CardPackOddsModel>{
            "item": "CardsX1",
            "category": "Dungeons",
            "chance": 0.05700000000000001,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.3499999999999999,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(152, <CardPackOddsModel>{
            "item": "CardsX2",
            "category": "Dungeons",
            "chance": 0.06839999999999999,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(153, <CardPackOddsModel>{
            "item": "CardsX14",
            "category": "Dungeons",
            "chance": 0.05700000000000001,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.3499999999999999,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.2899999999999999,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(154, <CardPackOddsModel>{
            "item": "CardsX22",
            "category": "Dungeons",
            "chance": 0.017099999999999997,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.Below,
                            "level": 3
                        }
                    ],
                    "chance": 0.06555000000000001
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(155, <CardPackOddsModel>{
            "item": "CardsX15",
            "category": "Dungeons",
            "chance": 0.039900000000000005,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 4,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.009975000000000001
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.009975000000000001
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(156, <CardPackOddsModel>{
            "item": "CardsX6",
            "category": "Dungeons",
            "chance": 0.0456,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.011400000000000002
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.011400000000000002
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(157, <CardPackOddsModel>{
            "item": "CardsX9",
            "category": "Dungeons",
            "chance": 0.0456,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.011400000000000002
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.011400000000000002
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(158, <CardPackOddsModel>{
            "item": "CardsX7",
            "category": "Dungeons",
            "chance": 0.0456,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.011400000000000002
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.011400000000000002
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(159, <CardPackOddsModel>{
            "item": "CardsX16",
            "category": "Dungeons",
            "chance": 0.034199999999999994,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35000000000000003,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000004,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.008549999999999999
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.008549999999999999
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(160, <CardPackOddsModel>{
            "item": "CardsX8",
            "category": "Dungeons",
            "chance": 0.0285,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.20000000000000007,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.007125000000000001
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.007125000000000001
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(161, <CardPackOddsModel>{
            "item": "CardsX10",
            "category": "Dungeons",
            "chance": 0.0228,
            "pulls": [
                {
                    "cards": 1,
                    "share": 0.35,
                    "code": undefined
                },
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.2,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.16000000000000003,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.Above,
                            "value": 10000
                        }
                    ],
                    "cardTests": [
                        {
                            "card": "frogGG",
                            "comparison": SlotComparisonEnum.AtLeast,
                            "level": 3
                        }
                    ],
                    "chance": 0.005700000000000001
                },
                {
                    "accountTests": [
                        {
                            "slot": 71,
                            "comparison": SlotComparisonEnum.AtMost,
                            "value": 10000
                        }
                    ],
                    "cardTests": [],
                    "chance": 0.005700000000000001
                }
            ],
            "pack": "CardPack4",
            "roll": 2,
            "passes": [
                2
            ],
            "borders": [
                0.35,
                0.2899999999999999,
                0.2,
                0.15999999999999998
            ],
            "readsCards": [
                "frogGG",
                "frogGR4"
            ],
            "readsSlots": [
                71
            ]
        }),
        new CardPackOddsBase(162, <CardPackOddsModel>{
            "item": "CardsG1",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(163, <CardPackOddsModel>{
            "item": "CardsG2",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 18,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 69,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 154,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(164, <CardPackOddsModel>{
            "item": "CardsG3",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 19,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 163,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(165, <CardPackOddsModel>{
            "item": "CardsG4",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 20,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 77,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 172,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(166, <CardPackOddsModel>{
            "item": "CardsG5",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 22,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 85,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 190,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(167, <CardPackOddsModel>{
            "item": "CardsG6",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 21,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 81,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 181,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(168, <CardPackOddsModel>{
            "item": "CardsG7",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 23,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 89,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 199,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(169, <CardPackOddsModel>{
            "item": "CardsG8",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 24,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 93,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 208,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(170, <CardPackOddsModel>{
            "item": "CardsG9",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 25,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 97,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 217,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(171, <CardPackOddsModel>{
            "item": "CardsG10",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 27,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 105,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 235,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(172, <CardPackOddsModel>{
            "item": "CardsG11",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 28,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 244,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(173, <CardPackOddsModel>{
            "item": "CardsG12",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 29,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 113,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 253,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(174, <CardPackOddsModel>{
            "item": "CardsG13",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 31,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 121,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 271,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(175, <CardPackOddsModel>{
            "item": "CardsG14",
            "category": "Hyperion Nebula",
            "chance": 0.04821428571428571,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.3600000000000001,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(176, <CardPackOddsModel>{
            "item": "CardsD4",
            "category": "Medium Resources",
            "chance": 0.009,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(177, <CardPackOddsModel>{
            "item": "CardsD8",
            "category": "Medium Resources",
            "chance": 0.018,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(178, <CardPackOddsModel>{
            "item": "CardsF11",
            "category": "Hard Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(179, <CardPackOddsModel>{
            "item": "CardsF12",
            "category": "Medium Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(180, <CardPackOddsModel>{
            "item": "CardsF13",
            "category": "Medium Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(181, <CardPackOddsModel>{
            "item": "CardsF14",
            "category": "Medium Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(182, <CardPackOddsModel>{
            "item": "CardsF15",
            "category": "Hard Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(183, <CardPackOddsModel>{
            "item": "CardsF16",
            "category": "Hard Resources",
            "chance": 0.0176088,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(184, <CardPackOddsModel>{
            "item": "CardsF19",
            "category": "Hard Resources",
            "chance": 0.015301440000000003,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(185, <CardPackOddsModel>{
            "item": "CardsF20",
            "category": "Medium Resources",
            "chance": 0.015301440000000003,
            "pulls": [
                {
                    "cards": 9,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 33,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(186, <CardPackOddsModel>{
            "item": "CardsF21",
            "category": "Medium Resources",
            "chance": 0.015301440000000003,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(187, <CardPackOddsModel>{
            "item": "CardsF22",
            "category": "Medium Resources",
            "chance": 0.015301440000000003,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(188, <CardPackOddsModel>{
            "item": "CardsF23",
            "category": "Medium Resources",
            "chance": 0.015301440000000003,
            "pulls": [
                {
                    "cards": 11,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 41,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 91,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(189, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.009999999999999997,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(190, <CardPackOddsModel>{
            "item": "CardsZ7",
            "category": "Bosses",
            "chance": 0.01714285714285714,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(191, <CardPackOddsModel>{
            "item": "CardsZ8",
            "category": "Bosses",
            "chance": 0.015714285714285712,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(192, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.01428571428571428,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(193, <CardPackOddsModel>{
            "item": "CardsZ10",
            "category": "Bosses",
            "chance": 0.02285714285714285,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(194, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.00714285714285714,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(195, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.0057142857142857125,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36000000000000004,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(196, <CardPackOddsModel>{
            "item": "CardsZ11",
            "category": "Bosses",
            "chance": 0.00714285714285714,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35000000000000003,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29000000000000004,
                0.35,
                0.3600000000000001
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(197, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.1,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.3499999999999999,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.35999999999999993,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(198, <CardPackOddsModel>{
            "item": "CardsZ7",
            "category": "Bosses",
            "chance": 0.17142857142857143,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(199, <CardPackOddsModel>{
            "item": "CardsZ8",
            "category": "Bosses",
            "chance": 0.15714285714285714,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(200, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.14285714285714285,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(201, <CardPackOddsModel>{
            "item": "CardsZ10",
            "category": "Bosses",
            "chance": 0.22857142857142856,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(202, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.07142857142857142,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(203, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.05714285714285714,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(204, <CardPackOddsModel>{
            "item": "CardsZ11",
            "category": "Bosses",
            "chance": 0.07142857142857142,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "_*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "_*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "_*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack5",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29,
                0.3499999999999999,
                0.35999999999999993
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(205, <CardPackOddsModel>{
            "item": "CardsH1",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 26,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 101,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 226,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(206, <CardPackOddsModel>{
            "item": "CardsH2",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 29,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 113,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 253,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(207, <CardPackOddsModel>{
            "item": "CardsH3",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 33,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 129,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 289,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(208, <CardPackOddsModel>{
            "item": "CardsH4",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 36,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 141,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 316,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(209, <CardPackOddsModel>{
            "item": "CardsH5",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 46,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 181,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 406,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(210, <CardPackOddsModel>{
            "item": "CardsH6",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 49,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 193,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 433,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(211, <CardPackOddsModel>{
            "item": "CardsH7",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 53,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 209,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 469,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(212, <CardPackOddsModel>{
            "item": "CardsH8",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 61,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 241,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 541,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(213, <CardPackOddsModel>{
            "item": "CardsH9",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 66,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 261,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 586,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(214, <CardPackOddsModel>{
            "item": "CardsH10",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 71,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 281,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 631,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(215, <CardPackOddsModel>{
            "item": "CardsH11",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 76,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 301,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 676,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(216, <CardPackOddsModel>{
            "item": "CardsH12",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 81,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 321,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 721,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(217, <CardPackOddsModel>{
            "item": "CardsH13",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 101,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 401,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 901,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(218, <CardPackOddsModel>{
            "item": "CardsH14",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(219, <CardPackOddsModel>{
            "item": "CardsH15",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 5001,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 20001,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 45001,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(220, <CardPackOddsModel>{
            "item": "CardsH16",
            "category": "Smolderin' Plateau",
            "chance": 0.03924375,
            "pulls": [
                {
                    "cards": 10001,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 40001,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 90001,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(221, <CardPackOddsModel>{
            "item": "CardsF24",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(222, <CardPackOddsModel>{
            "item": "CardsF25",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(223, <CardPackOddsModel>{
            "item": "CardsF26",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(224, <CardPackOddsModel>{
            "item": "CardsF27",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(225, <CardPackOddsModel>{
            "item": "CardsF28",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 8,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 29,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 64,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(226, <CardPackOddsModel>{
            "item": "CardsF29",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(227, <CardPackOddsModel>{
            "item": "CardsF30",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(228, <CardPackOddsModel>{
            "item": "CardsF31",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 19,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 163,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(229, <CardPackOddsModel>{
            "item": "CardsF32",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 25,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 97,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 217,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(230, <CardPackOddsModel>{
            "item": "CardsF33",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 31,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 121,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 271,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(231, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.0008910891089108908,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(232, <CardPackOddsModel>{
            "item": "CardsZ15",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 12,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 45,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 100,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(233, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(234, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(235, <CardPackOddsModel>{
            "item": "CardsZ10",
            "category": "Bosses",
            "chance": 0.006237623762376236,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(236, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.006237623762376236,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(237, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.008910891089108907,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(238, <CardPackOddsModel>{
            "item": "CardsZ11",
            "category": "Bosses",
            "chance": 0.01158415841584158,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(239, <CardPackOddsModel>{
            "item": "CardsZ18",
            "category": "Bosses",
            "chance": 0.02049504950495049,
            "pulls": [
                {
                    "cards": 4,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(240, <CardPackOddsModel>{
            "item": "CardsZ19",
            "category": "Bosses",
            "chance": 0.014257425742574253,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(241, <CardPackOddsModel>{
            "item": "CardsZ20",
            "category": "Bosses",
            "chance": 0.008019801980198017,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35,
                0.36
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(242, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.0099009900990099,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(243, <CardPackOddsModel>{
            "item": "CardsZ15",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 12,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 45,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 100,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(244, <CardPackOddsModel>{
            "item": "CardsZ9",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(245, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(246, <CardPackOddsModel>{
            "item": "CardsZ10",
            "category": "Bosses",
            "chance": 0.0693069306930693,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(247, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.0693069306930693,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(248, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.09900990099009901,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(249, <CardPackOddsModel>{
            "item": "CardsZ11",
            "category": "Bosses",
            "chance": 0.12871287128712872,
            "pulls": [
                {
                    "cards": 3,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 9,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 19,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(250, <CardPackOddsModel>{
            "item": "CardsZ18",
            "category": "Bosses",
            "chance": 0.22772277227722773,
            "pulls": [
                {
                    "cards": 4,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(251, <CardPackOddsModel>{
            "item": "CardsZ19",
            "category": "Bosses",
            "chance": 0.1584158415841584,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(252, <CardPackOddsModel>{
            "item": "CardsZ20",
            "category": "Bosses",
            "chance": 0.0891089108910891,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack6",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(253, <CardPackOddsModel>{
            "item": "CardsI1",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 51,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 201,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 451,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(254, <CardPackOddsModel>{
            "item": "CardsI2",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 61,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 241,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 541,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(255, <CardPackOddsModel>{
            "item": "CardsI3",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 76,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 301,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 676,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(256, <CardPackOddsModel>{
            "item": "CardsI4",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 86,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 341,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 766,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(257, <CardPackOddsModel>{
            "item": "CardsI5",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 101,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 401,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 901,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(258, <CardPackOddsModel>{
            "item": "CardsI6",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 151,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 601,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 1351,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(259, <CardPackOddsModel>{
            "item": "CardsI7",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 171,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 681,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 1531,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(260, <CardPackOddsModel>{
            "item": "CardsI8",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 201,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 801,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 1801,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(261, <CardPackOddsModel>{
            "item": "CardsI9",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 251,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 1001,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 2251,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(262, <CardPackOddsModel>{
            "item": "CardsI10",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 401,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 1601,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 3601,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(263, <CardPackOddsModel>{
            "item": "CardsI11",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 501,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 2001,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 4501,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(264, <CardPackOddsModel>{
            "item": "CardsI12",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 901,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 3601,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 8101,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(265, <CardPackOddsModel>{
            "item": "CardsI13",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 1301,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 5201,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 11701,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(266, <CardPackOddsModel>{
            "item": "CardsI14",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 2501,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 10001,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 22501,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(267, <CardPackOddsModel>{
            "item": "CardsI15",
            "category": "Spirited Valley",
            "chance": 0.041859999999999994,
            "pulls": [
                {
                    "cards": 5001,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 20001,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 45001,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(268, <CardPackOddsModel>{
            "item": "CardsF30",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(269, <CardPackOddsModel>{
            "item": "CardsF31",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 19,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 73,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 163,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(270, <CardPackOddsModel>{
            "item": "CardsF32",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 25,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 97,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 217,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(271, <CardPackOddsModel>{
            "item": "CardsF33",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 31,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 121,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 271,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(272, <CardPackOddsModel>{
            "item": "CardsF34",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(273, <CardPackOddsModel>{
            "item": "CardsF35",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(274, <CardPackOddsModel>{
            "item": "CardsF36",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 8,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 29,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 64,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(275, <CardPackOddsModel>{
            "item": "CardsF37",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(276, <CardPackOddsModel>{
            "item": "CardsF38",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 16,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 61,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 136,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(277, <CardPackOddsModel>{
            "item": "CardsF39",
            "category": "Hard Resources",
            "chance": 0.02821,
            "pulls": [
                {
                    "cards": 401,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 1601,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 3601,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(278, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.0008910891089108908,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(279, <CardPackOddsModel>{
            "item": "CardsZ6",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(280, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(281, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.004455445544554453,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(282, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.006237623762376236,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(283, <CardPackOddsModel>{
            "item": "CardsZ19",
            "category": "Bosses",
            "chance": 0.006237623762376236,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(284, <CardPackOddsModel>{
            "item": "CardsZ18",
            "category": "Bosses",
            "chance": 0.008910891089108907,
            "pulls": [
                {
                    "cards": 4,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(285, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.01158415841584158,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(286, <CardPackOddsModel>{
            "item": "CardsZ21",
            "category": "Bosses",
            "chance": 0.02049504950495049,
            "pulls": [
                {
                    "cards": 7,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 25,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 55,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(287, <CardPackOddsModel>{
            "item": "CardsZ22",
            "category": "Bosses",
            "chance": 0.014257425742574253,
            "pulls": [
                {
                    "cards": 10,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 82,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(288, <CardPackOddsModel>{
            "item": "CardsZ23",
            "category": "Bosses",
            "chance": 0.008019801980198017,
            "pulls": [
                {
                    "cards": 14,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 53,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 118,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 0,
            "passes": [
                0,
                1,
                2
            ],
            "borders": [
                0.29,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(289, <CardPackOddsModel>{
            "item": "CardsA15",
            "category": "Bosses",
            "chance": 0.0099009900990099,
            "pulls": [
                {
                    "cards": 2,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 5,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 10,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(290, <CardPackOddsModel>{
            "item": "CardsZ6",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 2.5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 7,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 14.5,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(291, <CardPackOddsModel>{
            "item": "CardsZ12",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(292, <CardPackOddsModel>{
            "item": "CardsZ16",
            "category": "Bosses",
            "chance": 0.04950495049504951,
            "pulls": [
                {
                    "cards": 13,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 49,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 109,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(293, <CardPackOddsModel>{
            "item": "CardsZ13",
            "category": "Bosses",
            "chance": 0.0693069306930693,
            "pulls": [
                {
                    "cards": 6,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 21,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 46,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(294, <CardPackOddsModel>{
            "item": "CardsZ19",
            "category": "Bosses",
            "chance": 0.0693069306930693,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(295, <CardPackOddsModel>{
            "item": "CardsZ18",
            "category": "Bosses",
            "chance": 0.09900990099009901,
            "pulls": [
                {
                    "cards": 4,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 13,
                    "share": 0.3499999999999999,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 28,
                    "share": 0.35999999999999993,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(296, <CardPackOddsModel>{
            "item": "CardsZ17",
            "category": "Bosses",
            "chance": 0.12871287128712872,
            "pulls": [
                {
                    "cards": 5,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 17,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(297, <CardPackOddsModel>{
            "item": "CardsZ21",
            "category": "Bosses",
            "chance": 0.22772277227722773,
            "pulls": [
                {
                    "cards": 7,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 25,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 55,
                    "share": 0.36,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(298, <CardPackOddsModel>{
            "item": "CardsZ22",
            "category": "Bosses",
            "chance": 0.1584158415841584,
            "pulls": [
                {
                    "cards": 10,
                    "share": 0.29000000000000004,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 37,
                    "share": 0.35000000000000003,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 82,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        }),
        new CardPackOddsBase(299, <CardPackOddsModel>{
            "item": "CardsZ23",
            "category": "Bosses",
            "chance": 0.0891089108910891,
            "pulls": [
                {
                    "cards": 14,
                    "share": 0.29,
                    "code": "t*Math.pow(1,2)+1"
                },
                {
                    "cards": 53,
                    "share": 0.35,
                    "code": "t*Math.pow(2,2)+1"
                },
                {
                    "cards": 118,
                    "share": 0.36000000000000004,
                    "code": "t*Math.pow(3,2)+1"
                }
            ],
            "playerStates": [],
            "pack": "CardPack7",
            "roll": 3,
            "passes": [
                3
            ],
            "borders": [
                0.29000000000000004,
                0.35000000000000003,
                0.36000000000000004
            ],
            "readsCards": [],
            "readsSlots": []
        })    
]
}
