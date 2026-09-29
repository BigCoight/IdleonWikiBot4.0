import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingPristineCharmModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    charmNumber: string,
    bonusValue: number,
    description: GameText,
    bonus: GameText
}
