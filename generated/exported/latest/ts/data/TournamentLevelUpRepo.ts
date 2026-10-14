import { TournamentLevelUpModel } from '../model/tournamentLevelUpModel';

export class TournamentLevelUpBase { constructor(public index: number, public data: TournamentLevelUpModel) { } }



export const initTournamentLevelUpRepo = () => {
    return [    
        new TournamentLevelUpBase(0, <TournamentLevelUpModel>{
            "companion": 168,
            "basePrice": 4000,
            "price": 3600,
            "companionId": "caveD",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentLevelUpBase(1, <TournamentLevelUpModel>{
            "companion": 2,
            "basePrice": 2100,
            "price": 1470,
            "companionId": "ram",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentLevelUpBase(2, <TournamentLevelUpModel>{
            "companion": 167,
            "basePrice": 1000,
            "price": 1000,
            "companionId": "fm_frog",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentLevelUpBase(3, <TournamentLevelUpModel>{
            "companion": 156,
            "basePrice": 500,
            "price": 500,
            "companionId": "slimeR",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentLevelUpBase(4, <TournamentLevelUpModel>{
            "companion": 3,
            "basePrice": 1750,
            "price": 1750,
            "companionId": "Crystal3",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        })    
]
}
