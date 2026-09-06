import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface NinjaGemstoneModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    x1: string,
    baseValue: number,
    description: GameText,
    scale: number
}
