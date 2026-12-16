import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { MineheadGlimboTradeModel } from './mineheadGlimboTradeModel';
import { RulePriceModel } from './rulePriceModel';
import { VaultMostUpgradeModel } from './vaultMostUpgradeModel';

export interface VaultShopRowModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    description: GameText,
    hasTooltip?: boolean,
    filler1: number,
    filler2: number,
    filler3: number,
    description2: GameText,
    mastery?: number,
    extraLevels?: number[][],
    everyLevels?: number[],
    costMultiplier?: number,
    hints?: GameText[],
    reads?: string[],
    trade?: MineheadGlimboTradeModel,
    mostListed?: VaultMostUpgradeModel,
    index: number,
    raisedMax?: number,
    traded?: boolean,
    boosted?: boolean,
    bundled?: boolean,
    listed?: boolean,
    cost?: RulePriceModel,
    totalCost?: number
}
