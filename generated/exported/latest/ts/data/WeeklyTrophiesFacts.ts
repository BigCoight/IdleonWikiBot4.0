import { WeeklyTrophiesModel } from '../model/weeklyTrophiesModel';

export class WeeklyTrophiesBase { constructor(public index: number, public data: WeeklyTrophiesModel) { } }



export const initWeeklyTrophiesFacts = () => {
    return [    
        new WeeklyTrophiesBase(0, <WeeklyTrophiesModel>{
            "base": 6,
            "offset": 1,
            "per": 3,
            "clouds": [
                1,
                11
            ],
            "difficulties": 5
        })    
]
}
