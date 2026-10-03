import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingGemstoneModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    particleHue: string,
    baseValue: number,
    description: GameText,
    scale: number,
    bonus?: string
}
