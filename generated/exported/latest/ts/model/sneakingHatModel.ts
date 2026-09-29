import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';

export interface SneakingHatModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText,
    picture: number,
    description: GameText
}
