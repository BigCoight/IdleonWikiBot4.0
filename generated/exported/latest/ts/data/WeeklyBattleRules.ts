import { WeeklyBattleRulesRowModel } from '../model/weeklyBattleRulesRowModel';

export class WeeklyBattleRulesRowBase { constructor(public index: number, public data: WeeklyBattleRulesRowModel) { } }



export const initWeeklyBattleRules = () => {
    return [    
        new WeeklyBattleRulesRowBase(0, <WeeklyBattleRulesRowModel>{
            "base": 6,
            "offset": 1,
            "per": 3,
            "clouds": [
                1,
                11
            ],
            "difficulties": 5,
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
