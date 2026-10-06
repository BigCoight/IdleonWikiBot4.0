import { BreedingHeartModel } from '../model/breedingHeartModel';

export class BreedingHeartBase { constructor(public index: number, public data: BreedingHeartModel) { } }



export const initBreedingHeartFacts = () => {
    return [    
        new BreedingHeartBase(0, <BreedingHeartModel>{
            "heart": 0,
            "multiRequired": 1,
            "breedabilityRequired": 0
        }),
        new BreedingHeartBase(1, <BreedingHeartModel>{
            "heart": 1,
            "multiRequired": 2.000000001,
            "breedabilityRequired": 2.9722
        }),
        new BreedingHeartBase(2, <BreedingHeartModel>{
            "heart": 2,
            "multiRequired": 3.378414231,
            "breedabilityRequired": 25.591
        }),
        new BreedingHeartBase(3, <BreedingHeartModel>{
            "heart": 3,
            "multiRequired": 4.94822204,
            "breedabilityRequired": 230.7881
        }),
        new BreedingHeartBase(4, <BreedingHeartModel>{
            "heart": 4,
            "multiRequired": 6.65685425,
            "breedabilityRequired": 2445.852
        }),
        new BreedingHeartBase(5, <BreedingHeartModel>{
            "heart": 5,
            "multiRequired": 8.476743907,
            "breedabilityRequired": 30113.1433
        }),
        new BreedingHeartBase(6, <BreedingHeartModel>{
            "heart": 6,
            "multiRequired": 10.39050748,
            "breedabilityRequired": 421857.0282
        }),
        new BreedingHeartBase(7, <BreedingHeartModel>{
            "heart": 7,
            "multiRequired": 12.386035932,
            "breedabilityRequired": 6615176.2319
        }),
        new BreedingHeartBase(8, <BreedingHeartModel>{
            "heart": 8,
            "multiRequired": 14.454342645,
            "breedabilityRequired": 114686627.0217
        }),
        new BreedingHeartBase(9, <BreedingHeartModel>{
            "heart": 9,
            "multiRequired": 16.588457269,
            "breedabilityRequired": 2177232410.1512
        })    
]
}
