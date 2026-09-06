import { GameText } from './gameText';
import { VaultUpgradeModel } from './vaultUpgradeModel';

export interface TieredUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    x1: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    x2: number,
    x3: number,
    description: GameText,
    hasTooltip?: boolean
}

export type AnyTieredUpgradeModel = TieredUpgradeModel | VaultUpgradeModel;
