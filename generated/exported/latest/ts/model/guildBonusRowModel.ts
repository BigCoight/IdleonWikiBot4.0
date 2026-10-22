import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface GuildBonusRowModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    xPos: number,
    yPos: number,
    bonus: GameText,
    scaling?: ScalingModel,
    maxLevel: number,
    reqIndex: number,
    reqLevel: number,
    gpBaseCost: number,
    gpIncrease: number,
    continued?: string,
    inverseOf?: number,
    membersFrom?: number
}
