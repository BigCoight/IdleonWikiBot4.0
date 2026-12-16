import { CardSetSharesModel } from '../model/cardSetSharesModel';
import { PackShareModel } from '../model/packShareModel';

export class CardSetSharesBase { constructor(public index: number, public data: CardSetSharesModel) { } }



export const initCardPackSetRepo = () => {
    return [    
        new CardSetSharesBase(0, <CardSetSharesModel>{
            "category": "Blunder Hills",
            "shares": [
                {
                    "chance": 0.5605000000000001
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(1, <CardSetSharesModel>{
            "category": "Yum-Yum Desert",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.35669999999999985
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(2, <CardSetSharesModel>{
            "category": "Easy Resources",
            "shares": [
                {
                    "chance": 0.38949999999999996
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(3, <CardSetSharesModel>{
            "category": "Medium Resources",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": 0.5132999999999999
                },
                {
                    "chance": 0.24803999999999998
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.14103216
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(4, <CardSetSharesModel>{
            "category": "Frostbite Tundra",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.5489999999999997
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(5, <CardSetSharesModel>{
            "category": "Hard Resources",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.10296000000000001
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.06812784000000001
                },
                {
                    "chance": 0.2821000000000001
                },
                {
                    "chance": 0.2821000000000001
                }
            ]
        }),
        new CardSetSharesBase(6, <CardSetSharesModel>{
            "category": "Hyperion Nebula",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.675
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(7, <CardSetSharesModel>{
            "category": "Smolderin' Plateau",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.6279000000000001
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(8, <CardSetSharesModel>{
            "category": "Spirited Valley",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.6279
                }
            ]
        }),
        new CardSetSharesBase(9, <CardSetSharesModel>{
            "category": "Dungeons",
            "shares": [
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 1
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                },
                {
                    "chance": undefined
                }
            ]
        }),
        new CardSetSharesBase(10, <CardSetSharesModel>{
            "category": "Bosses",
            "shares": [
                {
                    "chance": 0.050000000000000044
                },
                {
                    "chance": 0.13
                },
                {
                    "chance": 0.09999999999999995
                },
                {
                    "chance": undefined
                },
                {
                    "chance": 0.09999999999999998
                },
                {
                    "chance": 0.08999999999999997
                },
                {
                    "chance": 0.08999999999999997
                }
            ]
        })    
]
}
