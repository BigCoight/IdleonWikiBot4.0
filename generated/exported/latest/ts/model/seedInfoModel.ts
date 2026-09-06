import { GameText } from './gameText';

export interface SeedInfoModel {
    name: GameText,
    seedId: number,
    cropIdMin: number,
    cropIdMax: number,
    levelReq: number,
    nextCropChance: number,
    nextCropDecay: number
}
