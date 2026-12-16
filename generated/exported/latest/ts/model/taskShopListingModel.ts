export interface TaskShopListingModel {
    world: number,
    number: number,
    text: string,
    fills: string[],
    bonusPerPurchase: number,
    cost: number,
    maxPurchases: number,
    requiredTask?: string,
    requiredTier?: number,
    reward?: string,
    rewardName?: string,
    recipes?: string[]
}
