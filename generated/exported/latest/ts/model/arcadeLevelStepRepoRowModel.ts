import { CurrencyModel } from './currencyModel';

export interface ArcadeLevelStepRepoRowModel {
    level: number,
    value: number,
    withCompanion?: number,
    price?: number,
    counter?: number,
    currency?: CurrencyModel
}
