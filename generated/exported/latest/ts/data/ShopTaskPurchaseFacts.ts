import { ShopTaskPurchaseModel } from '../model/shopTaskPurchaseModel';

export class ShopTaskPurchaseBase { constructor(public index: number, public data: ShopTaskPurchaseModel) { } }



export const initShopTaskPurchaseFacts = () => {
    return [    
        new ShopTaskPurchaseBase(0, <ShopTaskPurchaseModel>{
            "item": "Quest19",
            "world": 1,
            "task": 2
        })    
]
}
