export interface RuleStepModel {
    fact: string,
    rule: string,
    arguments: number | string[],
    slotAttribute: string,
    slotPath: number[],
    shown?: string
}
