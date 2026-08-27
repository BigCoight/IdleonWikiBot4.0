import { StorageOrderModel } from '../model/storageOrderModel';

export class StorageOrderBase { constructor(public id: string, public data: StorageOrderModel) { } }



export const initStorageOrderRepo = () => {
    return [    
        new StorageOrderBase("InvBag1", <StorageOrderModel>{
            "order": 0,
            "obtainable": true,
            "bag": "InvBag1",
            "displayName": "Inventory Bag A"
        }),
        new StorageOrderBase("InvBag2", <StorageOrderModel>{
            "order": 1,
            "obtainable": true,
            "bag": "InvBag2",
            "displayName": "Inventory Bag B"
        }),
        new StorageOrderBase("InvBag3", <StorageOrderModel>{
            "order": 2,
            "obtainable": true,
            "bag": "InvBag3",
            "displayName": "Inventory Bag C"
        }),
        new StorageOrderBase("InvBag4", <StorageOrderModel>{
            "order": 3,
            "obtainable": true,
            "bag": "InvBag4",
            "displayName": "Inventory Bag D"
        }),
        new StorageOrderBase("InvBag5", <StorageOrderModel>{
            "order": 4,
            "obtainable": true,
            "bag": "InvBag5",
            "displayName": "Inventory Bag E"
        }),
        new StorageOrderBase("InvBag6", <StorageOrderModel>{
            "order": 5,
            "obtainable": true,
            "bag": "InvBag6",
            "displayName": "Inventory Bag F"
        }),
        new StorageOrderBase("InvBag7", <StorageOrderModel>{
            "order": 6,
            "obtainable": true,
            "bag": "InvBag7",
            "displayName": "Inventory Bag G"
        }),
        new StorageOrderBase("InvBag8", <StorageOrderModel>{
            "order": 7,
            "obtainable": true,
            "bag": "InvBag8",
            "displayName": "Inventory Bag H"
        }),
        new StorageOrderBase("InvBag9", <StorageOrderModel>{
            "order": 8,
            "obtainable": false,
            "bag": "InvBag9",
            "displayName": "Inventory Bag I"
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
            "displayName": "Inventory Bag U"
        }),
        new StorageOrderBase("InvBag22", <StorageOrderModel>{
            "order": 21,
            "obtainable": true,
            "bag": "InvBag22",
            "displayName": "Inventory Bag V"
        }),
        new StorageOrderBase("InvBag23", <StorageOrderModel>{
            "order": 22,
            "obtainable": true,
            "bag": "InvBag23",
            "displayName": "Inventory Bag W"
        }),
        new StorageOrderBase("InvBag24", <StorageOrderModel>{
            "order": 23,
            "obtainable": true,
            "bag": "InvBag24",
            "displayName": "Inventory Bag X"
        }),
        new StorageOrderBase("InvBag25", <StorageOrderModel>{
            "order": 24,
            "obtainable": true,
            "bag": "InvBag25",
            "displayName": "Inventory Bag Y"
        }),
        new StorageOrderBase("InvBag26", <StorageOrderModel>{
            "order": 25,
            "obtainable": true,
            "bag": "InvBag26",
            "displayName": "Inventory Bag Z"
        }),
        new StorageOrderBase("InvBag100", <StorageOrderModel>{
            "order": 100,
            "obtainable": true,
            "bag": "InvBag100",
            "displayName": "Snakeskinventory Bag"
        }),
        new StorageOrderBase("InvBag101", <StorageOrderModel>{
            "order": 101,
            "obtainable": true,
            "bag": "InvBag101",
            "displayName": "Totally Normal and not fake Bag"
        }),
        new StorageOrderBase("InvBag110", <StorageOrderModel>{
            "order": 110,
            "obtainable": true,
            "bag": "InvBag110",
            "displayName": "Mamooth Hide Bag"
        }),
        new StorageOrderBase("InvBag102", <StorageOrderModel>{
            "order": 102,
            "obtainable": true,
            "bag": "InvBag102",
            "displayName": "Blunderbag"
        }),
        new StorageOrderBase("InvBag103", <StorageOrderModel>{
            "order": 103,
            "obtainable": true,
            "bag": "InvBag103",
            "displayName": "Sandy Satchel"
        }),
        new StorageOrderBase("InvBag109", <StorageOrderModel>{
            "order": 109,
            "obtainable": true,
            "bag": "InvBag109",
            "displayName": "Shivering Sack"
        }),
        new StorageOrderBase("InvBag111", <StorageOrderModel>{
            "order": 111,
            "obtainable": true,
            "bag": "InvBag111",
            "displayName": "Peeper Pouch"
        }),
        new StorageOrderBase("InvBag104", <StorageOrderModel>{
            "order": 104,
            "obtainable": true,
            "bag": "InvBag104",
            "displayName": "Bummo Bag"
        }),
        new StorageOrderBase("InvBag105", <StorageOrderModel>{
            "order": 105,
            "obtainable": true,
            "bag": "InvBag105",
            "displayName": "Capitalist Case"
        }),
        new StorageOrderBase("InvBag106", <StorageOrderModel>{
            "order": 106,
            "obtainable": true,
            "bag": "InvBag106",
            "displayName": "Wealthy Wallet"
        }),
        new StorageOrderBase("InvBag107", <StorageOrderModel>{
            "order": 107,
            "obtainable": true,
            "bag": "InvBag107",
            "displayName": "Prosperous Pouch"
        }),
        new StorageOrderBase("InvBag108", <StorageOrderModel>{
            "order": 108,
            "obtainable": true,
            "bag": "InvBag108",
            "displayName": "Sack of Success"
        }),
        new StorageOrderBase("InvBag113", <StorageOrderModel>{
            "order": 113,
            "obtainable": true,
            "bag": "InvBag113",
            "displayName": "Treasure Totebag"
        }),
        new StorageOrderBase("InvBag114", <StorageOrderModel>{
            "order": 114,
            "obtainable": true,
            "bag": "InvBag114",
            "displayName": "Rucksack of Riches"
        }),
        new StorageOrderBase("InvBag115", <StorageOrderModel>{
            "order": 115,
            "obtainable": true,
            "bag": "InvBag115",
            "displayName": "Loot Luggage"
        }),
        new StorageOrderBase("InvBag112", <StorageOrderModel>{
            "order": 112,
            "obtainable": true,
            "bag": "InvBag112",
            "displayName": "4th Anniversary Bag"
        }),
        new StorageOrderBase("InvStorage1", <StorageOrderModel>{
            "order": 0,
            "obtainable": true,
            "bag": "InvStorage1",
            "displayName": "Storage Chest 1"
        }),
        new StorageOrderBase("InvStorage2", <StorageOrderModel>{
            "order": 1,
            "obtainable": true,
            "bag": "InvStorage2",
            "displayName": "Storage Chest 2"
        }),
        new StorageOrderBase("InvStorage3", <StorageOrderModel>{
            "order": 2,
            "obtainable": true,
            "bag": "InvStorage3",
            "displayName": "Storage Chest 3"
        }),
        new StorageOrderBase("InvStorage4", <StorageOrderModel>{
            "order": 3,
            "obtainable": true,
            "bag": "InvStorage4",
            "displayName": "Storage Chest 4"
        }),
        new StorageOrderBase("InvStorage5", <StorageOrderModel>{
            "order": 4,
            "obtainable": true,
            "bag": "InvStorage5",
            "displayName": "Storage Chest 5"
        }),
        new StorageOrderBase("InvStorage6", <StorageOrderModel>{
            "order": 5,
            "obtainable": true,
            "bag": "InvStorage6",
            "displayName": "Storage Chest 6"
        }),
        new StorageOrderBase("InvStorage7", <StorageOrderModel>{
            "order": 6,
            "obtainable": true,
            "bag": "InvStorage7",
            "displayName": "Storage Chest 7"
        }),
        new StorageOrderBase("InvStorage8", <StorageOrderModel>{
            "order": 7,
            "obtainable": true,
            "bag": "InvStorage8",
            "displayName": "Storage Chest 8"
        }),
        new StorageOrderBase("InvStorage9", <StorageOrderModel>{
            "order": 8,
            "obtainable": true,
            "bag": "InvStorage9",
            "displayName": "Storage Chest 9"
        }),
        new StorageOrderBase("InvStorage10", <StorageOrderModel>{
            "order": 9,
            "obtainable": true,
            "bag": "InvStorage10",
            "displayName": "Storage Chest 10"
        }),
        new StorageOrderBase("InvStorage11", <StorageOrderModel>{
            "order": 10,
            "obtainable": true,
            "bag": "InvStorage11",
            "displayName": "Storage Chest 11"
        }),
        new StorageOrderBase("InvStorage12", <StorageOrderModel>{
            "order": 11,
            "obtainable": true,
            "bag": "InvStorage12",
            "displayName": "Storage Chest 12"
        }),
        new StorageOrderBase("InvStorage13", <StorageOrderModel>{
            "order": 12,
            "obtainable": true,
            "bag": "InvStorage13",
            "displayName": "Storage Chest 13"
        }),
        new StorageOrderBase("InvStorage14", <StorageOrderModel>{
            "order": 14,
            "obtainable": true,
            "bag": "InvStorage14",
            "displayName": "Storage Chest 14"
        }),
        new StorageOrderBase("InvStorage15", <StorageOrderModel>{
            "order": 13,
            "obtainable": true,
            "bag": "InvStorage15",
            "displayName": "Storage Chest 15"
        }),
        new StorageOrderBase("InvStorage16", <StorageOrderModel>{
            "order": 15,
            "obtainable": true,
            "bag": "InvStorage16",
            "displayName": "Storage Chest 16"
        }),
        new StorageOrderBase("InvStorage17", <StorageOrderModel>{
            "order": 16,
            "obtainable": true,
            "bag": "InvStorage17",
            "displayName": "Storage Chest 17"
        }),
        new StorageOrderBase("InvStorage18", <StorageOrderModel>{
            "order": 17,
            "obtainable": true,
            "bag": "InvStorage18",
            "displayName": "Storage Chest 18"
        }),
        new StorageOrderBase("InvStorage19", <StorageOrderModel>{
            "order": 18,
            "obtainable": true,
            "bag": "InvStorage19",
            "displayName": "Storage Chest 19"
        }),
        new StorageOrderBase("InvStorage20", <StorageOrderModel>{
            "order": 19,
            "obtainable": true,
            "bag": "InvStorage20",
            "displayName": "Storage Chest 20"
        }),
        new StorageOrderBase("InvStorage21", <StorageOrderModel>{
            "order": 20,
            "obtainable": true,
            "bag": "InvStorage21",
            "displayName": "Storage Chest 21"
        }),
        new StorageOrderBase("InvStorage22", <StorageOrderModel>{
            "order": 21,
            "obtainable": true,
            "bag": "InvStorage22",
            "displayName": "Storage Chest 22"
        }),
        new StorageOrderBase("InvStorage23", <StorageOrderModel>{
            "order": 22,
            "obtainable": true,
            "bag": "InvStorage23",
            "displayName": "Storage Chest 23"
        }),
        new StorageOrderBase("InvStorage24", <StorageOrderModel>{
            "order": 23,
            "obtainable": true,
            "bag": "InvStorage24",
            "displayName": "Storage Chest 24"
        }),
        new StorageOrderBase("InvStorage25", <StorageOrderModel>{
            "order": 24,
            "obtainable": true,
            "bag": "InvStorage25",
            "displayName": "Storage Chest 25"
        }),
        new StorageOrderBase("InvStorage26", <StorageOrderModel>{
            "order": 25,
            "obtainable": true,
            "bag": "InvStorage26",
            "displayName": "Storage Chest 26"
        }),
        new StorageOrderBase("InvStorage27", <StorageOrderModel>{
            "order": 26,
            "obtainable": true,
            "bag": "InvStorage27",
            "displayName": "Storage Chest 27"
        }),
        new StorageOrderBase("InvStorage28", <StorageOrderModel>{
            "order": 27,
            "obtainable": true,
            "bag": "InvStorage28",
            "displayName": "Storage Chest 28"
        }),
        new StorageOrderBase("InvStorage29", <StorageOrderModel>{
            "order": 28,
            "obtainable": false,
            "bag": "InvStorage29",
            "displayName": "Storage Chest 29"
        }),
        new StorageOrderBase("InvStorage30", <StorageOrderModel>{
            "order": 29,
            "obtainable": false,
            "bag": "InvStorage30",
            "displayName": "Storage Chest 30"
        }),
        new StorageOrderBase("InvStorage31", <StorageOrderModel>{
            "order": 30,
            "obtainable": true,
            "bag": "InvStorage31",
            "displayName": "Storage Chest 31"
        }),
        new StorageOrderBase("InvStorage32", <StorageOrderModel>{
            "order": 31,
            "obtainable": true,
            "bag": "InvStorage32",
            "displayName": "Storage Chest 32"
        }),
        new StorageOrderBase("InvStorage33", <StorageOrderModel>{
            "order": 32,
            "obtainable": true,
            "bag": "InvStorage33",
            "displayName": "Storage Chest 33"
        }),
        new StorageOrderBase("InvStorage34", <StorageOrderModel>{
            "order": 33,
            "obtainable": true,
            "bag": "InvStorage34",
            "displayName": "Storage Chest 34"
        }),
        new StorageOrderBase("InvStorage35", <StorageOrderModel>{
            "order": 34,
            "obtainable": true,
            "bag": "InvStorage35",
            "displayName": "Storage Chest 35"
        }),
        new StorageOrderBase("InvStorage36", <StorageOrderModel>{
            "order": 35,
            "obtainable": true,
            "bag": "InvStorage36",
            "displayName": "Storage Chest 36"
        }),
        new StorageOrderBase("InvStorage37", <StorageOrderModel>{
            "order": 36,
            "obtainable": true,
            "bag": "InvStorage37",
            "displayName": "Storage Chest 37"
        }),
        new StorageOrderBase("InvStorage38", <StorageOrderModel>{
            "order": 37,
            "obtainable": true,
            "bag": "InvStorage38",
            "displayName": "Storage Chest 38"
        }),
        new StorageOrderBase("InvStorage39", <StorageOrderModel>{
            "order": 38,
            "obtainable": true,
            "bag": "InvStorage39",
            "displayName": "Storage Chest 39"
        }),
        new StorageOrderBase("InvStorage40", <StorageOrderModel>{
            "order": 39,
            "obtainable": true,
            "bag": "InvStorage40",
            "displayName": "Storage Chest 40"
        }),
        new StorageOrderBase("InvStorage41", <StorageOrderModel>{
            "order": 40,
            "obtainable": true,
            "bag": "InvStorage41",
            "displayName": "Storage Chest 41"
        }),
        new StorageOrderBase("InvStorage42", <StorageOrderModel>{
            "order": 41,
            "obtainable": true,
            "bag": "InvStorage42",
            "displayName": "Storage Chest 42"
        }),
        new StorageOrderBase("InvStorageF", <StorageOrderModel>{
            "order": 100,
            "obtainable": true,
            "bag": "InvStorageF",
            "displayName": "Dank Paypay Chest"
        }),
        new StorageOrderBase("InvStorageS", <StorageOrderModel>{
            "order": 101,
            "obtainable": true,
            "bag": "InvStorageS",
            "displayName": "Gelatinous Chest"
        }),
        new StorageOrderBase("InvStorageC", <StorageOrderModel>{
            "order": 102,
            "obtainable": true,
            "bag": "InvStorageC",
            "displayName": "Cheesy Chest"
        }),
        new StorageOrderBase("InvStorageD", <StorageOrderModel>{
            "order": 103,
            "obtainable": true,
            "bag": "InvStorageD",
            "displayName": "Woodlin Chest"
        }),
        new StorageOrderBase("InvStorageN", <StorageOrderModel>{
            "order": 104,
            "obtainable": true,
            "bag": "InvStorageN",
            "displayName": "Ninja Chest"
        }),
        new StorageOrderBase("InvStorageH", <StorageOrderModel>{
            "order": 105,
            "obtainable": true,
            "bag": "InvStorageH",
            "displayName": "Holiday Chest"
        }),
        new StorageOrderBase("InvStorageL", <StorageOrderModel>{
            "order": 106,
            "obtainable": true,
            "bag": "InvStorageL",
            "displayName": "Valenslime Chest"
        }),
        new StorageOrderBase("InvStorageZ", <StorageOrderModel>{
            "order": 107,
            "obtainable": true,
            "bag": "InvStorageZ",
            "displayName": "Buried Treasure Chest"
        })    
]
}
