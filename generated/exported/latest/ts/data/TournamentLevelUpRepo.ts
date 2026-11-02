import { TournamentLevelUpModel } from '../model/tournamentLevelUpModel';

export class TournamentLevelUpBase { constructor(public index: number, public data: TournamentLevelUpModel) { } }



export const initTournamentLevelUpRepo = () => {
    return [    
        new TournamentLevelUpBase(0, <TournamentLevelUpModel>{
            "companion": 30,
            "basePrice": 3500,
            "price": 2975,
            "companionId": "Pet1",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentLevelUpBase(1, <TournamentLevelUpModel>{
            "companion": 10,
            "basePrice": 600,
            "price": 600,
            "companionId": "frogG",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentLevelUpBase(2, <TournamentLevelUpModel>{
            "companion": 3,
            "basePrice": 1750,
            "price": 1750,
            "companionId": "Crystal3",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentLevelUpBase(3, <TournamentLevelUpModel>{
            "companion": 167,
            "basePrice": 1000,
            "price": 1000,
            "companionId": "fm_frog",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentLevelUpBase(4, <TournamentLevelUpModel>{
            "companion": 109,
            "basePrice": 2500,
            "price": 1250,
            "companionId": "w4b3",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        })    
]
}
