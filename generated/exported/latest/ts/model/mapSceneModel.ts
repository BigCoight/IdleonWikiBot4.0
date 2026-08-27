import { MapTransitionModel } from './mapTransitionModel';

export interface MapSceneModel {
    mapIndex: number,
    mainNpc?: string,
    afkTargetSide?: string,
    transitions?: MapTransitionModel[],
    npcNodes?: number[]
}
