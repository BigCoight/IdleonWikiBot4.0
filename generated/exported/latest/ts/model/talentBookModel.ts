import { SourceKindEnum } from '../enum/sourceKindEnum';
import { SourceNamedByEnum } from '../enum/sourceNamedByEnum';

export interface TalentBookModel {
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    namedBy?: SourceNamedByEnum,
    low?: number,
    high?: number,
    chance?: number,
    table?: string,
    cost?: number,
    giver?: string,
    more?: string,
    monsters?: string[],
    meritShop?: number,
    meritRow?: number,
    perPurchase?: number,
    island?: string,
    phrase?: string,
    dream?: number,
    currency?: string,
    origin?: string
}
