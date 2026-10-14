import { TalentPicksRecordModel } from '../model/talentPicksRecordModel';

export class TalentPicksRecordBase { constructor(public index: number, public data: TalentPicksRecordModel) { } }



export const initTalentPickFacts = () => {
    return [    
        new TalentPicksRecordBase(0, <TalentPicksRecordModel>{
            "skillTalent": 41,
            "firstSkill": 1,
            "lastSkill": 9,
            "godTalent": 505,
            "digits": 10
        })    
]
}
