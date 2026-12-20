import { TournamentLevelUpModel } from '../model/tournamentLevelUpModel';

export class TournamentLevelUpBase { constructor(public index: number, public data: TournamentLevelUpModel) { } }



export const initTournamentLevelUpRepo = () => {
    return [    
        new TournamentLevelUpBase(0, <TournamentLevelUpModel>{
            "companion": 12,
            "basePrice": 4700,
            "price": 4700,
            "companionId": "caveC",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentLevelUpBase(1, <TournamentLevelUpModel>{
            "companion": 8,
            "basePrice": 800,
            "price": 800,
            "companionId": "jarSand",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentLevelUpBase(2, <TournamentLevelUpModel>{
            "companion": 9,
            "basePrice": 700,
            "price": 630,
            "companionId": "bloque",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentLevelUpBase(3, <TournamentLevelUpModel>{
            "companion": 32,
            "basePrice": 2800,
            "price": 2520,
            "companionId": "Pet4",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentLevelUpBase(4, <TournamentLevelUpModel>{
            "companion": 156,
            "basePrice": 500,
            "price": 500,
            "companionId": "slimeR",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        })    
]
}
