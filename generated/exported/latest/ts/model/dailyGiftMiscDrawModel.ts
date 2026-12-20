import { CurrencyModel } from './currencyModel';

export interface DailyGiftMiscDrawModel {
    name: string,
    chance: number,
    first: CurrencyModel,
    firstLeast: number,
    firstMost: number,
    second: CurrencyModel,
    secondLeast: number,
    secondMost: number
}
