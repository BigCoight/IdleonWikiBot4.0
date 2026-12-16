export interface RulePriceModel {
    fact: string,
    rule: string,
    arguments: number | string[],
    input: string,
    named?: string,
    page?: Record<string, number>
}
