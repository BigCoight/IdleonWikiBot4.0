import { UnitEnum } from '../enum/unitEnum';
import { ArcadeRewordingModel } from './arcadeRewordingModel';
import { LevelCurveModel } from './levelCurveModel';

export interface ArcadeShopBonusModel {
    index: number,
    order: number,
    effect: string,
    bonus: string,
    unit: UnitEnum,
    curve?: LevelCurveModel,
    maxLevel: number,
    topLevel: number,
    history?: ArcadeRewordingModel[]
}
