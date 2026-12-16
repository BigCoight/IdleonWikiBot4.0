import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface TomeBubbleModel {
    name: GameText,
    cauldron: string,
    number: number,
    text: GameText,
    scaling: ScalingModel
}
