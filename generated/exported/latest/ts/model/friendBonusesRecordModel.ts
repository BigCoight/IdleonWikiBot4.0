import { FriendBonusModel } from './friendBonusModel';
import { FriendCurveModel } from './friendCurveModel';
import { FriendShareModel } from './friendShareModel';

export interface FriendBonusesRecordModel {
    bonuses: FriendBonusModel[],
    curve: FriendCurveModel,
    offered?: number[],
    offeredBy?: string,
    shares: FriendShareModel[]
}
