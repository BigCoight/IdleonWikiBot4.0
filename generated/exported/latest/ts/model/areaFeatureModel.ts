import { GameText } from './gameText';

export interface AreaFeatureModel {
    map: number,
    area: GameText,
    world: string,
    kind: "area" | "enemy" | "fishing" | "npc" | "node" | "boss" | "miniboss" | "critter" | "vendor" | "portal",
    name?: GameText,
    id?: string,
    skill?: string,
    drop?: string,
    exit?: number,
    sideRoom?: boolean
}
