import { MultiplierFromEnum } from '../enum/multiplierFromEnum';

export interface PetMartGemDayModel {
    shopDay: number,
    date: string,
    gems: number,
    multiplier: number,
    multiplierFrom: MultiplierFromEnum
}
