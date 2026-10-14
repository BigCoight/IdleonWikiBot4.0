import { HarpRulesRecordModel } from '../model/harpRulesRecordModel';

export class HarpRulesRecordBase { constructor(public index: number, public data: HarpRulesRecordModel) { } }



export const initHarpRulesRecordFacts = () => {
    return [    
        new HarpRulesRecordBase(0, <HarpRulesRecordModel>{
            "divisor": 4,
            "opalBase": 0.2
        })    
]
}
