import { SlotLineEnum } from '../enum/slotLineEnum';
import { SlotLevelModel } from './slotLevelModel';

export interface CharacterSlotLineModel {
    key: SlotLineEnum,
    levels: SlotLevelModel[]
}
