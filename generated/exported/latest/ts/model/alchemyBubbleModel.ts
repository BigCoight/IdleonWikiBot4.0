import { ComponentModel } from './componentModel';
import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface AlchemyBubbleModel {
    cauldron: string,
    index: number,
    name: GameText,
    scaling?: ScalingModel,
    description: GameText,
    bonusKey?: string,
    requirements?: ComponentModel[],
    chance?: number,
    costGrowth?: number
}
