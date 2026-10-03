import { GameText } from './gameText';
import { KidBonusModel } from './kidBonusModel';

export interface CoralKidUpgradeModel {
    index: number,
    description: GameText,
    costGrowth?: number,
    bonus?: KidBonusModel,
    unlockLevel?: number
}
