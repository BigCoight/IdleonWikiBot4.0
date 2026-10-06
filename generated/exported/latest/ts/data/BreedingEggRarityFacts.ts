import { BreedingEggRarityModel } from '../model/breedingEggRarityModel';

export class BreedingEggRarityBase { constructor(public index: number, public data: BreedingEggRarityModel) { } }



export const initBreedingEggRarityFacts = () => {
    return [    
        new BreedingEggRarityBase(0, <BreedingEggRarityModel>{
            "rarity": 1,
            "expMultiplier": 1.85,
            "powerMultiplier": 1.2,
            "rankUpChance": 0.09,
            "nextPetMultiplier": 1.2513717421124828
        }),
        new BreedingEggRarityBase(1, <BreedingEggRarityModel>{
            "rarity": 2,
            "expMultiplier": 3.4225000000000003,
            "powerMultiplier": 1.4,
            "rankUpChance": 0.026999999999999996,
            "nextPetMultiplier": 1.7475454505853496
        }),
        new BreedingEggRarityBase(2, <BreedingEggRarityModel>{
            "rarity": 3,
            "expMultiplier": 6.331625000000001,
            "powerMultiplier": 1.9000000000000001,
            "rankUpChance": 0.0081,
            "nextPetMultiplier": 3.1638841804365194
        }),
        new BreedingEggRarityBase(3, <BreedingEggRarityModel>{
            "rarity": 4,
            "expMultiplier": 11.713506250000002,
            "powerMultiplier": 2.1,
            "rankUpChance": 0.0024299999999999994,
            "nextPetMultiplier": 8.359756819322012
        }),
        new BreedingEggRarityBase(4, <BreedingEggRarityModel>{
            "rarity": 5,
            "expMultiplier": 21.669986562500004,
            "powerMultiplier": 2.3,
            "rankUpChance": 0.0007289999999999998,
            "nextPetMultiplier": 24.813037930939437
        }),
        new BreedingEggRarityBase(5, <BreedingEggRarityModel>{
            "rarity": 6,
            "expMultiplier": 40.08947514062501,
            "powerMultiplier": 2.5,
            "rankUpChance": 0.00021869999999999995,
            "nextPetMultiplier": 68.07150876661883
        }),
        new BreedingEggRarityBase(6, <BreedingEggRarityModel>{
            "rarity": 7,
            "expMultiplier": 74.16552901015628,
            "powerMultiplier": 3,
            "rankUpChance": 6.560999999999998e-05,
            "nextPetMultiplier": 166.19542403434014
        }),
        new BreedingEggRarityBase(7, <BreedingEggRarityModel>{
            "rarity": 8,
            "expMultiplier": 137.20622866878912,
            "powerMultiplier": 3.2,
            "rankUpChance": 1.9682999999999994e-05,
            "nextPetMultiplier": 365.1887577546931
        }),
        new BreedingEggRarityBase(8, <BreedingEggRarityModel>{
            "rarity": 9,
            "expMultiplier": 253.83152303725987,
            "powerMultiplier": 3.4,
            "rankUpChance": 5.9048999999999975e-06,
            "nextPetMultiplier": 735.4185055418816
        }),
        new BreedingEggRarityBase(9, <BreedingEggRarityModel>{
            "rarity": 10,
            "expMultiplier": 469.5883176189308,
            "powerMultiplier": 3.6,
            "rankUpChance": 1.7714699999999993e-06,
            "nextPetMultiplier": 1379.0218285616274
        }),
        new BreedingEggRarityBase(10, <BreedingEggRarityModel>{
            "rarity": 11,
            "expMultiplier": 868.738387595022,
            "powerMultiplier": 4.1,
            "rankUpChance": 5.314409999999998e-07,
            "nextPetMultiplier": 2438.3009497792523
        })    
]
}
