import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface PostOfficeUpgradeModel {
    bonusCurve?: LevelCurveModel,
    bonus: GameText,
    scaling?: ScalingModel,
    bonusKey: string,
    investmentReq: number
}
