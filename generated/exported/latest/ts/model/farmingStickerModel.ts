import { GameText } from './gameText';

export interface FarmingStickerModel {
    index: number,
    name: GameText,
    description: GameText,
    valuePerSticker: number,
    seed?: string
}
