import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface ChapterBonusModel {
    name: GameText,
    scaling?: ScalingModel,
    x3: number,
    x4: number,
    x5: number,
    x6: number
}
