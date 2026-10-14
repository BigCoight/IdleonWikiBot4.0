export interface SkillingNodeModel {
    id: string,
    skill: string,
    name: string,
    defence: number,
    exp: number,
    firstChance?: number,
    everyHit?: number,
    moreItems: number[],
    areas: string[],
    nest?: string
}
