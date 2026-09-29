import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingCharmModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    charmNumber: string,
    baseValue: number,
    bonus: GameText,
    growth: number
}
