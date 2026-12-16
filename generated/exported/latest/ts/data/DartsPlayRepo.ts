import { DartsPlayModel } from '../model/dartsPlayModel';
import { DartsStreakModel } from '../model/dartsStreakModel';

export class DartsPlayBase { constructor(public index: number, public data: DartsPlayModel) { } }



export const initDartsPlayRepo = () => {
    return [    
        new DartsPlayBase(0, <DartsPlayModel>{
            "every": 6,
            "newWindChance": 0.6,
            "streaks": [
                {
                    "every": 3,
                    "lives": 1,
                    "points": 5,
                    "items": []
                },
                {
                    "every": 9,
                    "lives": 2,
                    "points": 20,
                    "items": [
                        "Trophy24"
                    ]
                }
            ]
        })    
]
}
