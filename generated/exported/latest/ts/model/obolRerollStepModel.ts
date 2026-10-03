export interface ObolRerollStepModel {
    order: number,
    stat: string,
    oddsLow?: number,
    oddsHigh?: number,
    skips?: string[],
    needs?: string,
    low: number,
    high: string
}
