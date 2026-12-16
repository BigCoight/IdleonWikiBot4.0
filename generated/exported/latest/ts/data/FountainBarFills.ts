import { FountainBarFillModel } from '../model/fountainBarFillModel';
import { GameText } from '../model/gameText';
import { StatBonusGrantModel } from '../model/statBonusGrantModel';

export class FountainBarFillBase { constructor(public index: number, public data: FountainBarFillModel) { } }



export const initFountainBarFills = () => {
    return [    
        new FountainBarFillBase(0, <FountainBarFillModel>{
            "bar": 1,
            "water": 1,
            "index": 10,
            "name": new GameText("Marble Filling"),
            "sources": [],
            "needs": 36000,
            "perSecond": 1
        }),
        new FountainBarFillBase(1, <FountainBarFillModel>{
            "bar": 2,
            "water": 2,
            "index": 12,
            "name": new GameText("Rubber Ducky"),
            "sources": [],
            "needs": 90000,
            "perSecond": 1
        })    
]
}
