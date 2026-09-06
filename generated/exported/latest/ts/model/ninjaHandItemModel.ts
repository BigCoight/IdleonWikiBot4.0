import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface NinjaHandItemModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    handKind: number,
    baseValue: number,
    x1: string
}
