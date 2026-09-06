import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface GuildBonusModel {
    name: GameText,
    xPos: number,
    yPos: number,
    bonus: GameText,
    scaling?: ScalingModel,
    maxLevel: number,
    reqIndex: number,
    reqLevel: number,
    gpBaseCost: number,
    gpIncrease: number
}
