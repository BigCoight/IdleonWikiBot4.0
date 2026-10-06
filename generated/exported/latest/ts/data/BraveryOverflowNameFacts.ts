import { BraveryOverflowNameModel } from '../model/braveryOverflowNameModel';

export class BraveryOverflowNameBase { constructor(public index: number, public data: BraveryOverflowNameModel) { } }



export const initBraveryOverflowNameFacts = () => {
    return [    
        new BraveryOverflowNameBase(0, <BraveryOverflowNameModel>{
            "prefix": ";]_BORED_GAMER_",
            "namesList": 33
        })    
]
}
