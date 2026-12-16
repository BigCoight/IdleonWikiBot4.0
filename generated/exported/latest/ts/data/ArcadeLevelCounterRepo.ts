import { ArcadeLevelCounterModel } from '../model/arcadeLevelCounterModel';

export class ArcadeLevelCounterBase { constructor(public index: number, public data: ArcadeLevelCounterModel) { } }



export const initArcadeLevelCounterRepo = () => {
    return [    
        new ArcadeLevelCounterBase(0, <ArcadeLevelCounterModel>{
            "level": 101,
            "counter": 324
        }),
        new ArcadeLevelCounterBase(1, <ArcadeLevelCounterModel>{
            "level": 102,
            "counter": 625
        })    
]
}
