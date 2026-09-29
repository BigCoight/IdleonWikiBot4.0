import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingHandItemModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    handKind: number,
    baseValue: number,
    equippedValue: string
}
