import { UnitEnum } from '../enum/unitEnum';
import { ArcadeRewordingModel } from './arcadeRewordingModel';
import { ArcadeShopStepRepoRowModel } from './arcadeShopStepRepoRowModel';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface ArcadeShopRowModel {
    index: number,
    order: number,
    effect: string,
    bonus: string,
    unit: UnitEnum,
    curve?: LevelCurveModel,
    maxLevel: number,
    topLevel: number,
    history?: ArcadeRewordingModel[],
    cost?: RulePriceModel,
    costToMax?: number,
    costToMaxReduced?: number,
    maxBonus?: number,
    maxBonusOwned?: number,
    topBonus?: number,
    steps?: ArcadeShopStepRepoRowModel[]
}
