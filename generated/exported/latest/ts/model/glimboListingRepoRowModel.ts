import { VaultUpgradeModel } from './vaultUpgradeModel';

export interface GlimboListingRepoRowModel {
    index: number,
    item: string,
    costGrowth: number,
    vaultUpgrade: number,
    vaultRaiseBoosted: boolean,
    upgrade?: VaultUpgradeModel
}
