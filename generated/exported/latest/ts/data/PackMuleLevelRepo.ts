import { PackMuleLevelModel } from '../model/packMuleLevelModel';

export class PackMuleLevelBase { constructor(public index: number, public data: PackMuleLevelModel) { } }



export const initPackMuleLevelRepo = () => {
    return [    
        new PackMuleLevelBase(0, <PackMuleLevelModel>{
            "level": 1,
            "items": 3,
            "fewest": 1,
            "lowest": 1,
            "tab2": 1,
            "tab3": 1,
            "tab4": 1
        }),
        new PackMuleLevelBase(1, <PackMuleLevelModel>{
            "level": 2,
            "items": 8,
            "fewest": 60,
            "lowest": 1,
            "tab2": 3,
            "tab3": 3,
            "tab4": 3
        }),
        new PackMuleLevelBase(2, <PackMuleLevelModel>{
            "level": 3,
            "items": 14,
            "fewest": 60,
            "lowest": 2,
            "tab2": 4,
            "tab3": 6,
            "tab4": 6
        }),
        new PackMuleLevelBase(3, <PackMuleLevelModel>{
            "level": 4,
            "items": 24,
            "fewest": 60,
            "lowest": 50,
            "tab2": 9,
            "tab3": 10,
            "tab4": 10
        }),
        new PackMuleLevelBase(4, <PackMuleLevelModel>{
            "level": 5,
            "items": 34,
            "fewest": 60,
            "lowest": 50,
            "tab2": 11,
            "tab3": 13,
            "tab4": 13
        }),
        new PackMuleLevelBase(5, <PackMuleLevelModel>{
            "level": 6,
            "items": 45,
            "fewest": 80,
            "lowest": 50,
            "tab2": 13,
            "tab3": 15,
            "tab4": 15
        }),
        new PackMuleLevelBase(6, <PackMuleLevelModel>{
            "level": 7,
            "items": 55,
            "fewest": 80,
            "lowest": 50,
            "tab2": 15,
            "tab3": 17,
            "tab4": 17
        }),
        new PackMuleLevelBase(7, <PackMuleLevelModel>{
            "level": 8,
            "items": 70,
            "fewest": 80,
            "lowest": 50,
            "tab2": 17,
            "tab3": 23,
            "tab4": 24
        }),
        new PackMuleLevelBase(8, <PackMuleLevelModel>{
            "level": 9,
            "items": 90,
            "fewest": 80,
            "lowest": 50,
            "tab2": 23,
            "tab3": 36,
            "tab4": 44
        }),
        new PackMuleLevelBase(9, <PackMuleLevelModel>{
            "level": 10,
            "items": 110,
            "fewest": 80,
            "lowest": 50,
            "tab2": 30,
            "tab3": 49,
            "tab4": 60
        })    
]
}
