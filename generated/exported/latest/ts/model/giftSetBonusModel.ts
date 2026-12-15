import { GameText } from './gameText';

export interface GiftSetBonusModel {
    stat: GameText,
    kind: "pct" | "multi" | "base"
}
