import { AlchemyGiftBandModel } from './alchemyGiftBandModel';

export interface AlchemyLevelUpGiftModel {
    bands: AlchemyGiftBandModel[],
    whileQuest: string,
    also: string
}
