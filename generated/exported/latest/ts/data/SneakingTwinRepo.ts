import { SneakingTwinModel } from '../model/sneakingTwinModel';

export class SneakingTwinBase { constructor(public index: number, public data: SneakingTwinModel) { } }



export const initSneakingTwinRepo = () => {
    return [    
        new SneakingTwinBase(0, <SneakingTwinModel>{
            "slot": 0,
            "startFloor": 0,
            "untieRequired": 0,
            "untieBarXOffset": 0
        }),
        new SneakingTwinBase(1, <SneakingTwinModel>{
            "slot": 1,
            "startFloor": 2,
            "untieRequired": 10,
            "untieBarXOffset": 200
        }),
        new SneakingTwinBase(2, <SneakingTwinModel>{
            "slot": 2,
            "startFloor": 3,
            "untieRequired": 60,
            "untieBarXOffset": 650
        }),
        new SneakingTwinBase(3, <SneakingTwinModel>{
            "slot": 3,
            "startFloor": 4,
            "untieRequired": 750,
            "untieBarXOffset": 150
        }),
        new SneakingTwinBase(4, <SneakingTwinModel>{
            "slot": 4,
            "startFloor": 4,
            "untieRequired": 3000,
            "untieBarXOffset": 350
        }),
        new SneakingTwinBase(5, <SneakingTwinModel>{
            "slot": 5,
            "startFloor": 5,
            "untieRequired": 17000,
            "untieBarXOffset": 720
        }),
        new SneakingTwinBase(6, <SneakingTwinModel>{
            "slot": 6,
            "startFloor": 6,
            "untieRequired": 80000,
            "untieBarXOffset": 180
        }),
        new SneakingTwinBase(7, <SneakingTwinModel>{
            "slot": 7,
            "startFloor": 6,
            "untieRequired": 500000,
            "untieBarXOffset": 600
        }),
        new SneakingTwinBase(8, <SneakingTwinModel>{
            "slot": 8,
            "startFloor": 6,
            "untieRequired": 1500000,
            "untieBarXOffset": 760
        }),
        new SneakingTwinBase(9, <SneakingTwinModel>{
            "slot": 9,
            "startFloor": 7,
            "untieRequired": 7000000,
            "untieBarXOffset": 300
        }),
        new SneakingTwinBase(10, <SneakingTwinModel>{
            "slot": 10,
            "startFloor": 10,
            "untieRequired": 30000000,
            "untieBarXOffset": 170
        }),
        new SneakingTwinBase(11, <SneakingTwinModel>{
            "slot": 11,
            "startFloor": 11,
            "untieRequired": 200000000,
            "untieBarXOffset": 650
        })    
]
}
