import { RolledMonsterModel } from './rolledMonsterModel';
import { RolledWorldModel } from './rolledWorldModel';

export interface ClassRollDropsModel {
    chance: number,
    most: number,
    worlds: RolledWorldModel[],
    unplaced: RolledMonsterModel[]
}
