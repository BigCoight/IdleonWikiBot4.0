import { PenPalsBonusModel } from '../model/penPalsBonusModel';

export class PenPalsBonusBase { constructor(public index: number, public data: PenPalsBonusModel) { } }



export const initPenPalsBonusRepo = () => {
    return [    
        new PenPalsBonusBase(0, <PenPalsBonusModel>{
            "index": 0,
            "score": 25,
            "amount": 5
        }),
        new PenPalsBonusBase(1, <PenPalsBonusModel>{
            "index": 1,
            "score": 50,
            "amount": 5
        }),
        new PenPalsBonusBase(2, <PenPalsBonusModel>{
            "index": 2,
            "score": 75,
            "amount": 15
        }),
        new PenPalsBonusBase(3, <PenPalsBonusModel>{
            "index": 3,
            "score": 100,
            "amount": 5
        }),
        new PenPalsBonusBase(4, <PenPalsBonusModel>{
            "index": 4,
            "score": 125,
            "amount": 1
        }),
        new PenPalsBonusBase(5, <PenPalsBonusModel>{
            "index": 5,
            "score": 150,
            "amount": 15
        }),
        new PenPalsBonusBase(6, <PenPalsBonusModel>{
            "index": 6,
            "score": 175,
            "amount": 5
        }),
        new PenPalsBonusBase(7, <PenPalsBonusModel>{
            "index": 7,
            "score": 200,
            "amount": 1
        }),
        new PenPalsBonusBase(8, <PenPalsBonusModel>{
            "index": 8,
            "score": 225,
            "amount": 1
        })    
]
}
