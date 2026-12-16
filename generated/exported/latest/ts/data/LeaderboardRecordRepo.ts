import { LeaderboardRecordModel } from '../model/leaderboardRecordModel';

export class LeaderboardRecordBase { constructor(public index: number, public data: LeaderboardRecordModel) { } }



export const initLeaderboardRecordRepo = () => {
    return [    
        new LeaderboardRecordBase(0, <LeaderboardRecordModel>{
            "days": 84
        })    
]
}
