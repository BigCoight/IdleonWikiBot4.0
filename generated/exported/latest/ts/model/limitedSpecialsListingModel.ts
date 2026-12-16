import { LimitedSpecialsOfferModel } from './limitedSpecialsOfferModel';

export interface LimitedSpecialsListingModel {
    first: string,
    last: string,
    started?: string,
    ended?: string,
    current: boolean,
    offer: LimitedSpecialsOfferModel,
    itemId?: string,
    limit?: number,
    final?: number,
    total?: number
}
