import { GameText } from './gameText';

export interface OrbletGlorificationModel {
    position: number,
    name: string,
    levelSet: number,
    setBeforePaying: boolean,
    price: number,
    shownPrice: number,
    chance: number,
    offer: GameText,
    glorified: GameText,
    noOutpost: GameText
}
