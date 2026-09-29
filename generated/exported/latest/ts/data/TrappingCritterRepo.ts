import { TrappingCritterModel } from '../model/trappingCritterModel';

export class TrappingCritterBase { constructor(public index: number, public data: TrappingCritterModel) { } }



export const initTrappingCritterRepo = () => {
    return [    
        new TrappingCritterBase(0, <TrappingCritterModel>{
            "mapIndex": 16,
            "mapNode": 1,
            "internalName": "Critter1",
            "unreadColumn3": 8,
            "efficiencyForBonus": 35,
            "baseExp": 2,
            "baseShinyRate": 0.05,
            "displayName": "Froge"
        }),
        new TrappingCritterBase(1, <TrappingCritterModel>{
            "mapIndex": 54,
            "mapNode": 2,
            "internalName": "Critter2",
            "unreadColumn3": 8,
            "efficiencyForBonus": 400,
            "baseExp": 8,
            "baseShinyRate": 0.03,
            "displayName": "Crabbo"
        }),
        new TrappingCritterBase(2, <TrappingCritterModel>{
            "mapIndex": 62,
            "mapNode": 6,
            "internalName": "Critter3",
            "unreadColumn3": 7,
            "efficiencyForBonus": 1500,
            "baseExp": 25,
            "baseShinyRate": 0.02,
            "displayName": "Scorpie"
        }),
        new TrappingCritterBase(3, <TrappingCritterModel>{
            "mapIndex": 15,
            "mapNode": 8,
            "internalName": "Critter4",
            "unreadColumn3": 10,
            "efficiencyForBonus": 3500,
            "baseExp": 50,
            "baseShinyRate": 0.01,
            "displayName": "Mousey"
        }),
        new TrappingCritterBase(4, <TrappingCritterModel>{
            "mapIndex": 18,
            "mapNode": 8,
            "internalName": "Critter5",
            "unreadColumn3": 9,
            "efficiencyForBonus": 8000,
            "baseExp": 80,
            "baseShinyRate": 0.006,
            "displayName": "Owlio"
        }),
        new TrappingCritterBase(5, <TrappingCritterModel>{
            "mapIndex": 104,
            "mapNode": 1,
            "internalName": "Critter6",
            "unreadColumn3": 8,
            "efficiencyForBonus": 15000,
            "baseExp": 125,
            "baseShinyRate": 0.003,
            "displayName": "Pingy"
        }),
        new TrappingCritterBase(6, <TrappingCritterModel>{
            "mapIndex": 109,
            "mapNode": 9,
            "internalName": "Critter7",
            "unreadColumn3": 10,
            "efficiencyForBonus": 45000,
            "baseExp": 160,
            "baseShinyRate": 0.0015,
            "displayName": "Bunny"
        }),
        new TrappingCritterBase(7, <TrappingCritterModel>{
            "mapIndex": 66,
            "mapNode": 8,
            "internalName": "Critter8",
            "unreadColumn3": 6,
            "efficiencyForBonus": 100000,
            "baseExp": 200,
            "baseShinyRate": 0.0006,
            "displayName": "Dung Beat"
        }),
        new TrappingCritterBase(8, <TrappingCritterModel>{
            "mapIndex": 116,
            "mapNode": 2,
            "internalName": "Critter9",
            "unreadColumn3": 10,
            "efficiencyForBonus": 200000,
            "baseExp": 260,
            "baseShinyRate": 0.0002,
            "displayName": "Honker"
        }),
        new TrappingCritterBase(9, <TrappingCritterModel>{
            "mapIndex": 158,
            "mapNode": 2,
            "internalName": "Critter10",
            "unreadColumn3": 8,
            "efficiencyForBonus": 500000,
            "baseExp": 350,
            "baseShinyRate": 3e-05,
            "displayName": "Blobfish"
        }),
        new TrappingCritterBase(10, <TrappingCritterModel>{
            "mapIndex": 256,
            "mapNode": 5,
            "internalName": "Critter11",
            "unreadColumn3": 8,
            "efficiencyForBonus": 10000000,
            "baseExp": 900,
            "baseShinyRate": 1e-05,
            "displayName": "Tuttle"
        })    
]
}
