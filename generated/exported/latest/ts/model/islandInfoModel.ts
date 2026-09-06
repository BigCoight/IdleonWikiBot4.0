import { GameText } from './gameText';

export interface IslandInfoModel {
    name: string,
    distance: number,
    relic1: number,
    relic2: number,
    relic3: number,
    unlockQuantity: number,
    x1: GameText,
    position: GameText,
    expPerTrip: number,
    artifacts?: number
}
