import { GameText } from './gameText';

export interface BolaiaStudyModel {
    index: number,
    cavern: GameText,
    description?: string,
    bonusPerLevel?: number
}
