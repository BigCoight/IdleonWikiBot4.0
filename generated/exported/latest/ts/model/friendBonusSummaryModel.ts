import { FriendShareRowModel } from './friendShareRowModel';

export interface FriendBonusSummaryModel {
    levelCap: number,
    offeredBy?: string,
    shares: FriendShareRowModel[]
}
