import { ComponentModel } from './componentModel';
import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface BubbleModel {
    cauldron: string,
    index: number,
    name: GameText,
    scaling?: ScalingModel,
    description: GameText,
    bonusKey?: string,
    requirements?: ComponentModel[],
    chance?: number
}
