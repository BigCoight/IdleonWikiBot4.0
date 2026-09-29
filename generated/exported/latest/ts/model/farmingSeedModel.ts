import { GameText } from './gameText';

export interface FarmingSeedModel {
    name: GameText,
    seedId: number,
    cropIdMin: number,
    cropIdMax: number,
    levelReq: number,
    nextCropChance: number,
    nextCropDecay: number
}
