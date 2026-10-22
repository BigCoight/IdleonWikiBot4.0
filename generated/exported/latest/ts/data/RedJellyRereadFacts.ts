import { RedJellyRereadModel } from '../model/redJellyRereadModel';

export class RedJellyRereadBase { constructor(public index: number, public data: RedJellyRereadModel) { } }



export const initRedJellyRereadFacts = () => {
    return [    
        new RedJellyRereadBase(0, <RedJellyRereadModel>{
            "divisor": 3,
            "spread": 3,
            "most": 7,
            "cap": 0.5,
            "offset": 0.5,
            "over": 4,
            "column": 5,
            "power": 0.74,
            "jelly": 2,
            "days": 6
        })    
]
}
