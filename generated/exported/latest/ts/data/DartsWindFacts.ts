import { DartsWindModel } from '../model/dartsWindModel';

export class DartsWindBase { constructor(public index: number, public data: DartsWindModel) { } }



export const initDartsWindFacts = () => {
    return [    
        new DartsWindBase(0, <DartsWindModel>{
            "hits": 6,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 3,
            "speedHigh": 4,
            "directionLow": 300,
            "directionHigh": 439
        }),
        new DartsWindBase(1, <DartsWindModel>{
            "hits": 12,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 5,
            "speedHigh": 7,
            "directionLow": 300,
            "directionHigh": 431
        }),
        new DartsWindBase(2, <DartsWindModel>{
            "hits": 18,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 6,
            "speedHigh": 10,
            "directionLow": 300,
            "directionHigh": 425
        }),
        new DartsWindBase(3, <DartsWindModel>{
            "hits": 24,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 7,
            "speedHigh": 12,
            "directionLow": 300,
            "directionHigh": 420
        }),
        new DartsWindBase(4, <DartsWindModel>{
            "hits": 30,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 8,
            "speedHigh": 13,
            "directionLow": 300,
            "directionHigh": 415
        }),
        new DartsWindBase(5, <DartsWindModel>{
            "hits": 36,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 9,
            "speedHigh": 15,
            "directionLow": 300,
            "directionHigh": 412
        }),
        new DartsWindBase(6, <DartsWindModel>{
            "hits": 42,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 10,
            "speedHigh": 16,
            "directionLow": 300,
            "directionHigh": 409
        }),
        new DartsWindBase(7, <DartsWindModel>{
            "hits": 48,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 10,
            "speedHigh": 17,
            "directionLow": 300,
            "directionHigh": 406
        }),
        new DartsWindBase(8, <DartsWindModel>{
            "hits": 54,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 11,
            "speedHigh": 18,
            "directionLow": 300,
            "directionHigh": 404
        }),
        new DartsWindBase(9, <DartsWindModel>{
            "hits": 60,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 11,
            "speedHigh": 18,
            "directionLow": 300,
            "directionHigh": 402
        }),
        new DartsWindBase(10, <DartsWindModel>{
            "hits": 90,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 13,
            "speedHigh": 21,
            "directionLow": 300,
            "directionHigh": 394
        }),
        new DartsWindBase(11, <DartsWindModel>{
            "hits": 120,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 14,
            "speedHigh": 23,
            "directionLow": 300,
            "directionHigh": 390
        }),
        new DartsWindBase(12, <DartsWindModel>{
            "hits": 180,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 15,
            "speedHigh": 25,
            "directionLow": 300,
            "directionHigh": 384
        }),
        new DartsWindBase(13, <DartsWindModel>{
            "hits": 240,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 16,
            "speedHigh": 26,
            "directionLow": 300,
            "directionHigh": 381
        }),
        new DartsWindBase(14, <DartsWindModel>{
            "hits": 300,
            "every": 6,
            "newWindChance": 0.6,
            "speedLow": 16,
            "speedHigh": 27,
            "directionLow": 300,
            "directionHigh": 379
        })    
]
}
