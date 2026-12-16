import { ArcadeLevelStepRepoRowModel } from '../model/arcadeLevelStepRepoRowModel';
import { CurrencyModel } from '../model/currencyModel';

export class ArcadeLevelStepRepoRowBase { constructor(public index: number, public data: ArcadeLevelStepRepoRowModel) { } }



export const initArcadeLevelStepRepo = () => {
    return [    
        new ArcadeLevelStepRepoRowBase(0, <ArcadeLevelStepRepoRowModel>{
            "level": 101,
            "value": 202,
            "withCompanion": 404,
            "price": 5,
            "counter": 324,
            "currency": {
                "item": undefined,
                "name": "Cosmic Ball"
            }
        }),
        new ArcadeLevelStepRepoRowBase(1, <ArcadeLevelStepRepoRowModel>{
            "level": 102,
            "value": 612,
            "withCompanion": 1224,
            "price": 2,
            "counter": 625,
            "currency": {
                "item": "ArcBallOmega",
                "name": undefined
            }
        })    
]
}
