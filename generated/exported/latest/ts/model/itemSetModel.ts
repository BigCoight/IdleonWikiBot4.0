import { GameText } from './gameText';

export interface ItemSetModel {
    key: string,
    item: string,
    setName: string,
    slot: string,
    members: number,
    bonus: number,
    effect?: GameText,
    displayName?: string
}
