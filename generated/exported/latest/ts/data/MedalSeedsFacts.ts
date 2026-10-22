import { MedalSeedsModel } from '../model/medalSeedsModel';

export class MedalSeedsBase { constructor(public index: number, public data: MedalSeedsModel) { } }



export const initMedalSeedsFacts = () => {
    return [    
        new MedalSeedsBase(0, <MedalSeedsModel>{
            "cap": 50,
            "tunnel": 3,
            "levelled": 6,
            "medal": 6
        })    
]
}
