import { FountainBarModel } from '../model/fountainBarModel';
import { GameText } from '../model/gameText';
import { StatBonusGrantModel } from '../model/statBonusGrantModel';

export class FountainBarBase { constructor(public index: number, public data: FountainBarModel) { } }



export const initFountainBarRepo = () => {
    return [    
        new FountainBarBase(0, <FountainBarModel>{
            "bar": 1,
            "water": 1,
            "index": 10,
            "name": new GameText("Marble Filling"),
            "sources": []
        }),
        new FountainBarBase(1, <FountainBarModel>{
            "bar": 2,
            "water": 2,
            "index": 12,
            "name": new GameText("Rubber Ducky"),
            "sources": []
        })    
]
}
