import { ShinyBonusModel } from './shinyBonusModel';

export interface PetModel {
    petId: string,
    unlockOrder: number,
    geneIndex?: number,
    shinyBonus?: ShinyBonusModel,
    world?: number,
    displayName?: string
}
