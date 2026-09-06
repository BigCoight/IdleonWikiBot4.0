import { GameText } from './gameText';

export interface BribeModel {
    name: GameText,
    desc: GameText,
    cost: number,
    type: GameText,
    intName: GameText,
    amount: GameText
}
