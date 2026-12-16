export interface RoyalStatueListingModel {
    index: number,
    name?: string,
    text: string,
    baseBonus: number,
    bonusPerLevel: number,
    restoreItem: string,
    restoreChance: number,
    enchantItem: string,
    enchantChance: number,
    enchantRule: string,
    perTry: number
}
