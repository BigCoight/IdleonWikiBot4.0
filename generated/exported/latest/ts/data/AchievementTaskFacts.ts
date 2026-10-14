import { AchievementTaskModel } from '../model/achievementTaskModel';

export class AchievementTaskBase { constructor(public index: number, public data: AchievementTaskModel) { } }



export const initAchievementTaskFacts = () => {
    return [    
        new AchievementTaskBase(0, <AchievementTaskModel>{
            "task": 7,
            "perWorld": 70,
            "counted": 420,
            "skipped": "FILLERZZZ_ACH"
        })    
]
}
