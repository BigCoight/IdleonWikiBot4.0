import { TournamentLevelUpModel } from '../model/tournamentLevelUpModel';

export class TournamentLevelUpBase { constructor(public index: number, public data: TournamentLevelUpModel) { } }



export const initTournamentLevelUpRepo = () => {
    return [    
        new TournamentLevelUpBase(0, <TournamentLevelUpModel>{
            "companion": 13,
            "basePrice": 3800,
            "price": 3800,
            "companionId": "w6d3",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentLevelUpBase(1, <TournamentLevelUpModel>{
            "companion": 6,
            "basePrice": 1200,
            "price": 1200,
            "companionId": "beanG",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentLevelUpBase(2, <TournamentLevelUpModel>{
            "companion": 21,
            "basePrice": 1500,
            "price": 1500,
            "companionId": "frogP",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentLevelUpBase(3, <TournamentLevelUpModel>{
            "companion": 109,
            "basePrice": 2500,
            "price": 2500,
            "companionId": "w4b3",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentLevelUpBase(4, <TournamentLevelUpModel>{
            "companion": 170,
            "basePrice": 2500,
            "price": 2500,
            "companionId": "r0a",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        })    
]
}
