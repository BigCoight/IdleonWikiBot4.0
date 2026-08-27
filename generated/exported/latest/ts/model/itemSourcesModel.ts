import { SourceModel } from './sourceModel';

export interface ItemSourcesModel {
    item: string,
    displayName?: string,
    sources?: SourceModel[]
}
