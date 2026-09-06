import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface NinjaSymbolModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    x1: string,
    x2: string,
    description: GameText,
    x3: string
}
