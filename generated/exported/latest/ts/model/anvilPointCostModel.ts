export interface AnvilPointCostModel {
    index: number,
    boughtFrom: number,
    boughtBelow?: number,
    item: string,
    lastPoint?: number,
    total?: number
}
