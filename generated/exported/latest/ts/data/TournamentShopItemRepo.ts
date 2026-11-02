import { TournamentShopItemModel } from '../model/tournamentShopItemModel';

export class TournamentShopItemBase { constructor(public index: number, public data: TournamentShopItemModel) { } }



export const initTournamentShopItemRepo = () => {
    return [    
        new TournamentShopItemBase(0, <TournamentShopItemModel>{
            "companion": 38,
            "basePrice": 3100,
            "price": 3100,
            "companionId": "w7a5",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentShopItemBase(1, <TournamentShopItemModel>{
            "companion": 19,
            "basePrice": 550,
            "price": 550,
            "companionId": "potato",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentShopItemBase(2, <TournamentShopItemModel>{
            "companion": 16,
            "basePrice": 1200,
            "price": 1080,
            "companionId": "Crystal4",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentShopItemBase(3, <TournamentShopItemModel>{
            "companion": 21,
            "basePrice": 150,
            "price": 150,
            "companionId": "frogP",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentShopItemBase(4, <TournamentShopItemModel>{
            "companion": 44,
            "basePrice": 550,
            "price": 550,
            "companionId": "w7a10",
            "shopDay": 257,
            "taken": "2026-11-02T03:02:51Z"
        })    
]
}
