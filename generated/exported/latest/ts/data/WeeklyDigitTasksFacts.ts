import { WeeklyDigitTasksModel } from '../model/weeklyDigitTasksModel';

export class WeeklyDigitTasksBase { constructor(public index: number, public data: WeeklyDigitTasksModel) { } }



export const initWeeklyDigitTasksFacts = () => {
    return [    
        new WeeklyDigitTasksBase(0, <WeeklyDigitTasksModel>{
            "tasks": [
                17,
                19,
                20,
                21,
                22,
                23
            ],
            "logDivisor": 2.30259
        })    
]
}
