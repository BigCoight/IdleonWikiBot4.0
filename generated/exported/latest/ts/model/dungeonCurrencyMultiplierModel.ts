export interface DungeonCurrencyMultiplierModel {
    fact: string,
    rule: string,
    arguments: number | string[],
    bound?: Record<string, number>,
    item: string
}
