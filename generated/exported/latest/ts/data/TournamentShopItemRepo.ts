import { TournamentShopItemModel } from '../model/tournamentShopItemModel';

export class TournamentShopItemBase { constructor(public index: number, public data: TournamentShopItemModel) { } }



export const initTournamentShopItemRepo = () => {
    return [    
        new TournamentShopItemBase(0, <TournamentShopItemModel>{
            "companion": 13,
            "basePrice": 3300,
            "price": 3300,
            "companionId": "w6d3",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentShopItemBase(1, <TournamentShopItemModel>{
            "companion": 43,
            "basePrice": 600,
            "price": 600,
            "companionId": "w7a7",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentShopItemBase(2, <TournamentShopItemModel>{
            "companion": 21,
            "basePrice": 150,
            "price": 150,
            "companionId": "frogP",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentShopItemBase(3, <TournamentShopItemModel>{
            "companion": 5,
            "basePrice": 350,
            "price": 315,
            "companionId": "w5b1",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        }),
        new TournamentShopItemBase(4, <TournamentShopItemModel>{
            "companion": 19,
            "basePrice": 550,
            "price": 550,
            "companionId": "potato",
            "shopDay": 246,
            "taken": "2026-10-22T04:26:51Z"
        })    
]
}
