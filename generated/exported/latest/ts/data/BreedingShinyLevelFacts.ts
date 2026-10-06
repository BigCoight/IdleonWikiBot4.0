import { BreedingShinyLevelModel } from '../model/breedingShinyLevelModel';

export class BreedingShinyLevelBase { constructor(public index: number, public data: BreedingShinyLevelModel) { } }



export const initBreedingShinyLevelFacts = () => {
    return [    
        new BreedingShinyLevelBase(0, <BreedingShinyLevelModel>{
            "level": 2,
            "daysExceeded": 3
        }),
        new BreedingShinyLevelBase(1, <BreedingShinyLevelModel>{
            "level": 3,
            "daysExceeded": 11
        }),
        new BreedingShinyLevelBase(2, <BreedingShinyLevelModel>{
            "level": 4,
            "daysExceeded": 33
        }),
        new BreedingShinyLevelBase(3, <BreedingShinyLevelModel>{
            "level": 5,
            "daysExceeded": 85
        }),
        new BreedingShinyLevelBase(4, <BreedingShinyLevelModel>{
            "level": 6,
            "daysExceeded": 200
        }),
        new BreedingShinyLevelBase(5, <BreedingShinyLevelModel>{
            "level": 7,
            "daysExceeded": 448
        }),
        new BreedingShinyLevelBase(6, <BreedingShinyLevelModel>{
            "level": 8,
            "daysExceeded": 964
        }),
        new BreedingShinyLevelBase(7, <BreedingShinyLevelModel>{
            "level": 9,
            "daysExceeded": 2013
        }),
        new BreedingShinyLevelBase(8, <BreedingShinyLevelModel>{
            "level": 10,
            "daysExceeded": 4107
        }),
        new BreedingShinyLevelBase(9, <BreedingShinyLevelModel>{
            "level": 11,
            "daysExceeded": 8227
        }),
        new BreedingShinyLevelBase(10, <BreedingShinyLevelModel>{
            "level": 12,
            "daysExceeded": 16234
        }),
        new BreedingShinyLevelBase(11, <BreedingShinyLevelModel>{
            "level": 13,
            "daysExceeded": 31633
        }),
        new BreedingShinyLevelBase(12, <BreedingShinyLevelModel>{
            "level": 14,
            "daysExceeded": 60989
        }),
        new BreedingShinyLevelBase(13, <BreedingShinyLevelModel>{
            "level": 15,
            "daysExceeded": 116522
        }),
        new BreedingShinyLevelBase(14, <BreedingShinyLevelModel>{
            "level": 16,
            "daysExceeded": 220874
        }),
        new BreedingShinyLevelBase(15, <BreedingShinyLevelModel>{
            "level": 17,
            "daysExceeded": 415802
        }),
        new BreedingShinyLevelBase(16, <BreedingShinyLevelModel>{
            "level": 18,
            "daysExceeded": 778022
        }),
        new BreedingShinyLevelBase(17, <BreedingShinyLevelModel>{
            "level": 19,
            "daysExceeded": 1447955
        }),
        new BreedingShinyLevelBase(18, <BreedingShinyLevelModel>{
            "level": 20,
            "daysExceeded": 2681786
        })    
]
}
