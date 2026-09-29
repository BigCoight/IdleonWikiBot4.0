import { ItemCodeGrantModel } from './itemCodeGrantModel';

export interface ItemCodeGrantsModel {
    item: string,
    displayName?: string,
    grants?: ItemCodeGrantModel[]
}
