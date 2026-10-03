import { BonusReadingEnum } from '../enum/bonusReadingEnum';

export interface KillroyBonusReaderModel {
    place: string,
    term: string,
    sum: string,
    reading: BonusReadingEnum,
    exampleApplied: number,
    capApplied: number
}
