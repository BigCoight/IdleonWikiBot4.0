import { GameText } from './gameText';
import { MapTransitionModel } from './mapTransitionModel';

export interface MapModel {
    id: number,
    internalName: string,
    name?: GameText,
    world?: string,
    enemy?: string,
    portalRequirements?: number[],
    maxOnScreen?: number,
    mainNpc?: string,
    afkTargetSide?: string,
    transitions?: MapTransitionModel[],
    npcNodes?: number[],
    sideRooms?: GameText[]
}
