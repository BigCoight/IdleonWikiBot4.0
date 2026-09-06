import { GameText } from './gameText';

export interface AtomColliderModel {
    name: GameText,
    growthFactor: number,
    baseExponent: number,
    baseCost: number,
    bonusPerLv: number,
    desc: GameText
}
