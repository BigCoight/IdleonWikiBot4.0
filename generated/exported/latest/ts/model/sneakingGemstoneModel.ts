import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SneakingGemstoneModel {
    bonusCurve?: LevelCurveModel,
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    particleHue: string,
    baseValue: number,
    description: GameText,
    scale: number,
    bonus?: string
}
