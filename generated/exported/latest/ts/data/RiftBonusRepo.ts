import { GameText } from '../model/gameText';
import { RiftBonusModel } from '../model/riftBonusModel';

export class RiftBonusBase { constructor(public index: number, public data: RiftBonusModel) { } }



export const initRiftBonusRepo = () => {
    return [    
        new RiftBonusBase(0, <RiftBonusModel>{
            "index": 0,
            "x": 336,
            "y": 421,
            "name": new GameText("Trap_Box_Vacuum")
        }),
        new RiftBonusBase(1, <RiftBonusModel>{
            "index": 1,
            "x": 505,
            "y": 421,
            "name": new GameText("Infinite_Stars")
        }),
        new RiftBonusBase(2, <RiftBonusModel>{
            "index": 2,
            "x": 377,
            "y": 259,
            "name": new GameText("Skill_Mastery")
        }),
        new RiftBonusBase(3, <RiftBonusModel>{
            "index": 3,
            "x": 476,
            "y": 259,
            "name": new GameText("Eclipse_Skulls")
        }),
        new RiftBonusBase(4, <RiftBonusModel>{
            "index": 4,
            "x": 214,
            "y": 421,
            "name": new GameText("Stamp_Mastery")
        }),
        new RiftBonusBase(5, <RiftBonusModel>{
            "index": 5,
            "x": 279,
            "y": 259,
            "name": new GameText("Eldritch_Artifact")
        }),
        new RiftBonusBase(6, <RiftBonusModel>{
            "index": 6,
            "x": 107,
            "y": 421,
            "name": new GameText("Vial_Mastery")
        }),
        new RiftBonusBase(7, <RiftBonusModel>{
            "index": 7,
            "x": 173,
            "y": 259,
            "name": new GameText("Construct_Mastery")
        }),
        new RiftBonusBase(8, <RiftBonusModel>{
            "index": 8,
            "x": 5,
            "y": 452,
            "name": new GameText("Ruby_Cards")
        }),
        new RiftBonusBase(9, <RiftBonusModel>{
            "index": 9,
            "x": 122,
            "y": 556,
            "name": new GameText("Killroy_Prime")
        }),
        new RiftBonusBase(10, <RiftBonusModel>{
            "index": 10,
            "x": 244,
            "y": 564,
            "name": new GameText("Sneak_Mastery")
        }),
        new RiftBonusBase(11, <RiftBonusModel>{
            "index": 11,
            "x": 440,
            "y": 574,
            "name": new GameText("Cooking_Mastery")
        }),
        new RiftBonusBase(12, <RiftBonusModel>{
            "index": 12,
            "x": 560,
            "y": 574,
            "name": new GameText("Celestial_Skulls")
        }),
        new RiftBonusBase(13, <RiftBonusModel>{
            "index": 13,
            "x": 55,
            "y": 259,
            "name": new GameText("Rift_Guy")
        })    
]
}
