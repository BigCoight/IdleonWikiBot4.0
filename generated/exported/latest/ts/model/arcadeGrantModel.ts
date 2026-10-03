import { ArcadeGrantItemModel } from './arcadeGrantItemModel';

export interface ArcadeGrantModel {
    id: string,
    items?: ArcadeGrantItemModel[],
    upper?: number,
    slots?: number[],
    currencies?: string[],
    gems?: boolean,
    money?: boolean,
    placed?: string,
    portal?: string
}
