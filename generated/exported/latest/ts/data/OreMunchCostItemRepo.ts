import { OreMunchFoodItemModel } from '../model/oreMunchFoodItemModel';

export class OreMunchFoodItemBase { constructor(public index: number, public data: OreMunchFoodItemModel) { } }



export const initOreMunchCostItemRepo = () => {
    return [    
        new OreMunchFoodItemBase(0, <OreMunchFoodItemModel>{
            "item": "Ore1"
        }),
        new OreMunchFoodItemBase(1, <OreMunchFoodItemModel>{
            "item": "Ore1"
        }),
        new OreMunchFoodItemBase(2, <OreMunchFoodItemModel>{
            "item": "Ore1"
        }),
        new OreMunchFoodItemBase(3, <OreMunchFoodItemModel>{
            "item": "Ore2"
        }),
        new OreMunchFoodItemBase(4, <OreMunchFoodItemModel>{
            "item": "Ore2"
        }),
        new OreMunchFoodItemBase(5, <OreMunchFoodItemModel>{
            "item": "Ore3"
        }),
        new OreMunchFoodItemBase(6, <OreMunchFoodItemModel>{
            "item": "Ore3"
        }),
        new OreMunchFoodItemBase(7, <OreMunchFoodItemModel>{
            "item": "Ore3"
        }),
        new OreMunchFoodItemBase(8, <OreMunchFoodItemModel>{
            "item": "Ore4"
        }),
        new OreMunchFoodItemBase(9, <OreMunchFoodItemModel>{
            "item": "Ore4"
        }),
        new OreMunchFoodItemBase(10, <OreMunchFoodItemModel>{
            "item": "Ore5"
        }),
        new OreMunchFoodItemBase(11, <OreMunchFoodItemModel>{
            "item": "Ore5"
        }),
        new OreMunchFoodItemBase(12, <OreMunchFoodItemModel>{
            "item": "Ore5"
        }),
        new OreMunchFoodItemBase(13, <OreMunchFoodItemModel>{
            "item": "Ore6"
        }),
        new OreMunchFoodItemBase(14, <OreMunchFoodItemModel>{
            "item": "Ore6"
        }),
        new OreMunchFoodItemBase(15, <OreMunchFoodItemModel>{
            "item": "Ore7"
        }),
        new OreMunchFoodItemBase(16, <OreMunchFoodItemModel>{
            "item": "Ore7"
        }),
        new OreMunchFoodItemBase(17, <OreMunchFoodItemModel>{
            "item": "Ore7"
        }),
        new OreMunchFoodItemBase(18, <OreMunchFoodItemModel>{
            "item": "Ore8"
        }),
        new OreMunchFoodItemBase(19, <OreMunchFoodItemModel>{
            "item": "Ore8"
        }),
        new OreMunchFoodItemBase(20, <OreMunchFoodItemModel>{
            "item": "Ore9"
        }),
        new OreMunchFoodItemBase(21, <OreMunchFoodItemModel>{
            "item": "Ore9"
        }),
        new OreMunchFoodItemBase(22, <OreMunchFoodItemModel>{
            "item": "Ore9"
        }),
        new OreMunchFoodItemBase(23, <OreMunchFoodItemModel>{
            "item": "Ore10"
        }),
        new OreMunchFoodItemBase(24, <OreMunchFoodItemModel>{
            "item": "Ore11"
        }),
        new OreMunchFoodItemBase(25, <OreMunchFoodItemModel>{
            "item": "Ore11"
        }),
        new OreMunchFoodItemBase(26, <OreMunchFoodItemModel>{
            "item": "Ore13"
        }),
        new OreMunchFoodItemBase(27, <OreMunchFoodItemModel>{
            "item": "Ore13"
        })    
]
}
