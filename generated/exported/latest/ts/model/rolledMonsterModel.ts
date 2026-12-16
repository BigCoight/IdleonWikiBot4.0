import { GameText } from './gameText';
import { RolledItemModel } from './rolledItemModel';

export interface RolledMonsterModel {
    id: string,
    name: GameText,
    area?: string,
    hp: number,
    coins: number,
    item: RolledItemModel,
    quantity?: number
}
