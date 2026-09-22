import { GameText } from './gameText';

export interface TitanModel {
    monster: GameText,
    totalHp: number,
    mapId: number,
    node: number,
    xPosition: number,
    x5: number,
    x6: number,
    x7: number,
    x8: number,
    attackType: number,
    attackDamage: number,
    faceX: number,
    faceY: number
}
