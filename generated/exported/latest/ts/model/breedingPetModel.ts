import { BreedingShinyBonusModel } from './breedingShinyBonusModel';

export interface BreedingPetModel {
    petId: string,
    unlockOrder: number,
    geneIndex?: number,
    shinyBonus?: BreedingShinyBonusModel,
    world?: number,
    displayName?: string
}
