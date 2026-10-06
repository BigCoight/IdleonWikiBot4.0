import { GameText } from './gameText';

export interface GemShopEvolvingBundleModel {
    shopItem: number,
    lowerNumber: number,
    upperNumber: number,
    priceDollars: number,
    code: string,
    name: GameText
}
