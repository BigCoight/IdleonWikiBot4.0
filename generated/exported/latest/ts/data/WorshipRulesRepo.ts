import { WorshipRulesModel } from '../model/worshipRulesModel';

export class WorshipRulesBase { constructor(public index: number, public data: WorshipRulesModel) { } }



export const initWorshipRulesRepo = () => {
    return [    
        new WorshipRulesBase(0, <WorshipRulesModel>{
            "prayerSlotLevels": [
                1,
                60,
                85,
                110,
                150,
                170,
                200,
                250,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        })    
]
}
