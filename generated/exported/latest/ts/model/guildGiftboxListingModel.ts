export interface GuildGiftboxListingModel {
    position: number,
    item?: string,
    type?: string,
    quantity?: number,
    low?: number,
    high?: number,
    chance?: number,
    quantityKind: string
}
