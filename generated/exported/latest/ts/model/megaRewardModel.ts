import { GameText } from './gameText';

export interface MegaRewardModel {
    owner: string,
    index: number,
    name: GameText,
    description: GameText,
    repeatFirst?: number,
    repeatStep?: number
}
