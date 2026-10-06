import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface GameClassModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    familyBonus: GameText,
    familyScaling?: ScalingModel,
    secondFamilyScaling?: ScalingModel,
    accountBonus?: GameText,
    accountBonusLevel?: number,
    promotions?: number[],
    familyBonusOrder?: number,
    secondCurve?: LevelCurveModel
}
