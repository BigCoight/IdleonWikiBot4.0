import { CoralReefFillModel } from '../model/coralReefFillModel';

export class CoralReefFillBase { constructor(public index: number, public data: CoralReefFillModel) { } }



export const initCoralReefFillRepo = () => {
    return [    
        new CoralReefFillBase(0, <CoralReefFillModel>{
            "coral": 0,
            "mark": "{",
            "expression": "Math.round(m._customBlock_Thingies(\"GrindTimeDaily\",0,0))",
            "perLevel": undefined
        }),
        new CoralReefFillBase(1, <CoralReefFillModel>{
            "coral": 4,
            "mark": "}",
            "expression": "Math.ceil(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])/4)",
            "perLevel": undefined
        }),
        new CoralReefFillBase(2, <CoralReefFillModel>{
            "coral": 4,
            "mark": "{",
            "expression": "3*c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])",
            "perLevel": 3
        })    
]
}
