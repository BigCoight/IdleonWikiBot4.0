import { CurrencyModel } from './currencyModel';

export interface DailyGiftMiscDrawModel {
    chance: number,
    first: CurrencyModel,
    firstLeast: number,
    firstMost: number,
    second: CurrencyModel,
    secondLeast: number,
    secondMost: number
}
