import { WornTotalEnum } from '../enum/wornTotalEnum';

export interface WornItemModel {
    repository: string,
    key: string,
    name: string,
    total?: WornTotalEnum,
    amounts: Record<string, number>,
    gate?: string,
    inDungeon?: boolean
}
