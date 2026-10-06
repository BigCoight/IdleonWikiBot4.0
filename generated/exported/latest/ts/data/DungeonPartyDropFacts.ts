import { DungeonPartyDropModel } from '../model/dungeonPartyDropModel';

export class DungeonPartyDropBase { constructor(public index: number, public data: DungeonPartyDropModel) { } }



export const initDungeonPartyDropFacts = () => {
    return [    
        new DungeonPartyDropBase(0, <DungeonPartyDropModel>{
            "size": 1,
            "dropRateMultiplier": 1
        }),
        new DungeonPartyDropBase(1, <DungeonPartyDropModel>{
            "size": 2,
            "dropRateMultiplier": 0.7071067811865476
        }),
        new DungeonPartyDropBase(2, <DungeonPartyDropModel>{
            "size": 3,
            "dropRateMultiplier": 0.5773502691896257
        }),
        new DungeonPartyDropBase(3, <DungeonPartyDropModel>{
            "size": 4,
            "dropRateMultiplier": 0.5
        }),
        new DungeonPartyDropBase(4, <DungeonPartyDropModel>{
            "size": 5,
            "dropRateMultiplier": 0.4472135954999579
        }),
        new DungeonPartyDropBase(5, <DungeonPartyDropModel>{
            "size": 6,
            "dropRateMultiplier": 0.408248290463863
        }),
        new DungeonPartyDropBase(6, <DungeonPartyDropModel>{
            "size": 7,
            "dropRateMultiplier": 0.3779644730092272
        }),
        new DungeonPartyDropBase(7, <DungeonPartyDropModel>{
            "size": 8,
            "dropRateMultiplier": 0.3535533905932738
        }),
        new DungeonPartyDropBase(8, <DungeonPartyDropModel>{
            "size": 9,
            "dropRateMultiplier": 0.3333333333333333
        }),
        new DungeonPartyDropBase(9, <DungeonPartyDropModel>{
            "size": 10,
            "dropRateMultiplier": 0.31622776601683794
        })    
]
}
