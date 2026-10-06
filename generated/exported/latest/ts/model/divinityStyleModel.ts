import { GameText } from './gameText';

export interface DivinityStyleModel {
    name: GameText,
    description: GameText,
    levelRequired?: number
}
