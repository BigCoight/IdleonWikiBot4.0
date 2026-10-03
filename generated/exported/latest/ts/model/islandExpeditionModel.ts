import { GameText } from './gameText';

export interface IslandExpeditionModel {
    index: number,
    name: GameText,
    description: GameText,
    costs?: number[]
}
