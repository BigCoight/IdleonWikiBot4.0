export interface SeedInfoModel {
    name: string,
    seedId: number,
    cropIdMin: number,
    cropIdMax: number,
    levelReq: number,
    nextCropChance: number,
    nextCropDecay: number
}
