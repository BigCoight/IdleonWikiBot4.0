import { EventShopEditionModel } from './eventShopEditionModel';

export interface EventShopHistoryModel {
    index: number,
    name?: string,
    editions?: EventShopEditionModel[]
}
