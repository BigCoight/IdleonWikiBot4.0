import { PlushieLevelBonusModel } from './plushieLevelBonusModel';

export interface DailyGiftPlushieLevelsCopiesRowModel {
    plushie: number,
    level: number,
    bonus: PlushieLevelBonusModel,
    copies?: number
}
