import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface JarCollectibleModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    bonusPerLevel: number,
    unreadValue2: string,
    description: GameText
}
