import { GameText } from './gameText';

export interface DailyGiftCodeModel {
    position: number,
    code: string,
    reward: GameText
}
