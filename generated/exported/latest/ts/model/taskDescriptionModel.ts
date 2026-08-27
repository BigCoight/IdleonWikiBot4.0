export interface TaskDescriptionModel {
    name: string,
    description: string,
    x1: string,
    x2: number,
    secondLine: string,
    thresholds?: number[],
    group?: number
}
