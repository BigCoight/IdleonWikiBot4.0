import { TournamentRaidLineupModel } from '../model/tournamentRaidLineupModel';

export class TournamentRaidLineupBase { constructor(public index: number, public data: TournamentRaidLineupModel) { } }



export const initTournamentRaidLineupRepo = () => {
    return [    
        new TournamentRaidLineupBase(0, <TournamentRaidLineupModel>{
            "difficulty": 0,
            "order": 1,
            "companion": 45,
            "companionId": "w7a1",
            "plus": false,
            "count": 29,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(1, <TournamentRaidLineupModel>{
            "difficulty": 1,
            "order": 1,
            "companion": 45,
            "companionId": "w7a1",
            "plus": false,
            "count": 19,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(2, <TournamentRaidLineupModel>{
            "difficulty": 1,
            "order": 2,
            "companion": 45,
            "companionId": "w7a1",
            "plus": true,
            "count": 6,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(3, <TournamentRaidLineupModel>{
            "difficulty": 1,
            "order": 3,
            "companion": 39,
            "companionId": "w7a8",
            "plus": false,
            "count": 26,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(4, <TournamentRaidLineupModel>{
            "difficulty": 1,
            "order": 4,
            "companion": 39,
            "companionId": "w7a8",
            "plus": true,
            "count": 5,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(5, <TournamentRaidLineupModel>{
            "difficulty": 1,
            "order": 5,
            "companion": 37,
            "companionId": "w7e1",
            "plus": true,
            "count": 3,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(6, <TournamentRaidLineupModel>{
            "difficulty": 2,
            "order": 1,
            "companion": 45,
            "companionId": "w7a1",
            "plus": true,
            "count": 43,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(7, <TournamentRaidLineupModel>{
            "difficulty": 2,
            "order": 2,
            "companion": 39,
            "companionId": "w7a8",
            "plus": true,
            "count": 59,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(8, <TournamentRaidLineupModel>{
            "difficulty": 2,
            "order": 3,
            "companion": 37,
            "companionId": "w7e1",
            "plus": true,
            "count": 14,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentRaidLineupBase(9, <TournamentRaidLineupModel>{
            "difficulty": 2,
            "order": 4,
            "companion": 178,
            "companionId": "w7c3",
            "plus": true,
            "count": 1,
            "raidDay": 180,
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        })    
]
}
