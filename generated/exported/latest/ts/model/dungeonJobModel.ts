import { GameText } from './gameText';

export interface DungeonJobModel {
    index: number,
    description: GameText,
    requiredAmount: number,
    unreadColumn2: number,
    clearsProgress: boolean
}
