import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface DungeonPassiveModel {
    bonusCurve?: LevelCurveModel,
    effect: GameText,
    scaling?: ScalingModel,
    unit: GameText,
    statKey: GameText,
    position?: number
}
