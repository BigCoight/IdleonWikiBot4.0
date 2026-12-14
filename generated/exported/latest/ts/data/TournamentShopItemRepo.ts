import { TournamentShopItemModel } from '../model/tournamentShopItemModel';

export class TournamentShopItemBase { constructor(public index: number, public data: TournamentShopItemModel) { } }



export const initTournamentShopItemRepo = () => {
    return [    
        new TournamentShopItemBase(0, <TournamentShopItemModel>{
            "companion": 1,
            "basePrice": 3500,
            "price": 3150,
            "companionId": "rift2",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentShopItemBase(1, <TournamentShopItemModel>{
            "companion": 45,
            "basePrice": 500,
            "price": 500,
            "companionId": "w7a1",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentShopItemBase(2, <TournamentShopItemModel>{
            "companion": 40,
            "basePrice": 1250,
            "price": 875,
            "companionId": "w7a4",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentShopItemBase(3, <TournamentShopItemModel>{
            "companion": 44,
            "basePrice": 550,
            "price": 440,
            "companionId": "w7a10",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentShopItemBase(4, <TournamentShopItemModel>{
            "companion": 10,
            "basePrice": 240,
            "price": 240,
            "companionId": "frogG",
            "shopDay": 299,
            "taken": "2026-12-14T03:01:41Z"
        })    
]
}
