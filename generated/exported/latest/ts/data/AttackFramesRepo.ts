import { AttackFramesModel } from '../model/attackFramesModel';

export class AttackFramesBase { constructor(public index: number, public data: AttackFramesModel) { } }



export const initAttackFramesRepo = () => {
    return [    
        new AttackFramesBase(0, <AttackFramesModel>{
            "animation": "2_",
            "frames": 17
        }),
        new AttackFramesBase(1, <AttackFramesModel>{
            "animation": "2a",
            "frames": 11
        }),
        new AttackFramesBase(2, <AttackFramesModel>{
            "animation": "2b",
            "frames": 13
        }),
        new AttackFramesBase(3, <AttackFramesModel>{
            "animation": "2c",
            "frames": 13
        })    
]
}
