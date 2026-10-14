export interface TournamentShopHistoryModel {
    shopDay: number,
    companion: number,
    companionId?: string,
    basePrice: number,
    price: number,
    discounted: boolean,
    taken: string,
    updated?: string
}
