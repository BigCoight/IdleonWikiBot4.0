import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface DungeonPassiveModel {
    effect: GameText,
    scaling?: ScalingModel,
    unit: GameText,
    statKey: GameText
}
