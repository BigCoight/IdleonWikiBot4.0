import { CoralReefFillModel } from '../model/coralReefFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CoralReefFillBase { constructor(public index: number, public data: CoralReefFillModel) { } }



export const initCoralReefFillFacts = () => {
    return [    
        new CoralReefFillBase(0, <CoralReefFillModel>{
            "coral": 0,
            "mark": "{",
            "expression": "Math.round(m._customBlock_Thingies(\"GrindTimeDaily\",0,0))",
            "perLevel": undefined,
            "curve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoralReefFillBase(1, <CoralReefFillModel>{
            "coral": 1,
            "mark": "{",
            "expression": "c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][1])",
            "perLevel": 1,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoralReefFillBase(2, <CoralReefFillModel>{
            "coral": 4,
            "mark": "}",
            "expression": "Math.ceil(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])/4)",
            "perLevel": undefined,
            "curve": {
                "kind": "ceil",
                "per": 1,
                "base": 0,
                "every": 4,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoralReefFillBase(3, <CoralReefFillModel>{
            "coral": 4,
            "mark": "{",
            "expression": "3*c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])",
            "perLevel": 3,
            "curve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        })    
]
}
