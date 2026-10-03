import { ItemCouponModel } from '../model/itemCouponModel';

export class ItemCouponBase { constructor(public index: number, public data: ItemCouponModel) { } }



export const initItemCouponRepo = () => {
    return [    
        new ItemCouponBase(0, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 0,
            "item": "Iron",
            "quantity": 75
        }),
        new ItemCouponBase(1, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 1,
            "item": "CopperBar",
            "quantity": 50
        }),
        new ItemCouponBase(2, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 2,
            "item": "JungleTree",
            "quantity": 50
        }),
        new ItemCouponBase(3, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 3,
            "item": "BirchTree",
            "quantity": 60
        }),
        new ItemCouponBase(4, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 4,
            "item": "Fish1",
            "quantity": 50
        }),
        new ItemCouponBase(5, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 5,
            "item": "Fish2",
            "quantity": 50
        }),
        new ItemCouponBase(6, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 6,
            "item": "Gold",
            "quantity": 75
        }),
        new ItemCouponBase(7, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 7,
            "item": "Bug1",
            "quantity": 125
        }),
        new ItemCouponBase(8, <ItemCouponModel>{
            "coupon": "ItemsCoupon1",
            "index": 8,
            "item": "Bug2",
            "quantity": 150
        }),
        new ItemCouponBase(9, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 0,
            "item": "Dementia",
            "quantity": 80
        }),
        new ItemCouponBase(10, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 1,
            "item": "PalmTree",
            "quantity": 120
        }),
        new ItemCouponBase(11, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 2,
            "item": "StumpTree",
            "quantity": 100
        }),
        new ItemCouponBase(12, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 3,
            "item": "Fish3",
            "quantity": 100
        }),
        new ItemCouponBase(13, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 4,
            "item": "Fish4",
            "quantity": 100
        }),
        new ItemCouponBase(14, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 5,
            "item": "Gold",
            "quantity": 75
        }),
        new ItemCouponBase(15, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 6,
            "item": "PlatBar",
            "quantity": 20
        }),
        new ItemCouponBase(16, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 7,
            "item": "Bug3",
            "quantity": 150
        }),
        new ItemCouponBase(17, <ItemCouponModel>{
            "coupon": "ItemsCoupon2",
            "index": 8,
            "item": "Bug5",
            "quantity": 100
        })    
]
}
