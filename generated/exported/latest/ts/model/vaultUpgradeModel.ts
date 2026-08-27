export interface VaultUpgradeModel {
    name: string,
    baseCost: number,
    costScaling: number,
    x1: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    x2: number,
    x3: number,
    description: string,
    hasTooltip?: boolean,
    description2: string
}
