import { RollOutcomeModel } from './rollOutcomeModel';

export interface CardPackModel {
    pack: string,
    passes: number,
    outcomes: RollOutcomeModel[]
}
