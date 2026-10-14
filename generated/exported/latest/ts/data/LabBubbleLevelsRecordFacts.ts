import { LabBubbleLevelsRecordModel } from '../model/labBubbleLevelsRecordModel';

export class LabBubbleLevelsRecordBase { constructor(public index: number, public data: LabBubbleLevelsRecordModel) { } }



export const initLabBubbleLevelsRecordFacts = () => {
    return [    
        new LabBubbleLevelsRecordBase(0, <LabBubbleLevelsRecordModel>{
            "leastBubbles": 3,
            "mostBubbles": 10,
            "firstBubbles": 15,
            "wideBubbles": 30,
            "wideChance": 0.15,
            "node": 3,
            "leastLevel": 2,
            "belowLevel": 10000
        })    
]
}
