import { TomeTierWishModel } from '../model/tomeTierWishModel';

export class TomeTierWishBase { constructor(public index: number, public data: TomeTierWishModel) { } }



export const initTomeTierWishes = () => {
    return [    
        new TomeTierWishBase(0, <TomeTierWishModel>{
            "tier": 0,
            "name": "50%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(1, <TomeTierWishModel>{
            "tier": 1,
            "name": "25%",
            "chance": 0.0125
        }),
        new TomeTierWishBase(2, <TomeTierWishModel>{
            "tier": 2,
            "name": "10%",
            "chance": 0.014285714285714285
        }),
        new TomeTierWishBase(3, <TomeTierWishModel>{
            "tier": 3,
            "name": "5%",
            "chance": 0.016666666666666666
        }),
        new TomeTierWishBase(4, <TomeTierWishModel>{
            "tier": 4,
            "name": "1%",
            "chance": 0.02
        }),
        new TomeTierWishBase(5, <TomeTierWishModel>{
            "tier": 5,
            "name": "0.5%",
            "chance": 0.025
        }),
        new TomeTierWishBase(6, <TomeTierWishModel>{
            "tier": 6,
            "name": "0.1%",
            "chance": 0.03333333333333333
        }),
        new TomeTierWishBase(7, <TomeTierWishModel>{
            "tier": 7,
            "name": "60%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(8, <TomeTierWishModel>{
            "tier": 8,
            "name": "70%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(9, <TomeTierWishModel>{
            "tier": 9,
            "name": "80%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(10, <TomeTierWishModel>{
            "tier": 10,
            "name": "90%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(11, <TomeTierWishModel>{
            "tier": 11,
            "name": "95%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishBase(12, <TomeTierWishModel>{
            "tier": -1,
            "name": undefined,
            "chance": 0.008333333333333333
        })    
]
}
