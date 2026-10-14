import { RoyalParchmentDropsModel } from '../model/royalParchmentDropsModel';

export class RoyalParchmentDropsBase { constructor(public index: number, public data: RoyalParchmentDropsModel) { } }



export const initRoyalParchmentDropsFacts = () => {
    return [    
        new RoyalParchmentDropsBase(0, <RoyalParchmentDropsModel>{
            "monster": "fm_rat",
            "royalClass": 16,
            "item": "RGenh",
            "chance": 0.001,
            "doubleRow": 39,
            "otherItem": "RGenhB",
            "otherQuantity": 1
        })    
]
}
