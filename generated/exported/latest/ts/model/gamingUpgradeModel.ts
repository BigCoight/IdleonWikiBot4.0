import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface GamingUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    unreadColumn1: number,
    unreadColumn2: number,
    unreadColumn3: number,
    unreadColumn4: number,
    desc: GameText
}
