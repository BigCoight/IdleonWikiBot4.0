import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface TalentDetailModel {
    bonusCurve?: LevelCurveModel,
    id: number,
    name: string,
    description?: GameText,
    bonus?: GameText,
    real?: boolean,
    first?: ScalingModel,
    second?: ScalingModel,
    secondCurve?: LevelCurveModel
}
