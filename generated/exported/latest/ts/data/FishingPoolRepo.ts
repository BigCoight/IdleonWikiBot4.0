import { FishingPoolEntryModel } from '../model/fishingPoolEntryModel';

export class FishingPoolEntryBase { constructor(public index: number, public data: FishingPoolEntryModel) { } }



export const initFishingPoolRepo = () => {
    return [    
        new FishingPoolEntryBase(0, <FishingPoolEntryModel>{
            "fish": "Fish1",
            "pool": "FishSmall",
            "slot": 0,
            "expGiven": 4,
            "damageDealt": 25,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 0.002
        }),
        new FishingPoolEntryBase(1, <FishingPoolEntryModel>{
            "fish": "Fish2",
            "pool": "FishSmall",
            "slot": 1,
            "expGiven": 7,
            "damageDealt": 70,
            "efficiencyRequired": 50,
            "cardDrop": "CardsC9",
            "cardChance": 0.0018
        }),
        new FishingPoolEntryBase(2, <FishingPoolEntryModel>{
            "fish": "Fish3",
            "pool": "FishSmall",
            "slot": 2,
            "expGiven": 12,
            "damageDealt": 120,
            "efficiencyRequired": 200,
            "cardDrop": "CardsC10",
            "cardChance": 0.0016
        }),
        new FishingPoolEntryBase(3, <FishingPoolEntryModel>{
            "fish": "Fish4",
            "pool": "FishSmall",
            "slot": 3,
            "expGiven": 21,
            "damageDealt": 200,
            "efficiencyRequired": 400,
            "cardDrop": "CardsD11",
            "cardChance": 0.0014
        }),
        new FishingPoolEntryBase(4, <FishingPoolEntryModel>{
            "fish": "Fish5",
            "pool": "FishMed",
            "slot": 0,
            "expGiven": 35,
            "damageDealt": 300,
            "efficiencyRequired": 0,
            "cardDrop": "CardsF20",
            "cardChance": 0.001
        }),
        new FishingPoolEntryBase(5, <FishingPoolEntryModel>{
            "fish": "Fish6",
            "pool": "FishMed",
            "slot": 1,
            "expGiven": 60,
            "damageDealt": 750,
            "efficiencyRequired": 10000,
            "cardDrop": "CardsF21",
            "cardChance": 0.0004
        }),
        new FishingPoolEntryBase(6, <FishingPoolEntryModel>{
            "fish": "Fish7",
            "pool": "FishMed",
            "slot": 2,
            "expGiven": 92,
            "damageDealt": 1500,
            "efficiencyRequired": 50000,
            "cardDrop": "CardsF22",
            "cardChance": 0.0001
        }),
        new FishingPoolEntryBase(7, <FishingPoolEntryModel>{
            "fish": "Fish8",
            "pool": "FishMed",
            "slot": 3,
            "expGiven": 150,
            "damageDealt": 4000,
            "efficiencyRequired": 200000,
            "cardDrop": "CardsF23",
            "cardChance": 2.5e-05
        }),
        new FishingPoolEntryBase(8, <FishingPoolEntryModel>{
            "fish": "Fish9",
            "pool": "FishBig",
            "slot": 0,
            "expGiven": 450,
            "damageDealt": 5000,
            "efficiencyRequired": 0,
            "cardDrop": "CardsF30",
            "cardChance": 0.001
        }),
        new FishingPoolEntryBase(9, <FishingPoolEntryModel>{
            "fish": "Fish10",
            "pool": "FishBig",
            "slot": 1,
            "expGiven": 1600,
            "damageDealt": 6000,
            "efficiencyRequired": 1000000,
            "cardDrop": "CardsF31",
            "cardChance": 0.0004
        }),
        new FishingPoolEntryBase(10, <FishingPoolEntryModel>{
            "fish": "Fish11",
            "pool": "FishBig",
            "slot": 2,
            "expGiven": 3500,
            "damageDealt": 8000,
            "efficiencyRequired": 5000000,
            "cardDrop": "CardsF32",
            "cardChance": 0.0001
        }),
        new FishingPoolEntryBase(11, <FishingPoolEntryModel>{
            "fish": "Fish12",
            "pool": "FishBig",
            "slot": 3,
            "expGiven": 30000,
            "damageDealt": 10000,
            "efficiencyRequired": 30000000,
            "cardDrop": "CardsF33",
            "cardChance": 2.5e-05
        }),
        new FishingPoolEntryBase(12, <FishingPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 0,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(13, <FishingPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 1,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 400000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(14, <FishingPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 2,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 2000000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(15, <FishingPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 3,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 12000000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(16, <FishingPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 0,
            "expGiven": 500,
            "damageDealt": 1,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(17, <FishingPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 1,
            "expGiven": 501,
            "damageDealt": 1,
            "efficiencyRequired": 10000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(18, <FishingPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 2,
            "expGiven": 502,
            "damageDealt": 1,
            "efficiencyRequired": 11000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishingPoolEntryBase(19, <FishingPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 3,
            "expGiven": 503,
            "damageDealt": 1,
            "efficiencyRequired": 12000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        })    
]
}
