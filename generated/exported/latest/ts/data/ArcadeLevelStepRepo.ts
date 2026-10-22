import { ArcadeLevelStepModel } from '../model/arcadeLevelStepModel';

export class ArcadeLevelStepBase { constructor(public index: number, public data: ArcadeLevelStepModel) { } }



export const initArcadeLevelStepRepo = () => {
    return [    
        new ArcadeLevelStepBase(0, <ArcadeLevelStepModel>{
            "level": 101,
            "price": 5,
            "currency": 324,
            "multiplier": 2,
            "withCompanions": 4
        }),
        new ArcadeLevelStepBase(1, <ArcadeLevelStepModel>{
            "level": 102,
            "price": 2,
            "currency": 625,
            "multiplier": 6,
            "withCompanions": 12
        })    
]
}
