import { TournamentShopItemModel } from '../model/tournamentShopItemModel';

export class TournamentShopItemBase { constructor(public index: number, public data: TournamentShopItemModel) { } }



export const initTournamentShopItemRepo = () => {
    return [    
        new TournamentShopItemBase(0, <TournamentShopItemModel>{
            "companion": 38,
            "basePrice": 3100,
            "price": 3100,
            "companionId": "w7a5",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentShopItemBase(1, <TournamentShopItemModel>{
            "companion": 7,
            "basePrice": 275,
            "price": 275,
            "companionId": "slimeG",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentShopItemBase(2, <TournamentShopItemModel>{
            "companion": 18,
            "basePrice": 600,
            "price": 600,
            "companionId": "frogBIG",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentShopItemBase(3, <TournamentShopItemModel>{
            "companion": 23,
            "basePrice": 100,
            "price": 100,
            "companionId": "mushG",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        }),
        new TournamentShopItemBase(4, <TournamentShopItemModel>{
            "companion": 40,
            "basePrice": 1250,
            "price": 1125,
            "companionId": "w7a4",
            "shopDay": 238,
            "taken": "2026-10-14T06:11:46Z"
        })    
]
}
