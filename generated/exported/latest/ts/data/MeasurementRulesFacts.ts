import { MeasurementRulesRecordModel } from '../model/measurementRulesRecordModel';

export class MeasurementRulesRecordBase { constructor(public index: number, public data: MeasurementRulesRecordModel) { } }



export const initMeasurementRulesFacts = () => {
    return [    
        new MeasurementRulesRecordBase(0, <MeasurementRulesRecordModel>{
            "types": {
                "0": "(log(max(L, 1)) / 2.30259)",
                "1": "L/14",
                "2": "L/500",
                "3": "L/2500",
                "4": "L/5000+max(0,L-18000)/1500",
                "5": undefined,
                "6": "L/125",
                "7": "(log(max(L, 1)) / 2.30259)/2",
                "8": "L/150",
                "9": "L/6",
                "10": "max(0,(log(max(L, 1)) / 2.30259)-2)"
            },
            "below": 5,
            "low": 18,
            "high": 8,
            "per": 100
        })    
]
}
