import { TomeTierWishesRowModel } from '../model/tomeTierWishesRowModel';

export class TomeTierWishesRowBase { constructor(public index: number, public data: TomeTierWishesRowModel) { } }



export const initTomeTierWishes = () => {
    return [    
        new TomeTierWishesRowBase(0, <TomeTierWishesRowModel>{
            "tier": 0,
            "name": "50%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(1, <TomeTierWishesRowModel>{
            "tier": 1,
            "name": "25%",
            "chance": 0.0125
        }),
        new TomeTierWishesRowBase(2, <TomeTierWishesRowModel>{
            "tier": 2,
            "name": "10%",
            "chance": 0.014285714285714285
        }),
        new TomeTierWishesRowBase(3, <TomeTierWishesRowModel>{
            "tier": 3,
            "name": "5%",
            "chance": 0.016666666666666666
        }),
        new TomeTierWishesRowBase(4, <TomeTierWishesRowModel>{
            "tier": 4,
            "name": "1%",
            "chance": 0.02
        }),
        new TomeTierWishesRowBase(5, <TomeTierWishesRowModel>{
            "tier": 5,
            "name": "0.5%",
            "chance": 0.025
        }),
        new TomeTierWishesRowBase(6, <TomeTierWishesRowModel>{
            "tier": 6,
            "name": "0.1%",
            "chance": 0.03333333333333333
        }),
        new TomeTierWishesRowBase(7, <TomeTierWishesRowModel>{
            "tier": 7,
            "name": "60%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(8, <TomeTierWishesRowModel>{
            "tier": 8,
            "name": "70%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(9, <TomeTierWishesRowModel>{
            "tier": 9,
            "name": "80%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(10, <TomeTierWishesRowModel>{
            "tier": 10,
            "name": "90%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(11, <TomeTierWishesRowModel>{
            "tier": 11,
            "name": "95%",
            "chance": 0.011111111111111112
        }),
        new TomeTierWishesRowBase(12, <TomeTierWishesRowModel>{
            "tier": -1,
            "name": undefined,
            "chance": 0.008333333333333333
        })    
]
}
