import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface MonumentRewardModel {
    bonusCurve?: LevelCurveModel,
    monument: number,
    monumentName?: string,
    position: number,
    description: GameText,
    value: number
}
