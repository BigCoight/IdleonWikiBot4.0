import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface SpelunkingChapterBonusModel {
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
