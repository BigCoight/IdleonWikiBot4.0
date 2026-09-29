import { GameText } from './gameText';

export interface JarCollectibleModel {
    index: number,
    name: GameText,
    bonusPerLevel: number,
    unreadValue2: string,
    description: GameText
}
