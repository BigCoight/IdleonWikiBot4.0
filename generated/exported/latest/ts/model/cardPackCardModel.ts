export interface CardPackCardModel {
    pack: string,
    item: string,
    passes: number,
    perPass: number[],
    chance: number,
    quantity?: number
}
