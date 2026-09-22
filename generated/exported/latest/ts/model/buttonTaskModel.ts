import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface ButtonTaskModel {
    index: number,
    description: GameText,
    scaling?: ScalingModel,
    filler: number,
    cycles?: number[]
}
