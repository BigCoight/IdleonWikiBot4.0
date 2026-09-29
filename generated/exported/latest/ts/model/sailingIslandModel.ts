import { GameText } from './gameText';

export interface SailingIslandModel {
    name: string,
    distance: number,
    relic1: number,
    relic2: number,
    relic3: number,
    unlockQuantity: number,
    cloudsRevealed: GameText,
    position: GameText,
    expPerTrip: number,
    artifacts?: number,
    mapX?: number,
    mapY?: number,
    dockX?: number,
    dockY?: number
}
