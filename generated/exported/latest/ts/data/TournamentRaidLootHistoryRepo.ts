import { TournamentRaidLootHistoryModel } from '../model/tournamentRaidLootHistoryModel';

export class TournamentRaidLootHistoryBase { constructor(public index: number, public data: TournamentRaidLootHistoryModel) { } }



export const initTournamentRaidLootHistoryRepo = () => {
    return [    
        new TournamentRaidLootHistoryBase(0, <TournamentRaidLootHistoryModel>{
            "difficulty": 0,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 20,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(1, <TournamentRaidLootHistoryModel>{
            "difficulty": 1,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 15,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(2, <TournamentRaidLootHistoryModel>{
            "difficulty": 1,
            "companion": 172,
            "companionId": "r0c",
            "oneIn": 30,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(3, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 10,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(4, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 172,
            "companionId": "r0c",
            "oneIn": 25,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(5, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 173,
            "companionId": "r0d",
            "oneIn": 50,
            "raidDay": 115,
            "shopDay": 239,
            "taken": "2026-10-14T21:41:38Z"
        }),
        new TournamentRaidLootHistoryBase(6, <TournamentRaidLootHistoryModel>{
            "difficulty": 0,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 20,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        }),
        new TournamentRaidLootHistoryBase(7, <TournamentRaidLootHistoryModel>{
            "difficulty": 1,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 15,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        }),
        new TournamentRaidLootHistoryBase(8, <TournamentRaidLootHistoryModel>{
            "difficulty": 1,
            "companion": 172,
            "companionId": "r0c",
            "oneIn": 30,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        }),
        new TournamentRaidLootHistoryBase(9, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 170,
            "companionId": "r0a",
            "oneIn": 10,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        }),
        new TournamentRaidLootHistoryBase(10, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 172,
            "companionId": "r0c",
            "oneIn": 25,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        }),
        new TournamentRaidLootHistoryBase(11, <TournamentRaidLootHistoryModel>{
            "difficulty": 2,
            "companion": 173,
            "companionId": "r0d",
            "oneIn": 50,
            "raidDay": 116,
            "shopDay": 240,
            "taken": "2026-10-15T21:23:14Z"
        })    
]
}
