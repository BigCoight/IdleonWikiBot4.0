import { RiftBonusModel } from '../model/riftBonusModel';

export class RiftBonusBase { constructor(public index: number, public data: RiftBonusModel) { } }



export const initRiftBonusRepo = () => {
    return [    
        new RiftBonusBase(0, <RiftBonusModel>{
            "index": 0,
            "x": 336,
            "y": 421,
            "name": "Trap Box Vacuum"
        }),
        new RiftBonusBase(1, <RiftBonusModel>{
            "index": 1,
            "x": 505,
            "y": 421,
            "name": "Infinite Stars"
        }),
        new RiftBonusBase(2, <RiftBonusModel>{
            "index": 2,
            "x": 314,
            "y": 259,
            "name": "Skill Mastery"
        }),
        new RiftBonusBase(3, <RiftBonusModel>{
            "index": 3,
            "x": 476,
            "y": 259,
            "name": "Eclipse Skulls"
        }),
        new RiftBonusBase(4, <RiftBonusModel>{
            "index": 4,
            "x": 214,
            "y": 421,
            "name": "Stamp Mastery"
        }),
        new RiftBonusBase(5, <RiftBonusModel>{
            "index": 5,
            "x": 192,
            "y": 259,
            "name": "Eldritch Artifact"
        }),
        new RiftBonusBase(6, <RiftBonusModel>{
            "index": 6,
            "x": 107,
            "y": 421,
            "name": "Vial Mastery"
        }),
        new RiftBonusBase(7, <RiftBonusModel>{
            "index": 7,
            "x": 68,
            "y": 259,
            "name": "Construct Mastery"
        }),
        new RiftBonusBase(8, <RiftBonusModel>{
            "index": 8,
            "x": 5,
            "y": 472,
            "name": "Ruby Cards"
        }),
        new RiftBonusBase(9, <RiftBonusModel>{
            "index": 9,
            "x": 122,
            "y": 556,
            "name": "Killroy Prime"
        }),
        new RiftBonusBase(10, <RiftBonusModel>{
            "index": 10,
            "x": 244,
            "y": 564,
            "name": "Sneak Mastery"
        }),
        new RiftBonusBase(11, <RiftBonusModel>{
            "index": 11,
            "x": 440,
            "y": 574,
            "name": "Cooking Mastery"
        }),
        new RiftBonusBase(12, <RiftBonusModel>{
            "index": 12,
            "x": 560,
            "y": 574,
            "name": "Rift Guy"
        })    
]
}
