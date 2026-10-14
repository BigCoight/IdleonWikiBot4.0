import { KillroyBonusReaderModel } from './killroyBonusReaderModel';
import { LevelCurveModel } from './levelCurveModel';

export interface KillroyShopBonusModel {
    index: number,
    slot: number,
    base: number,
    gain: number,
    half: number,
    cap: number,
    bonusCurve?: LevelCurveModel,
    mark: string,
    unit: string,
    divisor: number,
    rounding: string,
    text?: string,
    firstLine?: string,
    textFrom?: number,
    purchaseChance?: number,
    rollWhileBelow?: number,
    readers?: KillroyBonusReaderModel[],
    disagrees?: boolean,
    examplePurchases: number,
    exampleShown: number
}
