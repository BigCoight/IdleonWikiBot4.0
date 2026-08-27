export interface GemShopItemModel {
    item: string,
    shopName: string,
    description: string,
    cost?: number,
    x1?: number,
    maxPurchases: number,
    quantity: number,
    costIncrement?: number,
    section?: string
}
