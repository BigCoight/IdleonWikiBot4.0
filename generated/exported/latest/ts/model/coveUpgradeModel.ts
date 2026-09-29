import { GameText } from './gameText';

export interface CoveUpgradeModel {
    index: number,
    page: number,
    name: GameText,
    description: GameText,
    bonusPerLevel: number,
    costBase: number
}
