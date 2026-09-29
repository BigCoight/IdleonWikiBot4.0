import { GameText } from './gameText';

export interface ClamworksUpgradeModel {
    index: number,
    description: GameText,
    bonusPerLevel: number,
    costGrowth: number
}
