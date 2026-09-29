import { CharacterSlotModel } from '../model/characterSlotModel';

export class CharacterSlotBase { constructor(public index: number, public data: CharacterSlotModel) { } }



export const initCharacterSlotRepo = () => {
    return [    
        new CharacterSlotBase(0, <CharacterSlotModel>{
            "index": 0,
            "familyLevelRequired": 0
        }),
        new CharacterSlotBase(1, <CharacterSlotModel>{
            "index": 1,
            "familyLevelRequired": 8
        }),
        new CharacterSlotBase(2, <CharacterSlotModel>{
            "index": 2,
            "familyLevelRequired": 30
        }),
        new CharacterSlotBase(3, <CharacterSlotModel>{
            "index": 3,
            "familyLevelRequired": 70
        }),
        new CharacterSlotBase(4, <CharacterSlotModel>{
            "index": 4,
            "familyLevelRequired": 150
        }),
        new CharacterSlotBase(5, <CharacterSlotModel>{
            "index": 5,
            "familyLevelRequired": 300
        }),
        new CharacterSlotBase(6, <CharacterSlotModel>{
            "index": 6,
            "familyLevelRequired": 500
        }),
        new CharacterSlotBase(7, <CharacterSlotModel>{
            "index": 7,
            "familyLevelRequired": 750
        }),
        new CharacterSlotBase(8, <CharacterSlotModel>{
            "index": 8,
            "familyLevelRequired": 1100
        }),
        new CharacterSlotBase(9, <CharacterSlotModel>{
            "index": 9,
            "familyLevelRequired": 1500
        }),
        new CharacterSlotBase(10, <CharacterSlotModel>{
            "index": 10,
            "familyLevelRequired": 5000
        }),
        new CharacterSlotBase(11, <CharacterSlotModel>{
            "index": 11,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(12, <CharacterSlotModel>{
            "index": 12,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(13, <CharacterSlotModel>{
            "index": 13,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(14, <CharacterSlotModel>{
            "index": 14,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(15, <CharacterSlotModel>{
            "index": 15,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(16, <CharacterSlotModel>{
            "index": 16,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(17, <CharacterSlotModel>{
            "index": 17,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(18, <CharacterSlotModel>{
            "index": 18,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(19, <CharacterSlotModel>{
            "index": 19,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(20, <CharacterSlotModel>{
            "index": 20,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(21, <CharacterSlotModel>{
            "index": 21,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(22, <CharacterSlotModel>{
            "index": 22,
            "familyLevelRequired": undefined
        }),
        new CharacterSlotBase(23, <CharacterSlotModel>{
            "index": 23,
            "familyLevelRequired": 6000
        }),
        new CharacterSlotBase(24, <CharacterSlotModel>{
            "index": 24,
            "familyLevelRequired": 7000
        }),
        new CharacterSlotBase(25, <CharacterSlotModel>{
            "index": 25,
            "familyLevelRequired": 8000
        }),
        new CharacterSlotBase(26, <CharacterSlotModel>{
            "index": 26,
            "familyLevelRequired": 9000
        }),
        new CharacterSlotBase(27, <CharacterSlotModel>{
            "index": 27,
            "familyLevelRequired": 10000
        }),
        new CharacterSlotBase(28, <CharacterSlotModel>{
            "index": 28,
            "familyLevelRequired": 12500
        }),
        new CharacterSlotBase(29, <CharacterSlotModel>{
            "index": 29,
            "familyLevelRequired": 15000
        }),
        new CharacterSlotBase(30, <CharacterSlotModel>{
            "index": 30,
            "familyLevelRequired": 25000
        }),
        new CharacterSlotBase(31, <CharacterSlotModel>{
            "index": 31,
            "familyLevelRequired": 50000
        }),
        new CharacterSlotBase(32, <CharacterSlotModel>{
            "index": 32,
            "familyLevelRequired": 75000
        }),
        new CharacterSlotBase(33, <CharacterSlotModel>{
            "index": 33,
            "familyLevelRequired": 100000
        }),
        new CharacterSlotBase(34, <CharacterSlotModel>{
            "index": 34,
            "familyLevelRequired": 150000
        }),
        new CharacterSlotBase(35, <CharacterSlotModel>{
            "index": 35,
            "familyLevelRequired": 200000
        }),
        new CharacterSlotBase(36, <CharacterSlotModel>{
            "index": 36,
            "familyLevelRequired": 500000
        }),
        new CharacterSlotBase(37, <CharacterSlotModel>{
            "index": 37,
            "familyLevelRequired": 1000000
        })    
]
}
