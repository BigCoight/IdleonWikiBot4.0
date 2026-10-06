import { DartsStreakModel } from '../model/dartsStreakModel';

export class DartsStreakBase { constructor(public index: number, public data: DartsStreakModel) { } }



export const initDartsStreakFacts = () => {
    return [    
        new DartsStreakBase(0, <DartsStreakModel>{
            "every": 3,
            "lives": 1,
            "points": 5,
            "items": []
        }),
        new DartsStreakBase(1, <DartsStreakModel>{
            "every": 9,
            "lives": 2,
            "points": 20,
            "items": [
                "Trophy24"
            ]
        })    
]
}
