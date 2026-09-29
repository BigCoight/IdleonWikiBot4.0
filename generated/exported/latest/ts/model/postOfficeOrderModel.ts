import { PostOfficeExtraModel } from './postOfficeExtraModel';
import { PostOfficePartModel } from './postOfficePartModel';

export interface PostOfficeOrderModel {
    index: number,
    name: string,
    orders?: PostOfficePartModel[],
    rewards?: PostOfficePartModel[],
    extra?: PostOfficeExtraModel
}
