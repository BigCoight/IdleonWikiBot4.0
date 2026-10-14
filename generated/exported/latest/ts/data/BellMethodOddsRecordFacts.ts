import { BellMethodOddsRecordModel } from '../model/bellMethodOddsRecordModel';

export class BellMethodOddsRecordBase { constructor(public index: number, public data: BellMethodOddsRecordModel) { } }



export const initBellMethodOddsRecordFacts = () => {
    return [    
        new BellMethodOddsRecordBase(0, <BellMethodOddsRecordModel>{
            "base": 0.6,
            "per": 0.8,
            "most": 0.9
        })    
]
}
