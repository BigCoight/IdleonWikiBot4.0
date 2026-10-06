import { LimitedSpecialsOfferModel } from './limitedSpecialsOfferModel';

export interface LimitedSpecialsPeriodModel {
    first: string,
    last: string,
    started?: string,
    ended?: string,
    builds?: string[],
    offers?: LimitedSpecialsOfferModel[]
}
