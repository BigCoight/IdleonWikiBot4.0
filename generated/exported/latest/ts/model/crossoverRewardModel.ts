import { CrossoverDropModel } from './crossoverDropModel';

export interface CrossoverRewardModel {
    tier: number,
    drops?: CrossoverDropModel[],
    raises?: Record<string, number>,
    sets?: Record<string, number>
}
