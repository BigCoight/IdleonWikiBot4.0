import { FountainBarModel } from '../model/fountainBarModel';
import { StatBonusGrantModel } from '../model/statBonusGrantModel';

export class FountainBarBase { constructor(public index: number, public data: FountainBarModel) { } }



export const initFountainBarRepo = () => {
    return [    
        new FountainBarBase(0, <FountainBarModel>{
            "bar": 1,
            "upgrade": "1:10",
            "sources": []
        }),
        new FountainBarBase(1, <FountainBarModel>{
            "bar": 2,
            "upgrade": "2:12",
            "sources": []
        })    
]
}
