import { GameText } from './gameText';

export interface MinigameUpgradeModel {
    minigame: string,
    index: number,
    text: GameText,
    levelSlot: number
}
