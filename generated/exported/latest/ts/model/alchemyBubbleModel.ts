import { ComponentModel } from './componentModel';
import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface AlchemyBubbleModel {
    bonusCurve?: LevelCurveModel,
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
