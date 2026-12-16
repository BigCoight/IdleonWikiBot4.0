export interface PetMartStatModel {
    mart: string,
    name: string,
    base: number,
    seen: number,
    share: number,
    discounted: number,
    deepest?: number,
    last?: string,
    meanGap?: number,
    longestGap?: number,
    days: number
}
