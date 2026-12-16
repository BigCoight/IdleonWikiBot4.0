import { LeaderboardBoardModel } from '../model/leaderboardBoardModel';

export class LeaderboardBoardBase { constructor(public index: number, public data: LeaderboardBoardModel) { } }



export const initLeaderboardBoardRepo = () => {
    return [    
        new LeaderboardBoardBase(0, <LeaderboardBoardModel>{
            "board": "R0",
            "boardName": "Beginner Raid"
        }),
        new LeaderboardBoardBase(1, <LeaderboardBoardModel>{
            "board": "R1",
            "boardName": "Veteran Raid"
        }),
        new LeaderboardBoardBase(2, <LeaderboardBoardModel>{
            "board": "R2",
            "boardName": "Nightmare Raid"
        }),
        new LeaderboardBoardBase(3, <LeaderboardBoardModel>{
            "board": "T0",
            "boardName": "Bronze"
        }),
        new LeaderboardBoardBase(4, <LeaderboardBoardModel>{
            "board": "T1",
            "boardName": "Silver"
        }),
        new LeaderboardBoardBase(5, <LeaderboardBoardModel>{
            "board": "T2",
            "boardName": "Gold"
        })    
]
}
