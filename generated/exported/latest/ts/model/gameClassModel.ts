import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface GameClassModel {
    index: number,
    name: GameText,
    familyBonus: GameText,
    familyScaling?: ScalingModel,
    secondFamilyScaling?: ScalingModel,
    accountBonus?: GameText,
    accountBonusLevel?: number,
    promotions?: number[],
    familyBonusOrder?: number
}
