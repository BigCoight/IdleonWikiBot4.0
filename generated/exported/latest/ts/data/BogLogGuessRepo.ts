import { BogLogGuessModel } from '../model/bogLogGuessModel';

export class BogLogGuessBase { constructor(public index: number, public data: BogLogGuessModel) { } }



export const initBogLogGuessRepo = () => {
    return [    
        new BogLogGuessBase(0, <BogLogGuessModel>{
            "guess": 1,
            "deathCards": 1,
            "hoursWon": 1
        }),
        new BogLogGuessBase(1, <BogLogGuessModel>{
            "guess": 2,
            "deathCards": 1,
            "hoursWon": 1
        }),
        new BogLogGuessBase(2, <BogLogGuessModel>{
            "guess": 3,
            "deathCards": 1,
            "hoursWon": 2
        }),
        new BogLogGuessBase(3, <BogLogGuessModel>{
            "guess": 4,
            "deathCards": 2,
            "hoursWon": 3
        }),
        new BogLogGuessBase(4, <BogLogGuessModel>{
            "guess": 5,
            "deathCards": 3,
            "hoursWon": 5
        }),
        new BogLogGuessBase(5, <BogLogGuessModel>{
            "guess": 6,
            "deathCards": 4,
            "hoursWon": 8
        }),
        new BogLogGuessBase(6, <BogLogGuessModel>{
            "guess": 7,
            "deathCards": 5,
            "hoursWon": 12
        }),
        new BogLogGuessBase(7, <BogLogGuessModel>{
            "guess": 8,
            "deathCards": 7,
            "hoursWon": 24
        }),
        new BogLogGuessBase(8, <BogLogGuessModel>{
            "guess": 9,
            "deathCards": 8,
            "hoursWon": 36
        }),
        new BogLogGuessBase(9, <BogLogGuessModel>{
            "guess": 10,
            "deathCards": 9,
            "hoursWon": 72
        }),
        new BogLogGuessBase(10, <BogLogGuessModel>{
            "guess": 11,
            "deathCards": 9,
            "hoursWon": 96
        }),
        new BogLogGuessBase(11, <BogLogGuessModel>{
            "guess": 12,
            "deathCards": 9,
            "hoursWon": 96
        }),
        new BogLogGuessBase(12, <BogLogGuessModel>{
            "guess": 13,
            "deathCards": 9,
            "hoursWon": 120
        })    
]
}
