export interface CompassUpgradeModel {
    name: string,
    baseCost: number,
    costScaling: number,
    dustType: number,
    maxLevel: number,
    bonusValue: number,
    x1: number,
    x2: number,
    x3: number,
    x4: number,
    x5: number,
    description: string,
    group?: string
}
