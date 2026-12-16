import { RingPlaceEnum } from '../enum/ringPlaceEnum';
import { DartsRingModel } from '../model/dartsRingModel';

export class DartsRingBase { constructor(public index: number, public data: DartsRingModel) { } }



export const initDartsRingFacts = () => {
    return [    
        new DartsRingBase(0, <DartsRingModel>{
            "ring": 0,
            "points": 1,
            "missesAfterHits": 10,
            "place": RingPlaceEnum.OUTERMOST
        }),
        new DartsRingBase(1, <DartsRingModel>{
            "ring": 1,
            "points": 2,
            "missesAfterHits": 26,
            "place": RingPlaceEnum.BETWEEN
        }),
        new DartsRingBase(2, <DartsRingModel>{
            "ring": 2,
            "points": 3,
            "missesAfterHits": undefined,
            "place": RingPlaceEnum.BETWEEN
        }),
        new DartsRingBase(3, <DartsRingModel>{
            "ring": 3,
            "points": 5,
            "missesAfterHits": undefined,
            "place": RingPlaceEnum.BULLSEYE
        })    
]
}
