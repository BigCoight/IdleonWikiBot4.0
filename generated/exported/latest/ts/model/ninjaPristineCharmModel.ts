import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface NinjaPristineCharmModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    x1: string,
    bonusValue: number,
    description: GameText,
    bonus: GameText
}
