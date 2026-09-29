import { AnvilProduceModel } from '../model/anvilProduceModel';

export class AnvilProduceBase { constructor(public index: number, public data: AnvilProduceModel) { } }



export const initAnvilProductionRepo = () => {
    return [    
        new AnvilProduceBase(0, <AnvilProduceModel>{
            "item": "CraftMat1",
            "time": 100,
            "levelRequirement": 1,
            "exp": 6,
            "slot": 1,
            "displayName": "Thread"
        }),
        new AnvilProduceBase(1, <AnvilProduceModel>{
            "item": "CraftMat5",
            "time": 200,
            "levelRequirement": 5,
            "exp": 10,
            "slot": 2,
            "displayName": "Trusty Nails"
        }),
        new AnvilProduceBase(2, <AnvilProduceModel>{
            "item": "CraftMat6",
            "time": 350,
            "levelRequirement": 12,
            "exp": 16,
            "slot": 3,
            "displayName": "Boring Brick"
        }),
        new AnvilProduceBase(3, <AnvilProduceModel>{
            "item": "CraftMat7",
            "time": 700,
            "levelRequirement": 17,
            "exp": 25,
            "slot": 4,
            "displayName": "Chain Link"
        }),
        new AnvilProduceBase(4, <AnvilProduceModel>{
            "item": "CraftMat9",
            "time": 1200,
            "levelRequirement": 25,
            "exp": 35,
            "slot": 5,
            "displayName": "Leather Hide"
        }),
        new AnvilProduceBase(5, <AnvilProduceModel>{
            "item": "CraftMat8",
            "time": 2000,
            "levelRequirement": 30,
            "exp": 50,
            "slot": 6,
            "displayName": "Pinion Spur"
        }),
        new AnvilProduceBase(6, <AnvilProduceModel>{
            "item": "CraftMat10",
            "time": 3000,
            "levelRequirement": 35,
            "exp": 65,
            "slot": 7,
            "displayName": "Lugi Bracket"
        }),
        new AnvilProduceBase(7, <AnvilProduceModel>{
            "item": "CraftMat11",
            "time": 4000,
            "levelRequirement": 43,
            "exp": 75,
            "slot": 8,
            "displayName": "Purple Screw"
        }),
        new AnvilProduceBase(8, <AnvilProduceModel>{
            "item": "CraftMat12",
            "time": 6000,
            "levelRequirement": 50,
            "exp": 90,
            "slot": 9,
            "displayName": "Thingymabob"
        }),
        new AnvilProduceBase(9, <AnvilProduceModel>{
            "item": "CraftMat13",
            "time": 8500,
            "levelRequirement": 60,
            "exp": 110,
            "slot": 10,
            "displayName": "Tangled Cords"
        }),
        new AnvilProduceBase(10, <AnvilProduceModel>{
            "item": "CraftMat14",
            "time": 12000,
            "levelRequirement": 70,
            "exp": 140,
            "slot": 11,
            "displayName": "PVC Pipe"
        }),
        new AnvilProduceBase(11, <AnvilProduceModel>{
            "item": "CraftMat15",
            "time": 120000,
            "levelRequirement": 999,
            "exp": 1000,
            "slot": 12,
            "displayName": "Filler"
        }),
        new AnvilProduceBase(12, <AnvilProduceModel>{
            "item": "CraftMat16",
            "time": 160000,
            "levelRequirement": 999,
            "exp": 1300,
            "slot": 13,
            "displayName": "Filler"
        }),
        new AnvilProduceBase(13, <AnvilProduceModel>{
            "item": "CraftMat17",
            "time": 250000,
            "levelRequirement": 999,
            "exp": 2000,
            "slot": 14,
            "displayName": "Filler"
        })    
]
}
