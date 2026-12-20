import { TournamentShopItemModel } from '../model/tournamentShopItemModel';

export class TournamentShopItemBase { constructor(public index: number, public data: TournamentShopItemModel) { } }



export const initTournamentShopItemRepo = () => {
    return [    
        new TournamentShopItemBase(0, <TournamentShopItemModel>{
            "companion": 39,
            "basePrice": 2750,
            "price": 2750,
            "companionId": "w7a8",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentShopItemBase(1, <TournamentShopItemModel>{
            "companion": 5,
            "basePrice": 350,
            "price": 350,
            "companionId": "w5b1",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentShopItemBase(2, <TournamentShopItemModel>{
            "companion": 43,
            "basePrice": 600,
            "price": 480,
            "companionId": "w7a7",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentShopItemBase(3, <TournamentShopItemModel>{
            "companion": 46,
            "basePrice": 150,
            "price": 150,
            "companionId": "coconut",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        }),
        new TournamentShopItemBase(4, <TournamentShopItemModel>{
            "companion": 44,
            "basePrice": 550,
            "price": 550,
            "companionId": "w7a10",
            "shopDay": 304,
            "taken": "2026-12-18T22:49:03Z"
        })    
]
}
