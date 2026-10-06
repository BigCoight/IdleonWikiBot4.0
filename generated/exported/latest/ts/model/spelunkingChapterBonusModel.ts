import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface SpelunkingChapterBonusModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    scaling?: ScalingModel,
    artifactBoosted: number,
    requiredPages: number,
    particleHue: number,
    unreadColumn7: number,
    tryChance?: number,
    leastPages?: number,
    readChances?: number[]
}
