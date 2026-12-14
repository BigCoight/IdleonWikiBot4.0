import { JellySlotPurchaseModel } from '../model/jellySlotPurchaseModel';

export class JellySlotPurchaseBase { constructor(public index: number, public data: JellySlotPurchaseModel) { } }



export const initJellySlotPurchaseRepo = () => {
    return [    
        new JellySlotPurchaseBase(0, <JellySlotPurchaseModel>{
            "kind": "upgrade",
            "reference": "9",
            "each": undefined,
            "per": undefined,
            "cap": undefined
        }),
        new JellySlotPurchaseBase(1, <JellySlotPurchaseModel>{
            "kind": "upgrade",
            "reference": "8",
            "each": undefined,
            "per": undefined,
            "cap": undefined
        }),
        new JellySlotPurchaseBase(2, <JellySlotPurchaseModel>{
            "kind": "obstruction",
            "reference": "44",
            "each": undefined,
            "per": undefined,
            "cap": undefined
        }),
        new JellySlotPurchaseBase(3, <JellySlotPurchaseModel>{
            "kind": "bundle",
            "reference": "ban_j",
            "each": undefined,
            "per": undefined,
            "cap": undefined
        }),
        new JellySlotPurchaseBase(4, <JellySlotPurchaseModel>{
            "kind": "legend talent",
            "reference": "41",
            "each": undefined,
            "per": 2,
            "cap": 3
        }),
        new JellySlotPurchaseBase(5, <JellySlotPurchaseModel>{
            "kind": "event shop",
            "reference": "57",
            "each": 3,
            "per": undefined,
            "cap": undefined
        })    
]
}
