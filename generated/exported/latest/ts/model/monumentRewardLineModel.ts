import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RewardStackingModel } from './rewardStackingModel';

export interface MonumentRewardLineModel {
    bonus: GameText,
    decays: boolean,
    value: number,
    curve?: LevelCurveModel,
    wave?: number,
    stacking?: RewardStackingModel[],
    multipliesRewards?: string[]
}
