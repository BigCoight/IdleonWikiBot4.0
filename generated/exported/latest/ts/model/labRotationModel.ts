export interface LabRotationModel {
    weekSeconds: number,
    rollScale: number,
    slotSeeds: number[],
    chipOneShort: number,
    slotStep: number,
    rerollStep: number,
    rerollAttempts: number,
    alwaysFrom: number,
    alwaysTo: number,
    blingFrom: number,
    blingTo: number,
    bling: number,
    swapBy: number,
    swapLeast: number
}
