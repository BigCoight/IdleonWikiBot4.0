import { TournamentRaidLootModel } from '../model/tournamentRaidLootModel';

export class TournamentRaidLootBase { constructor(public index: number, public data: TournamentRaidLootModel) { } }



export const initTournamentRaidLootRepo = () => {
    return [    
        new TournamentRaidLootBase(0, <TournamentRaidLootModel>{
            "difficulty": 0,
            "companion": 45,
            "companionId": "w7a1",
            "oneIn": 10,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLootBase(1, <TournamentRaidLootModel>{
            "difficulty": 1,
            "companion": 45,
            "companionId": "w7a1",
            "oneIn": 8,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLootBase(2, <TournamentRaidLootModel>{
            "difficulty": 1,
            "companion": 37,
            "companionId": "w7e1",
            "oneIn": 20,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLootBase(3, <TournamentRaidLootModel>{
            "difficulty": 2,
            "companion": 45,
            "companionId": "w7a1",
            "oneIn": 4,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLootBase(4, <TournamentRaidLootModel>{
            "difficulty": 2,
            "companion": 37,
            "companionId": "w7e1",
            "oneIn": 10,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLootBase(5, <TournamentRaidLootModel>{
            "difficulty": 2,
            "companion": 178,
            "companionId": "w7c3",
            "oneIn": 80,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        })    
]
}
