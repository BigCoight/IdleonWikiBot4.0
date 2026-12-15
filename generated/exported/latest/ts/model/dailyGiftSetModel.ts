import { GameText } from './gameText';
import { GiftSetBonusModel } from './giftSetBonusModel';

export interface DailyGiftSetModel {
    set: number,
    topPlushie: GameText,
    nametag: string,
    cape: string,
    hat: string,
    plushie3: GameText,
    plushie2: GameText,
    plushie1: GameText,
    plushie0: GameText,
    misc: GameText,
    bonus0: GiftSetBonusModel,
    bonus1: GiftSetBonusModel,
    bonus2: GiftSetBonusModel,
    bonus3: GiftSetBonusModel,
    colourStep0: number,
    colourStep1: number,
    colourStep2: number,
    colourStep3: number
}
