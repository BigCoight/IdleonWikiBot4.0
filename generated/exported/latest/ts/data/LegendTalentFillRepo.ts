import { LegendTalentFillModel } from '../model/legendTalentFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class LegendTalentFillBase { constructor(public index: number, public data: LegendTalentFillModel) { } }



export const initLegendTalentFillRepo = () => {
    return [    
        new LegendTalentFillBase(0, <LegendTalentFillModel>{
            "index": 2,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new LegendTalentFillBase(1, <LegendTalentFillModel>{
            "index": 33,
            "curve": undefined
        }),
        new LegendTalentFillBase(2, <LegendTalentFillModel>{
            "index": 37,
            "curve": undefined
        }),
        new LegendTalentFillBase(3, <LegendTalentFillModel>{
            "index": 39,
            "curve": undefined
        })    
]
}
