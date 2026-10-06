import { SailingShipFrameModel } from '../model/sailingShipFrameModel';

export class SailingShipFrameBase { constructor(public index: number, public data: SailingShipFrameModel) { } }



export const initSailingShipFrameFacts = () => {
    return [    
        new SailingShipFrameBase(0, <SailingShipFrameModel>{
            "frame": 0,
            "levelFrom": 0,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(1, <SailingShipFrameModel>{
            "frame": 1,
            "levelFrom": 25,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(2, <SailingShipFrameModel>{
            "frame": 2,
            "levelFrom": 50,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(3, <SailingShipFrameModel>{
            "frame": 3,
            "levelFrom": 100,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(4, <SailingShipFrameModel>{
            "frame": 4,
            "levelFrom": 200,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(5, <SailingShipFrameModel>{
            "frame": 5,
            "levelFrom": 300,
            "needsGridSquare": false
        }),
        new SailingShipFrameBase(6, <SailingShipFrameModel>{
            "frame": 6,
            "levelFrom": 400,
            "needsGridSquare": true
        })    
]
}
