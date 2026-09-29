import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingSymbolModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    particleHue: string,
    chanceMultiplier: string,
    description: GameText,
    unreadColumn5: string
}
