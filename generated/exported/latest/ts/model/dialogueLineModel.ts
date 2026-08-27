import { ExpTypeEnum } from '../enum/expTypeEnum';

export interface DialogueLineModel {
    index: number,
    kind: string,
    text: string,
    nextIndex: number,
    levelRequirement?: number,
    levelType?: ExpTypeEnum,
    questIndex?: number,
    name?: string
}
