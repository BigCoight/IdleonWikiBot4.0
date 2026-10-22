import { TinyCogRollModel } from '../model/tinyCogRollModel';

export class TinyCogRollBase { constructor(public index: number, public data: TinyCogRollModel) { } }



export const initTinyCogRollFacts = () => {
    return [    
        new TinyCogRollBase(0, <TinyCogRollModel>{
            "startCap": 2,
            "gridBonus": 69,
            "jellyBonus": 29,
            "climbs": 9,
            "climbUnlock": undefined,
            "climbChance": 0.5,
            "kinds": 3,
            "tierCap": 9,
            "capUnlock": 21
        })    
]
}
