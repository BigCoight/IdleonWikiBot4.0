import { AbilityTypeEnum } from '../enum/abilityTypeEnum';
import { GameText } from './gameText';

export interface PetGeneModel {
    name: GameText,
    abilityType: AbilityTypeEnum,
    x2: number,
    lowerLetter: string,
    upperLetter: string,
    description: GameText,
    combatDescription: GameText
}
