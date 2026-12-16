import { GameText } from './gameText';

export interface PetMartBundleModel {
    name: GameText,
    pet: string,
    offered?: number,
    gems: number,
    crystals: number,
    priceDollars: number
}
