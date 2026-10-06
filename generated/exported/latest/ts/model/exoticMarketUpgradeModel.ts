import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ExoticMarketUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    bonus: GameText,
    costType: number,
    bonusValue: number,
    diminishing: number,
    unreadColumn5: number
}
