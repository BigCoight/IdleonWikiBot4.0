import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface ChapterBonusModel {
    name: GameText,
    scaling?: ScalingModel,
    x3: number,
    requiredPages: number,
    x5: number,
    x6: number
}
