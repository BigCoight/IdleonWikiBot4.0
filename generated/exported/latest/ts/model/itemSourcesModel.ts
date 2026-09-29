import { ItemSourceModel } from './itemSourceModel';

export interface ItemSourcesModel {
    item: string,
    displayName?: string,
    sources?: ItemSourceModel[]
}
