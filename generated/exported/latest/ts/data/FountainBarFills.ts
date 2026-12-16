import { FountainBarFillsRowModel } from '../model/fountainBarFillsRowModel';
import { StatBonusGrantModel } from '../model/statBonusGrantModel';

export class FountainBarFillsRowBase { constructor(public index: number, public data: FountainBarFillsRowModel) { } }



export const initFountainBarFills = () => {
    return [    
        new FountainBarFillsRowBase(0, <FountainBarFillsRowModel>{
            "bar": 1,
            "upgrade": "1:10",
            "sources": [],
            "needs": 36000,
            "perSecond": 1
        }),
        new FountainBarFillsRowBase(1, <FountainBarFillsRowModel>{
            "bar": 2,
            "upgrade": "2:12",
            "sources": [],
            "needs": 90000,
            "perSecond": 1
        })    
]
}
