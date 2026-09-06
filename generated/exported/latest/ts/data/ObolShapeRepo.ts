import { GameText } from '../model/gameText';
import { NamedIndexModel } from '../model/namedIndexModel';

export class NamedIndexBase { constructor(public index: number, public data: NamedIndexModel) { } }



export const initObolShapeRepo = () => {
    return [    
        new NamedIndexBase(0, <NamedIndexModel>{
            "index": 0,
            "name": new GameText("Circle")
        }),
        new NamedIndexBase(1, <NamedIndexModel>{
            "index": 1,
            "name": new GameText("Square")
        }),
        new NamedIndexBase(2, <NamedIndexModel>{
            "index": 2,
            "name": new GameText("Hexagon")
        }),
        new NamedIndexBase(3, <NamedIndexModel>{
            "index": 3,
            "name": new GameText("Sparkle")
        })    
]
}
