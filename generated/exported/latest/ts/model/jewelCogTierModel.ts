export interface JewelCogTierModel {
    tier: number,
    name: string,
    item: string,
    chance: number,
    chanceOrBetter: number,
    boostLow?: number,
    boostHigh?: number,
    areaChance?: number
}
