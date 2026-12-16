export interface PetMartOfferModel {
    mart: string,
    day: number,
    slot: number,
    name: string,
    price: number,
    base: number,
    was?: number,
    discount?: number,
    date?: string,
    latest: boolean
}
