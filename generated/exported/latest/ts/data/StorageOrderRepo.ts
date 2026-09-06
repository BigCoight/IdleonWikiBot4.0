import { GameText } from '../model/gameText';
import { StorageOrderModel } from '../model/storageOrderModel';

export class StorageOrderBase { constructor(public id: string, public data: StorageOrderModel) { } }



export const initStorageOrderRepo = () => {
    return [    
        new StorageOrderBase("InvBag1", <StorageOrderModel>{
            "order": 0,
            "obtainable": true,
            "bag": "InvBag1",
            "displayName": new GameText("Inventory_Bag_A")
        }),
        new StorageOrderBase("InvBag2", <StorageOrderModel>{
            "order": 1,
            "obtainable": true,
            "bag": "InvBag2",
            "displayName": new GameText("Inventory_Bag_B")
        }),
        new StorageOrderBase("InvBag3", <StorageOrderModel>{
            "order": 2,
            "obtainable": true,
            "bag": "InvBag3",
            "displayName": new GameText("Inventory_Bag_C")
        }),
        new StorageOrderBase("InvBag4", <StorageOrderModel>{
            "order": 3,
            "obtainable": true,
            "bag": "InvBag4",
            "displayName": new GameText("Inventory_Bag_D")
        }),
        new StorageOrderBase("InvBag5", <StorageOrderModel>{
            "order": 4,
            "obtainable": true,
            "bag": "InvBag5",
            "displayName": new GameText("Inventory_Bag_E")
        }),
        new StorageOrderBase("InvBag6", <StorageOrderModel>{
            "order": 5,
            "obtainable": true,
            "bag": "InvBag6",
            "displayName": new GameText("Inventory_Bag_F")
        }),
        new StorageOrderBase("InvBag7", <StorageOrderModel>{
            "order": 6,
            "obtainable": true,
            "bag": "InvBag7",
            "displayName": new GameText("Inventory_Bag_G")
        }),
        new StorageOrderBase("InvBag8", <StorageOrderModel>{
            "order": 7,
            "obtainable": true,
            "bag": "InvBag8",
            "displayName": new GameText("Inventory_Bag_H")
        }),
        new StorageOrderBase("InvBag9", <StorageOrderModel>{
            "order": 8,
            "obtainable": false,
            "bag": "InvBag9",
            "displayName": new GameText("Inventory_Bag_I")
        }),
        new StorageOrderBase("InvBag10", <StorageOrderModel>{
            "order": 9,
            "obtainable": false,
            "bag": "InvBag10",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag11", <StorageOrderModel>{
            "order": 10,
            "obtainable": false,
            "bag": "InvBag11",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag12", <StorageOrderModel>{
            "order": 11,
            "obtainable": false,
            "bag": "InvBag12",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag13", <StorageOrderModel>{
            "order": 12,
            "obtainable": false,
            "bag": "InvBag13",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag14", <StorageOrderModel>{
            "order": 13,
            "obtainable": false,
            "bag": "InvBag14",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag15", <StorageOrderModel>{
            "order": 14,
            "obtainable": false,
            "bag": "InvBag15",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag16", <StorageOrderModel>{
            "order": 15,
            "obtainable": false,
            "bag": "InvBag16",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag17", <StorageOrderModel>{
            "order": 16,
            "obtainable": false,
            "bag": "InvBag17",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag18", <StorageOrderModel>{
            "order": 17,
            "obtainable": false,
            "bag": "InvBag18",
            "displayName": undefined
        }),
        new StorageOrderBase("InvBag21", <StorageOrderModel>{
            "order": 20,
            "obtainable": true,
            "bag": "InvBag21",
            "displayName": new GameText("Inventory_Bag_U")
        }),
        new StorageOrderBase("InvBag22", <StorageOrderModel>{
            "order": 21,
            "obtainable": true,
            "bag": "InvBag22",
            "displayName": new GameText("Inventory_Bag_V")
        }),
        new StorageOrderBase("InvBag23", <StorageOrderModel>{
            "order": 22,
            "obtainable": true,
            "bag": "InvBag23",
            "displayName": new GameText("Inventory_Bag_W")
        }),
        new StorageOrderBase("InvBag24", <StorageOrderModel>{
            "order": 23,
            "obtainable": true,
            "bag": "InvBag24",
            "displayName": new GameText("Inventory_Bag_X")
        }),
        new StorageOrderBase("InvBag25", <StorageOrderModel>{
            "order": 24,
            "obtainable": true,
            "bag": "InvBag25",
            "displayName": new GameText("Inventory_Bag_Y")
        }),
        new StorageOrderBase("InvBag26", <StorageOrderModel>{
            "order": 25,
            "obtainable": true,
            "bag": "InvBag26",
            "displayName": new GameText("Inventory_Bag_Z")
        }),
        new StorageOrderBase("InvBag100", <StorageOrderModel>{
            "order": 100,
            "obtainable": true,
            "bag": "InvBag100",
            "displayName": new GameText("Snakeskinventory|Bag")
        }),
        new StorageOrderBase("InvBag101", <StorageOrderModel>{
            "order": 101,
            "obtainable": true,
            "bag": "InvBag101",
            "displayName": new GameText("Totally_Normal|and_not_fake_Bag")
        }),
        new StorageOrderBase("InvBag110", <StorageOrderModel>{
            "order": 110,
            "obtainable": true,
            "bag": "InvBag110",
            "displayName": new GameText("Mamooth_Hide_Bag")
        }),
        new StorageOrderBase("InvBag102", <StorageOrderModel>{
            "order": 102,
            "obtainable": true,
            "bag": "InvBag102",
            "displayName": new GameText("Blunderbag")
        }),
        new StorageOrderBase("InvBag103", <StorageOrderModel>{
            "order": 103,
            "obtainable": true,
            "bag": "InvBag103",
            "displayName": new GameText("Sandy_Satchel")
        }),
        new StorageOrderBase("InvBag109", <StorageOrderModel>{
            "order": 109,
            "obtainable": true,
            "bag": "InvBag109",
            "displayName": new GameText("Shivering_Sack")
        }),
        new StorageOrderBase("InvBag111", <StorageOrderModel>{
            "order": 111,
            "obtainable": true,
            "bag": "InvBag111",
            "displayName": new GameText("Peeper_Pouch")
        }),
        new StorageOrderBase("InvBag104", <StorageOrderModel>{
            "order": 104,
            "obtainable": true,
            "bag": "InvBag104",
            "displayName": new GameText("Bummo_Bag")
        }),
        new StorageOrderBase("InvBag105", <StorageOrderModel>{
            "order": 105,
            "obtainable": true,
            "bag": "InvBag105",
            "displayName": new GameText("Capitalist_Case")
        }),
        new StorageOrderBase("InvBag106", <StorageOrderModel>{
            "order": 106,
            "obtainable": true,
            "bag": "InvBag106",
            "displayName": new GameText("Wealthy_Wallet")
        }),
        new StorageOrderBase("InvBag107", <StorageOrderModel>{
            "order": 107,
            "obtainable": true,
            "bag": "InvBag107",
            "displayName": new GameText("Prosperous_Pouch")
        }),
        new StorageOrderBase("InvBag108", <StorageOrderModel>{
            "order": 108,
            "obtainable": true,
            "bag": "InvBag108",
            "displayName": new GameText("Sack_of_Success")
        }),
        new StorageOrderBase("InvBag113", <StorageOrderModel>{
            "order": 113,
            "obtainable": true,
            "bag": "InvBag113",
            "displayName": new GameText("Treasure_Totebag")
        }),
        new StorageOrderBase("InvBag114", <StorageOrderModel>{
            "order": 114,
            "obtainable": true,
            "bag": "InvBag114",
            "displayName": new GameText("Rucksack_of|Riches")
        }),
        new StorageOrderBase("InvBag115", <StorageOrderModel>{
            "order": 115,
            "obtainable": true,
            "bag": "InvBag115",
            "displayName": new GameText("Loot_Luggage")
        }),
        new StorageOrderBase("InvBag112", <StorageOrderModel>{
            "order": 112,
            "obtainable": true,
            "bag": "InvBag112",
            "displayName": new GameText("4th_Anniversary|Bag")
        }),
        new StorageOrderBase("InvStorage1", <StorageOrderModel>{
            "order": 0,
            "obtainable": true,
            "bag": "InvStorage1",
            "displayName": new GameText("Storage_Chest_1")
        }),
        new StorageOrderBase("InvStorage2", <StorageOrderModel>{
            "order": 1,
            "obtainable": true,
            "bag": "InvStorage2",
            "displayName": new GameText("Storage_Chest_2")
        }),
        new StorageOrderBase("InvStorage3", <StorageOrderModel>{
            "order": 2,
            "obtainable": true,
            "bag": "InvStorage3",
            "displayName": new GameText("Storage_Chest_3")
        }),
        new StorageOrderBase("InvStorage4", <StorageOrderModel>{
            "order": 3,
            "obtainable": true,
            "bag": "InvStorage4",
            "displayName": new GameText("Storage_Chest_4")
        }),
        new StorageOrderBase("InvStorage5", <StorageOrderModel>{
            "order": 4,
            "obtainable": true,
            "bag": "InvStorage5",
            "displayName": new GameText("Storage_Chest_5")
        }),
        new StorageOrderBase("InvStorage6", <StorageOrderModel>{
            "order": 5,
            "obtainable": true,
            "bag": "InvStorage6",
            "displayName": new GameText("Storage_Chest_6")
        }),
        new StorageOrderBase("InvStorage7", <StorageOrderModel>{
            "order": 6,
            "obtainable": true,
            "bag": "InvStorage7",
            "displayName": new GameText("Storage_Chest_7")
        }),
        new StorageOrderBase("InvStorage8", <StorageOrderModel>{
            "order": 7,
            "obtainable": true,
            "bag": "InvStorage8",
            "displayName": new GameText("Storage_Chest_8")
        }),
        new StorageOrderBase("InvStorage9", <StorageOrderModel>{
            "order": 8,
            "obtainable": true,
            "bag": "InvStorage9",
            "displayName": new GameText("Storage_Chest_9")
        }),
        new StorageOrderBase("InvStorage10", <StorageOrderModel>{
            "order": 9,
            "obtainable": true,
            "bag": "InvStorage10",
            "displayName": new GameText("Storage_Chest_10")
        }),
        new StorageOrderBase("InvStorage11", <StorageOrderModel>{
            "order": 10,
            "obtainable": true,
            "bag": "InvStorage11",
            "displayName": new GameText("Storage_Chest_11")
        }),
        new StorageOrderBase("InvStorage12", <StorageOrderModel>{
            "order": 11,
            "obtainable": true,
            "bag": "InvStorage12",
            "displayName": new GameText("Storage_Chest_12")
        }),
        new StorageOrderBase("InvStorage13", <StorageOrderModel>{
            "order": 12,
            "obtainable": true,
            "bag": "InvStorage13",
            "displayName": new GameText("Storage_Chest_13")
        }),
        new StorageOrderBase("InvStorage14", <StorageOrderModel>{
            "order": 14,
            "obtainable": true,
            "bag": "InvStorage14",
            "displayName": new GameText("Storage_Chest_14")
        }),
        new StorageOrderBase("InvStorage15", <StorageOrderModel>{
            "order": 13,
            "obtainable": true,
            "bag": "InvStorage15",
            "displayName": new GameText("Storage_Chest_15")
        }),
        new StorageOrderBase("InvStorage16", <StorageOrderModel>{
            "order": 15,
            "obtainable": true,
            "bag": "InvStorage16",
            "displayName": new GameText("Storage_Chest_16")
        }),
        new StorageOrderBase("InvStorage17", <StorageOrderModel>{
            "order": 16,
            "obtainable": true,
            "bag": "InvStorage17",
            "displayName": new GameText("Storage_Chest_17")
        }),
        new StorageOrderBase("InvStorage18", <StorageOrderModel>{
            "order": 17,
            "obtainable": true,
            "bag": "InvStorage18",
            "displayName": new GameText("Storage_Chest_18")
        }),
        new StorageOrderBase("InvStorage19", <StorageOrderModel>{
            "order": 18,
            "obtainable": true,
            "bag": "InvStorage19",
            "displayName": new GameText("Storage_Chest_19")
        }),
        new StorageOrderBase("InvStorage20", <StorageOrderModel>{
            "order": 19,
            "obtainable": true,
            "bag": "InvStorage20",
            "displayName": new GameText("Storage_Chest_20")
        }),
        new StorageOrderBase("InvStorage21", <StorageOrderModel>{
            "order": 20,
            "obtainable": true,
            "bag": "InvStorage21",
            "displayName": new GameText("Storage_Chest_21")
        }),
        new StorageOrderBase("InvStorage22", <StorageOrderModel>{
            "order": 21,
            "obtainable": true,
            "bag": "InvStorage22",
            "displayName": new GameText("Storage_Chest_22")
        }),
        new StorageOrderBase("InvStorage23", <StorageOrderModel>{
            "order": 22,
            "obtainable": true,
            "bag": "InvStorage23",
            "displayName": new GameText("Storage_Chest_23")
        }),
        new StorageOrderBase("InvStorage24", <StorageOrderModel>{
            "order": 23,
            "obtainable": true,
            "bag": "InvStorage24",
            "displayName": new GameText("Storage_Chest_24")
        }),
        new StorageOrderBase("InvStorage25", <StorageOrderModel>{
            "order": 24,
            "obtainable": true,
            "bag": "InvStorage25",
            "displayName": new GameText("Storage_Chest_25")
        }),
        new StorageOrderBase("InvStorage26", <StorageOrderModel>{
            "order": 25,
            "obtainable": true,
            "bag": "InvStorage26",
            "displayName": new GameText("Storage_Chest_26")
        }),
        new StorageOrderBase("InvStorage27", <StorageOrderModel>{
            "order": 26,
            "obtainable": true,
            "bag": "InvStorage27",
            "displayName": new GameText("Storage_Chest_27")
        }),
        new StorageOrderBase("InvStorage28", <StorageOrderModel>{
            "order": 27,
            "obtainable": true,
            "bag": "InvStorage28",
            "displayName": new GameText("Storage_Chest_28")
        }),
        new StorageOrderBase("InvStorage29", <StorageOrderModel>{
            "order": 28,
            "obtainable": false,
            "bag": "InvStorage29",
            "displayName": new GameText("Storage_Chest_29")
        }),
        new StorageOrderBase("InvStorage30", <StorageOrderModel>{
            "order": 29,
            "obtainable": false,
            "bag": "InvStorage30",
            "displayName": new GameText("Storage_Chest_30")
        }),
        new StorageOrderBase("InvStorage31", <StorageOrderModel>{
            "order": 30,
            "obtainable": true,
            "bag": "InvStorage31",
            "displayName": new GameText("Storage_Chest_31")
        }),
        new StorageOrderBase("InvStorage32", <StorageOrderModel>{
            "order": 31,
            "obtainable": true,
            "bag": "InvStorage32",
            "displayName": new GameText("Storage_Chest_32")
        }),
        new StorageOrderBase("InvStorage33", <StorageOrderModel>{
            "order": 32,
            "obtainable": true,
            "bag": "InvStorage33",
            "displayName": new GameText("Storage_Chest_33")
        }),
        new StorageOrderBase("InvStorage34", <StorageOrderModel>{
            "order": 33,
            "obtainable": true,
            "bag": "InvStorage34",
            "displayName": new GameText("Storage_Chest_34")
        }),
        new StorageOrderBase("InvStorage35", <StorageOrderModel>{
            "order": 34,
            "obtainable": true,
            "bag": "InvStorage35",
            "displayName": new GameText("Storage_Chest_35")
        }),
        new StorageOrderBase("InvStorage36", <StorageOrderModel>{
            "order": 35,
            "obtainable": true,
            "bag": "InvStorage36",
            "displayName": new GameText("Storage_Chest_36")
        }),
        new StorageOrderBase("InvStorage37", <StorageOrderModel>{
            "order": 36,
            "obtainable": true,
            "bag": "InvStorage37",
            "displayName": new GameText("Storage_Chest_37")
        }),
        new StorageOrderBase("InvStorage38", <StorageOrderModel>{
            "order": 37,
            "obtainable": true,
            "bag": "InvStorage38",
            "displayName": new GameText("Storage_Chest_38")
        }),
        new StorageOrderBase("InvStorage39", <StorageOrderModel>{
            "order": 38,
            "obtainable": true,
            "bag": "InvStorage39",
            "displayName": new GameText("Storage_Chest_39")
        }),
        new StorageOrderBase("InvStorage40", <StorageOrderModel>{
            "order": 39,
            "obtainable": true,
            "bag": "InvStorage40",
            "displayName": new GameText("Storage_Chest_40")
        }),
        new StorageOrderBase("InvStorage41", <StorageOrderModel>{
            "order": 40,
            "obtainable": true,
            "bag": "InvStorage41",
            "displayName": new GameText("Storage_Chest_41")
        }),
        new StorageOrderBase("InvStorage42", <StorageOrderModel>{
            "order": 41,
            "obtainable": true,
            "bag": "InvStorage42",
            "displayName": new GameText("Storage_Chest_42")
        }),
        new StorageOrderBase("InvStorageF", <StorageOrderModel>{
            "order": 100,
            "obtainable": true,
            "bag": "InvStorageF",
            "displayName": new GameText("Dank_Paypay_Chest")
        }),
        new StorageOrderBase("InvStorageS", <StorageOrderModel>{
            "order": 101,
            "obtainable": true,
            "bag": "InvStorageS",
            "displayName": new GameText("Gelatinous_Chest")
        }),
        new StorageOrderBase("InvStorageC", <StorageOrderModel>{
            "order": 102,
            "obtainable": true,
            "bag": "InvStorageC",
            "displayName": new GameText("Cheesy_Chest")
        }),
        new StorageOrderBase("InvStorageD", <StorageOrderModel>{
            "order": 103,
            "obtainable": true,
            "bag": "InvStorageD",
            "displayName": new GameText("Woodlin_Chest")
        }),
        new StorageOrderBase("InvStorageN", <StorageOrderModel>{
            "order": 104,
            "obtainable": true,
            "bag": "InvStorageN",
            "displayName": new GameText("Ninja_Chest")
        }),
        new StorageOrderBase("InvStorageH", <StorageOrderModel>{
            "order": 105,
            "obtainable": true,
            "bag": "InvStorageH",
            "displayName": new GameText("Holiday_Chest")
        }),
        new StorageOrderBase("InvStorageL", <StorageOrderModel>{
            "order": 106,
            "obtainable": true,
            "bag": "InvStorageL",
            "displayName": new GameText("Valenslime_Chest")
        }),
        new StorageOrderBase("InvStorageZ", <StorageOrderModel>{
            "order": 107,
            "obtainable": true,
            "bag": "InvStorageZ",
            "displayName": new GameText("Buried_Treasure|Chest")
        })    
]
}
