import { VendorPriceModel } from '../model/vendorPriceModel';

export class VendorPriceBase { constructor(public index: number, public data: VendorPriceModel) { } }



export const initVendorPriceFacts = () => {
    return [    
        new VendorPriceBase(0, <VendorPriceModel>{
            "multiplier": 4,
            "bribe": "2"
        })    
]
}
