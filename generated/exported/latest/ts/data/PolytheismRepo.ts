import { LevelCurveModel } from '../model/levelCurveModel';
import { PolytheismModel } from '../model/polytheismModel';

export class PolytheismBase { constructor(public index: number, public data: PolytheismModel) { } }



export const initPolytheismRepo = () => {
    return [    
        new PolytheismBase(0, <PolytheismModel>{
            "talent": 505,
            "name": "Polytheism",
            "bonus": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "factor": "1 + bonus / 100"
        })    
]
}
