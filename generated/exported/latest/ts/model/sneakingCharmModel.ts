import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SneakingCharmModel {
    bonusCurve?: LevelCurveModel,
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    charmNumber: string,
    baseValue: number,
    bonus: GameText,
    growth: number
}
