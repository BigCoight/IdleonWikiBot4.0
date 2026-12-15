import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CoralReefUpgradeModel {
    desc: GameText,
    maxLevel: number,
    costBase: number,
    costScaling: number,
    descriptionWidth: number,
    backgroundX: number,
    backgroundY: number,
    levelX: number,
    levelY: number,
    levelOffsetX: number,
    levelOffsetY: number,
    descriptionX: number,
    descriptionY: number,
    markCurves?: Record<string, LevelCurveModel>
}
