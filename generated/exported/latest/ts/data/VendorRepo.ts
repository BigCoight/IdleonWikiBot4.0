import { VendorModel } from '../model/vendorModel';
import { VendorStockModel } from '../model/vendorStockModel';

export class VendorBase { constructor(public index: number, public data: VendorModel) { } }



export const initVendorRepo = () => {
    return [    
        new VendorBase(0, <VendorModel>{
            "mapIndex": 0,
            "stock": [
                {
                    "item": "FoodHealth1",
                    "quantity": 750,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth3",
                    "quantity": 750,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth2",
                    "quantity": 750,
                    "displayName": undefined
                },
                {
                    "item": "CraftMat3",
                    "quantity": 5000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotMana1",
                    "quantity": 500,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotOr1",
                    "quantity": 400,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotRe1",
                    "quantity": 400,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotGr1",
                    "quantity": 400,
                    "displayName": undefined
                },
                {
                    "item": "OilBarrel1",
                    "quantity": 1000,
                    "displayName": undefined
                },
                {
                    "item": "StoneW1",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA1",
                    "quantity": 24,
                    "displayName": undefined
                },
                {
                    "item": "StoneT1",
                    "quantity": 16,
                    "displayName": undefined
                },
                {
                    "item": "EquipmentRings7",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "EquipmentStatues1",
                    "quantity": 3,
                    "displayName": undefined
                },
                {
                    "item": "SmithingHammerChisel",
                    "quantity": 4,
                    "displayName": undefined
                },
                {
                    "item": "StampA5",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampA6",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampA3",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvBag104",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage2",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage6",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage7",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest86",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest104",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "rtt0",
                    "quantity": 50,
                    "displayName": undefined
                },
                {
                    "item": "ResetFrag",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(1, <VendorModel>{
            "mapIndex": 27,
            "stock": [
                {
                    "item": "FoodHealth3",
                    "quantity": 1000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth2",
                    "quantity": 1000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth5",
                    "quantity": 1000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotOr2",
                    "quantity": 500,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotYe1",
                    "quantity": 500,
                    "displayName": undefined
                },
                {
                    "item": "StoneA2",
                    "quantity": 6,
                    "displayName": undefined
                },
                {
                    "item": "StampA12",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "EquipmentPendant12",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest37",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvBag105",
                    "quantity": 2,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage8",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage12",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "rtt0",
                    "quantity": 30,
                    "displayName": undefined
                },
                {
                    "item": "ResetFrag",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(2, <VendorModel>{
            "mapIndex": 50,
            "stock": [
                {
                    "item": "FoodHealth6",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth7",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth4",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "Quest19",
                    "quantity": 10000,
                    "displayName": undefined
                },
                {
                    "item": "BobJoePickle",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StoneW2",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA2",
                    "quantity": 24,
                    "displayName": undefined
                },
                {
                    "item": "StoneT2",
                    "quantity": 16,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotOr2",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotGr2",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotRe2",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "InvBag106",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage9",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage10",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage13",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage15",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "SmithingHammerChisel2",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampC11",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "rtt0",
                    "quantity": 40,
                    "displayName": undefined
                },
                {
                    "item": "ResetFrag",
                    "quantity": 2,
                    "displayName": undefined
                },
                {
                    "item": "Quest87",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(3, <VendorModel>{
            "mapIndex": 55,
            "stock": [
                {
                    "item": "Line1",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Weight1",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Line5",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Weight5",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Weight10",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Line10",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Weight11",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StoneT1",
                    "quantity": 2,
                    "displayName": undefined
                },
                {
                    "item": "StoneT2",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampB8",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampA15",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "NPCtoken27",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "ResetFrag",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(4, <VendorModel>{
            "mapIndex": 100,
            "stock": [
                {
                    "item": "FoodHealth10",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth9",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth11",
                    "quantity": 25000,
                    "displayName": undefined
                },
                {
                    "item": "TrapBoxSet1",
                    "quantity": 99,
                    "displayName": undefined
                },
                {
                    "item": "WorshipSkull1",
                    "quantity": 99,
                    "displayName": undefined
                },
                {
                    "item": "StoneW3",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA3",
                    "quantity": 30,
                    "displayName": undefined
                },
                {
                    "item": "StoneT3",
                    "quantity": 21,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotOr3",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotGr3",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotRe3",
                    "quantity": 20000,
                    "displayName": undefined
                },
                {
                    "item": "InvBag107",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage16",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage17",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage18",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage19",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage20",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage21",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "rtt0",
                    "quantity": 60,
                    "displayName": undefined
                },
                {
                    "item": "ResetFrag",
                    "quantity": 3,
                    "displayName": undefined
                },
                {
                    "item": "Quest57",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest67",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Whetstone",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(5, <VendorModel>{
            "mapIndex": 150,
            "stock": [
                {
                    "item": "Quest65",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest66",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth13",
                    "quantity": 5000000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth12",
                    "quantity": 5000000,
                    "displayName": undefined
                },
                {
                    "item": "DNAgun0",
                    "quantity": 10,
                    "displayName": undefined
                },
                {
                    "item": "StoneW4",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA4",
                    "quantity": 30,
                    "displayName": undefined
                },
                {
                    "item": "StoneT4",
                    "quantity": 21,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotOr4",
                    "quantity": 300000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotGr4",
                    "quantity": 300000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotRe4",
                    "quantity": 300000,
                    "displayName": undefined
                },
                {
                    "item": "FoodPotYe4",
                    "quantity": 300000,
                    "displayName": undefined
                },
                {
                    "item": "InvBag108",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampB41",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampB38",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StampC12",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest83",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(6, <VendorModel>{
            "mapIndex": 200,
            "stock": [
                {
                    "item": "FoodHealth14",
                    "quantity": 7500000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth15",
                    "quantity": 7500000,
                    "displayName": undefined
                },
                {
                    "item": "OilBarrel6",
                    "quantity": 200000,
                    "displayName": undefined
                },
                {
                    "item": "StoneW5",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA5",
                    "quantity": 30,
                    "displayName": undefined
                },
                {
                    "item": "StoneT5",
                    "quantity": 21,
                    "displayName": undefined
                },
                {
                    "item": "StampC22",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvBag113",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest84",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(7, <VendorModel>{
            "mapIndex": 250,
            "stock": [
                {
                    "item": "BoneJoePickle",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest80",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth16",
                    "quantity": 7500000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth17",
                    "quantity": 7500000,
                    "displayName": undefined
                },
                {
                    "item": "OilBarrel7",
                    "quantity": 200000,
                    "displayName": undefined
                },
                {
                    "item": "StoneW8",
                    "quantity": 12,
                    "displayName": undefined
                },
                {
                    "item": "StoneA7",
                    "quantity": 30,
                    "displayName": undefined
                },
                {
                    "item": "StoneT7",
                    "quantity": 21,
                    "displayName": undefined
                },
                {
                    "item": "StampC10",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvBag114",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage26",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage27",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage28",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        }),
        new VendorBase(8, <VendorModel>{
            "mapIndex": 300,
            "stock": [
                {
                    "item": "TrophyReplica0",
                    "quantity": 10,
                    "displayName": undefined
                },
                {
                    "item": "EquipmentNametagReplica0",
                    "quantity": 10,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth18",
                    "quantity": 9000000,
                    "displayName": undefined
                },
                {
                    "item": "FoodHealth19",
                    "quantity": 9000000,
                    "displayName": undefined
                },
                {
                    "item": "Quest103",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "StoneW9",
                    "quantity": 4,
                    "displayName": undefined
                },
                {
                    "item": "StoneA8",
                    "quantity": 4,
                    "displayName": undefined
                },
                {
                    "item": "StoneT8",
                    "quantity": 4,
                    "displayName": undefined
                },
                {
                    "item": "StampC26",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvBag115",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage29",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "InvStorage30",
                    "quantity": 1,
                    "displayName": undefined
                },
                {
                    "item": "Quest105",
                    "quantity": 1,
                    "displayName": undefined
                }
            ]
        })    
]
}
