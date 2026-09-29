import { GameText } from './gameText';

export interface DancingCoralUpgradeModel {
    index: number,
    cost: number,
    bonus: GameText,
    bonusPerLevel: number,
    shrine: GameText
}
