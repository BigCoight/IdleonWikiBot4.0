import { FishPoolEntryModel } from '../model/fishPoolEntryModel';

export class FishPoolEntryBase { constructor(public index: number, public data: FishPoolEntryModel) { } }



export const initFishPoolRepo = () => {
    return [    
        new FishPoolEntryBase(0, <FishPoolEntryModel>{
            "fish": "Fish1",
            "pool": "FishSmall",
            "slot": 0,
            "expGiven": 4,
            "damageDealt": 25,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 0.002
        }),
        new FishPoolEntryBase(1, <FishPoolEntryModel>{
            "fish": "Fish2",
            "pool": "FishSmall",
            "slot": 1,
            "expGiven": 7,
            "damageDealt": 70,
            "efficiencyRequired": 50,
            "cardDrop": "CardsC9",
            "cardChance": 0.0018
        }),
        new FishPoolEntryBase(2, <FishPoolEntryModel>{
            "fish": "Fish3",
            "pool": "FishSmall",
            "slot": 2,
            "expGiven": 12,
            "damageDealt": 120,
            "efficiencyRequired": 200,
            "cardDrop": "CardsC10",
            "cardChance": 0.0016
        }),
        new FishPoolEntryBase(3, <FishPoolEntryModel>{
            "fish": "Fish4",
            "pool": "FishSmall",
            "slot": 3,
            "expGiven": 21,
            "damageDealt": 200,
            "efficiencyRequired": 400,
            "cardDrop": "CardsD11",
            "cardChance": 0.0014
        }),
        new FishPoolEntryBase(4, <FishPoolEntryModel>{
            "fish": "Fish5",
            "pool": "FishMed",
            "slot": 0,
            "expGiven": 35,
            "damageDealt": 300,
            "efficiencyRequired": 0,
            "cardDrop": "CardsF20",
            "cardChance": 0.001
        }),
        new FishPoolEntryBase(5, <FishPoolEntryModel>{
            "fish": "Fish6",
            "pool": "FishMed",
            "slot": 1,
            "expGiven": 60,
            "damageDealt": 750,
            "efficiencyRequired": 10000,
            "cardDrop": "CardsF21",
            "cardChance": 0.0004
        }),
        new FishPoolEntryBase(6, <FishPoolEntryModel>{
            "fish": "Fish7",
            "pool": "FishMed",
            "slot": 2,
            "expGiven": 92,
            "damageDealt": 1500,
            "efficiencyRequired": 50000,
            "cardDrop": "CardsF22",
            "cardChance": 0.0001
        }),
        new FishPoolEntryBase(7, <FishPoolEntryModel>{
            "fish": "Fish8",
            "pool": "FishMed",
            "slot": 3,
            "expGiven": 150,
            "damageDealt": 4000,
            "efficiencyRequired": 200000,
            "cardDrop": "CardsF23",
            "cardChance": 2.5e-05
        }),
        new FishPoolEntryBase(8, <FishPoolEntryModel>{
            "fish": "Fish9",
            "pool": "FishBig",
            "slot": 0,
            "expGiven": 450,
            "damageDealt": 5000,
            "efficiencyRequired": 0,
            "cardDrop": "CardsF30",
            "cardChance": 0.001
        }),
        new FishPoolEntryBase(9, <FishPoolEntryModel>{
            "fish": "Fish10",
            "pool": "FishBig",
            "slot": 1,
            "expGiven": 1600,
            "damageDealt": 6000,
            "efficiencyRequired": 1000000,
            "cardDrop": "CardsF31",
            "cardChance": 0.0004
        }),
        new FishPoolEntryBase(10, <FishPoolEntryModel>{
            "fish": "Fish11",
            "pool": "FishBig",
            "slot": 2,
            "expGiven": 3500,
            "damageDealt": 8000,
            "efficiencyRequired": 5000000,
            "cardDrop": "CardsF32",
            "cardChance": 0.0001
        }),
        new FishPoolEntryBase(11, <FishPoolEntryModel>{
            "fish": "Fish12",
            "pool": "FishBig",
            "slot": 3,
            "expGiven": 30000,
            "damageDealt": 10000,
            "efficiencyRequired": 30000000,
            "cardDrop": "CardsF33",
            "cardChance": 2.5e-05
        }),
        new FishPoolEntryBase(12, <FishPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 0,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(13, <FishPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 1,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 400000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(14, <FishPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 2,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 2000000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(15, <FishPoolEntryModel>{
            "fish": "Fish13",
            "pool": "FishEquinox",
            "slot": 3,
            "expGiven": 2000,
            "damageDealt": 1,
            "efficiencyRequired": 12000000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(16, <FishPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 0,
            "expGiven": 500,
            "damageDealt": 1,
            "efficiencyRequired": 0,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(17, <FishPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 1,
            "expGiven": 501,
            "damageDealt": 1,
            "efficiencyRequired": 10000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(18, <FishPoolEntryModel>{
            "fish": "Fish14",
            "pool": "MotherlodeFISH",
            "slot": 2,
            "expGiven": 502,
            "damageDealt": 1,
            "efficiencyRequired": 11000,
            "cardDrop": "CardsC8",
            "cardChance": 1e-08
        }),
        new FishPoolEntryBase(19, <FishPoolEntryModel>{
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
