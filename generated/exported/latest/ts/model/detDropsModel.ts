import { DetDropModel } from './detDropModel';

export interface DetDropsModel {
    item: string,
    sources?: DetDropModel[],
    displayName?: string
}
