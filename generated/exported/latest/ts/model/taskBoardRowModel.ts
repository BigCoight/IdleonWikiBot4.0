export interface TaskBoardRowModel {
    world: number,
    position: number,
    name: string,
    text: string,
    tier: number,
    step: number,
    threshold: number,
    word?: string,
    points: number,
    tierCost?: number,
    totalCost?: number,
    achievements?: number,
    merits?: number
}
