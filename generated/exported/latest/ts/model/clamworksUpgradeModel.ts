import { GameText } from './gameText';

export interface ClamworksUpgradeModel {
    index: number,
    name?: string,
    description: GameText,
    bonusPerLevel: number,
    costGrowth: number
}
