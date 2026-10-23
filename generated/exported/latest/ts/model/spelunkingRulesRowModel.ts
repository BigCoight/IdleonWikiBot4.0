import { GameText } from './gameText';
import { SpelunkingAutoElixirModel } from './spelunkingAutoElixirModel';

export interface SpelunkingRulesRowModel {
    characterSlots: number[],
    runBonusTexts: GameText[],
    shopUpgrade?: string,
    gemPurchase?: string,
    maxTier?: number,
    tutorialSteps?: number,
    fullClearOption?: number,
    updateMs?: number,
    stepBase?: number,
    extraStepEvery?: number,
    actsBelow?: number,
    afterElixir?: number,
    afterHole?: number,
    spotTries?: number,
    gridCells?: number,
    reachList?: number,
    costList?: number,
    elixirs?: SpelunkingAutoElixirModel[]
}
