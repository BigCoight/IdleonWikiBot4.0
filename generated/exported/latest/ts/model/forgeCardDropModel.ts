import { ForgeCardTabModel } from './forgeCardTabModel';

export interface ForgeCardDropModel {
    tabs: ForgeCardTabModel[],
    moreThanBars: number,
    exponent: number,
    bonusRoundedUp: boolean,
    bonusPerLevel: number,
    bonusDivisor: number,
    bonusUpgrade: number,
    bonusMaxLevel: number
}
