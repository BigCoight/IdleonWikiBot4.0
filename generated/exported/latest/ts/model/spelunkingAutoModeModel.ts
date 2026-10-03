import { SpelunkingAutoElixirModel } from './spelunkingAutoElixirModel';

export interface SpelunkingAutoModeModel {
    shopUpgrade: string,
    gemPurchase: string,
    maxTier: number,
    tutorialSteps: number,
    fullClearOption: number,
    updateMs: number,
    stepBase: number,
    extraStepEvery: number,
    actsBelow: number,
    afterElixir: number,
    afterHole: number,
    spotTries: number,
    gridCells: number,
    reachList: number,
    costList: number,
    elixirs: SpelunkingAutoElixirModel[]
}
