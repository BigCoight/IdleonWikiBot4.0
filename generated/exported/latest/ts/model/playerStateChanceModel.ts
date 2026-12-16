import { AccountTestModel } from './accountTestModel';
import { CardTestModel } from './cardTestModel';

export interface PlayerStateChanceModel {
    accountTests?: AccountTestModel[],
    cardTests?: CardTestModel[],
    chance: number
}
