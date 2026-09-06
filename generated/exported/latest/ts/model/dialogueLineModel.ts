import { ExpTypeEnum } from '../enum/expTypeEnum';
import { GameText } from './gameText';

export interface DialogueLineModel {
    index: number,
    kind: string,
    text: GameText,
    nextIndex: number,
    levelRequirement?: number,
    levelType?: ExpTypeEnum,
    questIndex?: number,
    name?: GameText
}
