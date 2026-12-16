import { RingPlaceEnum } from '../enum/ringPlaceEnum';

export interface DartsRingModel {
    ring: number,
    points: number,
    missesAfterHits?: number,
    place?: RingPlaceEnum
}
