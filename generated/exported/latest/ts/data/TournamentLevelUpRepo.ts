import { TournamentLevelUpModel } from '../model/tournamentLevelUpModel';

export class TournamentLevelUpBase { constructor(public index: number, public data: TournamentLevelUpModel) { } }



export const initTournamentLevelUpRepo = () => {
    return [    
        new TournamentLevelUpBase(0, <TournamentLevelUpModel>{
            "companion": 30,
            "basePrice": 3500,
            "price": 3500,
            "companionId": "Pet1",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentLevelUpBase(1, <TournamentLevelUpModel>{
            "companion": 167,
            "basePrice": 1000,
            "price": 1000,
            "companionId": "fm_frog",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentLevelUpBase(2, <TournamentLevelUpModel>{
            "companion": 10,
            "basePrice": 600,
            "price": 600,
            "companionId": "frogG",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentLevelUpBase(3, <TournamentLevelUpModel>{
            "companion": 15,
            "basePrice": 2900,
            "price": 2900,
            "companionId": "w6b4",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentLevelUpBase(4, <TournamentLevelUpModel>{
            "companion": 21,
            "basePrice": 1500,
            "price": 1500,
            "companionId": "frogP",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        })    
]
}
