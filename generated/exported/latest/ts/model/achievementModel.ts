import { GameText } from './gameText';

export interface AchievementModel {
    index: number,
    name: GameText,
    quantity: number,
    description: GameText,
    rewards: GameText,
    world: string,
    steamIndex?: number,
    arcadeBallBonus?: number,
    displayOrder?: number
}
