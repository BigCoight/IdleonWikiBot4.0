import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface ArcadeBonusRowModel {
    bonusCurve?: LevelCurveModel,
    effect: GameText,
    scaling?: ScalingModel,
    type: GameText,
    lvlUpText: GameText,
    costToMax?: number,
    costToMaxReduced?: number
}
