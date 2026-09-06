import { GameText } from './gameText';

export interface DungeonTraitSetModel {
    name: string,
    rank: number,
    traits?: GameText[]
}
