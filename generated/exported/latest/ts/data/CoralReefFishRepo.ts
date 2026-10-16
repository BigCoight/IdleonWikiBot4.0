import { CoralReefFishModel } from '../model/coralReefFishModel';

export class CoralReefFishBase { constructor(public index: number, public data: CoralReefFishModel) { } }



export const initCoralReefFishRepo = () => {
    return [    
        new CoralReefFishBase(0, <CoralReefFishModel>{
            "index": 0,
            "cageX": 241,
            "cageY": 614,
            "mapId": 301,
            "powMantissa": 5,
            "powExponent": 3,
            "fishOffsetX": 4,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(1, <CoralReefFishModel>{
            "index": 1,
            "cageX": 139,
            "cageY": 752,
            "mapId": 324,
            "powMantissa": 5,
            "powExponent": 20,
            "fishOffsetX": 5,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(2, <CoralReefFishModel>{
            "index": 2,
            "cageX": 826,
            "cageY": 732,
            "mapId": 305,
            "powMantissa": 4,
            "powExponent": 7,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(3, <CoralReefFishModel>{
            "index": 3,
            "cageX": 1147,
            "cageY": 454,
            "mapId": 303,
            "powMantissa": 9,
            "powExponent": 5,
            "fishOffsetX": 3,
            "fishOffsetY": 7
        }),
        new CoralReefFishBase(4, <CoralReefFishModel>{
            "index": 4,
            "cageX": 450,
            "cageY": 318,
            "mapId": 311,
            "powMantissa": 8,
            "powExponent": 11,
            "fishOffsetX": 3,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(5, <CoralReefFishModel>{
            "index": 5,
            "cageX": 500,
            "cageY": 500,
            "mapId": 999,
            "powMantissa": 5,
            "powExponent": 4,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(6, <CoralReefFishModel>{
            "index": 6,
            "cageX": 500,
            "cageY": 500,
            "mapId": 999,
            "powMantissa": 5,
            "powExponent": 4,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(7, <CoralReefFishModel>{
            "index": 7,
            "cageX": 500,
            "cageY": 500,
            "mapId": 999,
            "powMantissa": 5,
            "powExponent": 4,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(8, <CoralReefFishModel>{
            "index": 8,
            "cageX": 500,
            "cageY": 500,
            "mapId": 999,
            "powMantissa": 5,
            "powExponent": 4,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        }),
        new CoralReefFishBase(9, <CoralReefFishModel>{
            "index": 9,
            "cageX": 500,
            "cageY": 500,
            "mapId": 999,
            "powMantissa": 5,
            "powExponent": 4,
            "fishOffsetX": 0,
            "fishOffsetY": 0
        })    
]
}
