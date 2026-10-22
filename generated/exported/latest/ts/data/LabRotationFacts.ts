import { LabRotationModel } from '../model/labRotationModel';

export class LabRotationBase { constructor(public index: number, public data: LabRotationModel) { } }



export const initLabRotationFacts = () => {
    return [    
        new LabRotationBase(0, <LabRotationModel>{
            "weekSeconds": 604800,
            "rollScale": 1000,
            "slotSeeds": [
                0,
                500,
                1000
            ],
            "chipOneShort": 10,
            "slotStep": 500,
            "rerollStep": 765,
            "rerollAttempts": 100,
            "alwaysFrom": 21,
            "alwaysTo": 23,
            "blingFrom": 18,
            "blingTo": 20,
            "bling": 37,
            "swapBy": 10,
            "swapLeast": 1
        })    
]
}
