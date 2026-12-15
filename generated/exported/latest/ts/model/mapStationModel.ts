import { GameText } from './gameText';

export interface MapStationModel {
    key?: string,
    map: number,
    area?: GameText,
    instance?: number,
    picture: string,
    actorType?: string,
    handler?: string,
    menu?: number,
    menu2?: number,
    name?: string,
    npc?: string
}
