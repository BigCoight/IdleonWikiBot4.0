import { FarmingSeedModel } from '../model/farmingSeedModel';
import { GameText } from '../model/gameText';

export class FarmingSeedBase { constructor(public index: number, public data: FarmingSeedModel) { } }



export const initFarmingSeedRepo = () => {
    return [    
        new FarmingSeedBase(0, <FarmingSeedModel>{
            "name": new GameText("BASIC"),
            "seedId": 0,
            "cropIdMin": 0,
            "cropIdMax": 20,
            "levelReq": 1,
            "nextCropChance": 0.3,
            "nextCropDecay": 0.75
        }),
        new FarmingSeedBase(1, <FarmingSeedModel>{
            "name": new GameText("EARTHY"),
            "seedId": 1,
            "cropIdMin": 21,
            "cropIdMax": 45,
            "levelReq": 10,
            "nextCropChance": 0.12,
            "nextCropDecay": 0.63
        }),
        new FarmingSeedBase(2, <FarmingSeedModel>{
            "name": new GameText("BULBO"),
            "seedId": 2,
            "cropIdMin": 46,
            "cropIdMax": 60,
            "levelReq": 25,
            "nextCropChance": 0.04,
            "nextCropDecay": 0.3
        }),
        new FarmingSeedBase(3, <FarmingSeedModel>{
            "name": new GameText("SUSHI"),
            "seedId": 3,
            "cropIdMin": 61,
            "cropIdMax": 83,
            "levelReq": 50,
            "nextCropChance": 0.01,
            "nextCropDecay": 0.4
        }),
        new FarmingSeedBase(4, <FarmingSeedModel>{
            "name": new GameText("MUSHIE"),
            "seedId": 4,
            "cropIdMin": 84,
            "cropIdMax": 106,
            "levelReq": 80,
            "nextCropChance": 0.003,
            "nextCropDecay": 0.2
        }),
        new FarmingSeedBase(5, <FarmingSeedModel>{
            "name": new GameText("GLASSY"),
            "seedId": 5,
            "cropIdMin": 107,
            "cropIdMax": 229,
            "levelReq": 120,
            "nextCropChance": 0.0005,
            "nextCropDecay": 0.05
        }),
        new FarmingSeedBase(6, <FarmingSeedModel>{
            "name": new GameText("MEDAL"),
            "seedId": 6,
            "cropIdMin": 230,
            "cropIdMax": 329,
            "levelReq": 120,
            "nextCropChance": 6.942e-05,
            "nextCropDecay": 0.003
        })    
]
}
