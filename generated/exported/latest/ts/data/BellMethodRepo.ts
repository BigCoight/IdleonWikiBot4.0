import { BellMethodModel } from '../model/bellMethodModel';
import { GameText } from '../model/gameText';

export class BellMethodBase { constructor(public index: number, public data: BellMethodModel) { } }



export const initBellMethodRepo = () => {
    return [    
        new BellMethodBase(0, <BellMethodModel>{
            "index": 0,
            "description": new GameText("+{%_Bell_Ring/hr"),
            "baseCost": 15000000000,
            "buildingMultiplier": 5
        }),
        new BellMethodBase(1, <BellMethodModel>{
            "index": 1,
            "description": new GameText("+{%_Bell_Clean/hr"),
            "baseCost": 100,
            "buildingMultiplier": 10
        }),
        new BellMethodBase(2, <BellMethodModel>{
            "index": 2,
            "description": new GameText("+{%_Bell_Ring/hr"),
            "baseCost": 1000000,
            "buildingMultiplier": 8
        }),
        new BellMethodBase(3, <BellMethodModel>{
            "index": 3,
            "description": new GameText("+{%_Bell_Ping/hr"),
            "baseCost": 300,
            "buildingMultiplier": 13
        }),
        new BellMethodBase(4, <BellMethodModel>{
            "index": 4,
            "description": new GameText("+{%_Bell_Ring/hr"),
            "baseCost": 150,
            "buildingMultiplier": 12
        }),
        new BellMethodBase(5, <BellMethodModel>{
            "index": 5,
            "description": new GameText("+{%_Bell_Ring/hr"),
            "baseCost": 1500,
            "buildingMultiplier": 15
        })    
]
}
