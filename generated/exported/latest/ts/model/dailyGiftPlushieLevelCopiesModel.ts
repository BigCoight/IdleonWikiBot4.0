import { PlushieLevelBonusModel } from './plushieLevelBonusModel';

export interface DailyGiftPlushieLevelCopiesModel {
    plushie: number,
    level: number,
    bonus: PlushieLevelBonusModel,
    copies?: number
}
