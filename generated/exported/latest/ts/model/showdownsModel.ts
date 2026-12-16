import { ShowdownBonusModel } from './showdownBonusModel';
import { ShowdownRewardModel } from './showdownRewardModel';

export interface ShowdownsModel {
    base: number,
    ratio: number,
    cycle: number,
    rewards: ShowdownRewardModel[],
    bonuses: ShowdownBonusModel[]
}
