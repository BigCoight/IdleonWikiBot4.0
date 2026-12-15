export interface RuleFormulaModel {
    fact: string,
    rule: string,
    arguments: number | string[],
    bound?: Record<string, number>
}
