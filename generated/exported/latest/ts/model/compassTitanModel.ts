import { GameText } from './gameText';

export interface CompassTitanModel {
    monster: GameText,
    totalHp: number,
    mapId: number,
    node: number,
    xPosition: number,
    unusedResistance1: number,
    unusedResistance2: number,
    unusedResistance3: number,
    unusedResistance4: number,
    attackType: number,
    attackDamage: number,
    faceX: number,
    faceY: number
}
