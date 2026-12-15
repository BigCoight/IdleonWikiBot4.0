export interface RandomEventRewardModel {
    item: string,
    oneIn: number,
    event: number,
    boss: string,
    creditChance?: number,
    creditQuantity?: number,
    flurboChance?: number,
    flurboQuantity?: number
}
