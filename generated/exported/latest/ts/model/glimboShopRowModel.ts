import { RulePriceModel } from './rulePriceModel';
import { VaultUpgradeModel } from './vaultUpgradeModel';

export interface GlimboShopRowModel {
    index: number,
    item: string,
    costGrowth: number,
    vaultUpgrade: number,
    vaultRaiseBoosted: boolean,
    upgrade?: VaultUpgradeModel,
    cost?: RulePriceModel
}
