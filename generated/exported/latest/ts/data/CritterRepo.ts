import { CritterModel } from '../model/critterModel';
import { GameText } from '../model/gameText';

export class CritterBase { constructor(public index: number, public data: CritterModel) { } }



export const initCritterRepo = () => {
    return [    
        new CritterBase(0, <CritterModel>{
            "mapIndex": 16,
            "x1": 1,
            "internalName": "Critter1",
            "x2": 8,
            "efficiencyForBonus": 35,
            "baseExp": 2,
            "baseShinyRate": 0.05,
            "displayName": new GameText("Froge")
        }),
        new CritterBase(1, <CritterModel>{
            "mapIndex": 54,
            "x1": 2,
            "internalName": "Critter2",
            "x2": 8,
            "efficiencyForBonus": 400,
            "baseExp": 8,
            "baseShinyRate": 0.03,
            "displayName": new GameText("Crabbo")
        }),
        new CritterBase(2, <CritterModel>{
            "mapIndex": 62,
            "x1": 6,
            "internalName": "Critter3",
            "x2": 7,
            "efficiencyForBonus": 1500,
            "baseExp": 25,
            "baseShinyRate": 0.02,
            "displayName": new GameText("Scorpie")
        }),
        new CritterBase(3, <CritterModel>{
            "mapIndex": 15,
            "x1": 8,
            "internalName": "Critter4",
            "x2": 10,
            "efficiencyForBonus": 3500,
            "baseExp": 50,
            "baseShinyRate": 0.01,
            "displayName": new GameText("Mousey")
        }),
        new CritterBase(4, <CritterModel>{
            "mapIndex": 18,
            "x1": 8,
            "internalName": "Critter5",
            "x2": 9,
            "efficiencyForBonus": 8000,
            "baseExp": 80,
            "baseShinyRate": 0.006,
            "displayName": new GameText("Owlio")
        }),
        new CritterBase(5, <CritterModel>{
            "mapIndex": 104,
            "x1": 1,
            "internalName": "Critter6",
            "x2": 8,
            "efficiencyForBonus": 15000,
            "baseExp": 125,
            "baseShinyRate": 0.003,
            "displayName": new GameText("Pingy")
        }),
        new CritterBase(6, <CritterModel>{
            "mapIndex": 109,
            "x1": 9,
            "internalName": "Critter7",
            "x2": 10,
            "efficiencyForBonus": 45000,
            "baseExp": 160,
            "baseShinyRate": 0.0015,
            "displayName": new GameText("Bunny")
        }),
        new CritterBase(7, <CritterModel>{
            "mapIndex": 66,
            "x1": 8,
            "internalName": "Critter8",
            "x2": 6,
            "efficiencyForBonus": 100000,
            "baseExp": 200,
            "baseShinyRate": 0.0006,
            "displayName": new GameText("Dung_Beat")
        }),
        new CritterBase(8, <CritterModel>{
            "mapIndex": 116,
            "x1": 2,
            "internalName": "Critter9",
            "x2": 10,
            "efficiencyForBonus": 200000,
            "baseExp": 260,
            "baseShinyRate": 0.0002,
            "displayName": new GameText("Honker")
        }),
        new CritterBase(9, <CritterModel>{
            "mapIndex": 158,
            "x1": 2,
            "internalName": "Critter10",
            "x2": 8,
            "efficiencyForBonus": 500000,
            "baseExp": 350,
            "baseShinyRate": 3e-05,
            "displayName": new GameText("Blobfish")
        }),
        new CritterBase(10, <CritterModel>{
            "mapIndex": 256,
            "x1": 5,
            "internalName": "Critter11",
            "x2": 8,
            "efficiencyForBonus": 10000000,
            "baseExp": 900,
            "baseShinyRate": 1e-05,
            "displayName": new GameText("Tuttle")
        })    
]
}
