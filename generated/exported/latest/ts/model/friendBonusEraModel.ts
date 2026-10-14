import { FriendBonusesRecordModel } from './friendBonusesRecordModel';

export interface FriendBonusEraModel {
    first: string,
    last: string,
    published?: string,
    record: FriendBonusesRecordModel
}
