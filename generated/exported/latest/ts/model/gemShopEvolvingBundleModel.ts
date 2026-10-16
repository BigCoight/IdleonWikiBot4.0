import { GameText } from './gameText';

export interface GemShopEvolvingBundleModel {
    companion: number,
    gems: number,
    petCrystals: number,
    priceDollars: number,
    code: string,
    name: GameText
}
