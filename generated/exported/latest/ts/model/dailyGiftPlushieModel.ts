import { GameText } from './gameText';
import { PlushieLevelBonusModel } from './plushieLevelBonusModel';

export interface DailyGiftPlushieModel {
    plushie: number,
    set: number,
    name: GameText,
    rarity: number,
    unreadColumn3: GameText,
    unreadColumn4: GameText,
    level0: PlushieLevelBonusModel,
    level1: PlushieLevelBonusModel,
    level2: PlushieLevelBonusModel,
    unreadLevel3: GameText,
    unreadLevel4: GameText,
    unreadLevel5: GameText
}
