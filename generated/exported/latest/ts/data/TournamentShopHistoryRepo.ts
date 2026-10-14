import { TournamentShopHistoryModel } from '../model/tournamentShopHistoryModel';

export class TournamentShopHistoryBase { constructor(public index: number, public data: TournamentShopHistoryModel) { } }



export const initTournamentShopHistoryRepo = () => {
    return [    
        new TournamentShopHistoryBase(0, <TournamentShopHistoryModel>{
            "shopDay": 238,
            "companion": 38,
            "companionId": "w7a5",
            "basePrice": 3100,
            "price": 3100,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentShopHistoryBase(1, <TournamentShopHistoryModel>{
            "shopDay": 238,
            "companion": 7,
            "companionId": "slimeG",
            "basePrice": 275,
            "price": 275,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentShopHistoryBase(2, <TournamentShopHistoryModel>{
            "shopDay": 238,
            "companion": 18,
            "companionId": "frogBIG",
            "basePrice": 600,
            "price": 600,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentShopHistoryBase(3, <TournamentShopHistoryModel>{
            "shopDay": 238,
            "companion": 23,
            "companionId": "mushG",
            "basePrice": 100,
            "price": 100,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentShopHistoryBase(4, <TournamentShopHistoryModel>{
            "shopDay": 238,
            "companion": 40,
            "companionId": "w7a4",
            "basePrice": 1250,
            "price": 1125,
            "discounted": true,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        })    
]
}
