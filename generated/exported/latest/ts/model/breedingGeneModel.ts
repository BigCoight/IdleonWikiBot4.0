import { AbilityTypeEnum } from '../enum/abilityTypeEnum';
import { GameText } from './gameText';

export interface BreedingGeneModel {
    name: GameText,
    abilityType: AbilityTypeEnum,
    abilityCooldown: number,
    lowerLetter: string,
    upperLetter: string,
    description: GameText,
    combatDescription: GameText
}
