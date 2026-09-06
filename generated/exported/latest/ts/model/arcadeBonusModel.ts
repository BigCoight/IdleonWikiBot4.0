import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface ArcadeBonusModel {
    effect: GameText,
    scaling?: ScalingModel,
    type: GameText,
    lvlUpText: GameText
}
