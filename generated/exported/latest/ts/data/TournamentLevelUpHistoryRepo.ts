import { TournamentLevelUpHistoryModel } from '../model/tournamentLevelUpHistoryModel';

export class TournamentLevelUpHistoryBase { constructor(public index: number, public data: TournamentLevelUpHistoryModel) { } }



export const initTournamentLevelUpHistoryRepo = () => {
    return [    
        new TournamentLevelUpHistoryBase(0, <TournamentLevelUpHistoryModel>{
            "shopDay": 238,
            "companion": 168,
            "companionId": "caveD",
            "basePrice": 4000,
            "price": 3600,
            "discounted": true,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentLevelUpHistoryBase(1, <TournamentLevelUpHistoryModel>{
            "shopDay": 238,
            "companion": 2,
            "companionId": "ram",
            "basePrice": 2100,
            "price": 1470,
            "discounted": true,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentLevelUpHistoryBase(2, <TournamentLevelUpHistoryModel>{
            "shopDay": 238,
            "companion": 167,
            "companionId": "fm_frog",
            "basePrice": 1000,
            "price": 1000,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentLevelUpHistoryBase(3, <TournamentLevelUpHistoryModel>{
            "shopDay": 238,
            "companion": 156,
            "companionId": "slimeR",
            "basePrice": 500,
            "price": 500,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentLevelUpHistoryBase(4, <TournamentLevelUpHistoryModel>{
            "shopDay": 238,
            "companion": 3,
            "companionId": "Crystal3",
            "basePrice": 1750,
            "price": 1750,
            "discounted": false,
            "taken": "2026-10-14T06:47:34Z",
            "updated": "2026-10-13T20:27:09Z"
        }),
        new TournamentLevelUpHistoryBase(5, <TournamentLevelUpHistoryModel>{
            "shopDay": 239,
            "companion": 135,
            "companionId": "w6d1",
            "basePrice": 4300,
            "price": 4300,
            "discounted": false,
            "taken": "2026-10-14T21:41:38Z",
            "updated": "2026-10-14T20:28:06Z"
        }),
        new TournamentLevelUpHistoryBase(6, <TournamentLevelUpHistoryModel>{
            "shopDay": 239,
            "companion": 50,
            "companionId": "snakeR",
            "basePrice": 450,
            "price": 450,
            "discounted": false,
            "taken": "2026-10-14T21:41:38Z",
            "updated": "2026-10-14T20:28:06Z"
        }),
        new TournamentLevelUpHistoryBase(7, <TournamentLevelUpHistoryModel>{
            "shopDay": 239,
            "companion": 5,
            "companionId": "w5b1",
            "basePrice": 1400,
            "price": 1400,
            "discounted": false,
            "taken": "2026-10-14T21:41:38Z",
            "updated": "2026-10-14T20:28:06Z"
        }),
        new TournamentLevelUpHistoryBase(8, <TournamentLevelUpHistoryModel>{
            "shopDay": 239,
            "companion": 24,
            "companionId": "Pet10",
            "basePrice": 2500,
            "price": 2500,
            "discounted": false,
            "taken": "2026-10-14T21:41:38Z",
            "updated": "2026-10-14T20:28:06Z"
        }),
        new TournamentLevelUpHistoryBase(9, <TournamentLevelUpHistoryModel>{
            "shopDay": 239,
            "companion": 48,
            "companionId": "mushP",
            "basePrice": 600,
            "price": 600,
            "discounted": false,
            "taken": "2026-10-14T21:41:38Z",
            "updated": "2026-10-14T20:28:06Z"
        }),
        new TournamentLevelUpHistoryBase(10, <TournamentLevelUpHistoryModel>{
            "shopDay": 240,
            "companion": 12,
            "companionId": "caveC",
            "basePrice": 4700,
            "price": 4700,
            "discounted": false,
            "taken": "2026-10-15T21:23:14Z",
            "updated": "2026-10-15T20:27:11Z"
        }),
        new TournamentLevelUpHistoryBase(11, <TournamentLevelUpHistoryModel>{
            "shopDay": 240,
            "companion": 6,
            "companionId": "beanG",
            "basePrice": 1200,
            "price": 1020,
            "discounted": true,
            "taken": "2026-10-15T21:23:14Z",
            "updated": "2026-10-15T20:27:11Z"
        }),
        new TournamentLevelUpHistoryBase(12, <TournamentLevelUpHistoryModel>{
            "shopDay": 240,
            "companion": 15,
            "companionId": "w6b4",
            "basePrice": 2900,
            "price": 2900,
            "discounted": false,
            "taken": "2026-10-15T21:23:14Z",
            "updated": "2026-10-15T20:27:11Z"
        }),
        new TournamentLevelUpHistoryBase(13, <TournamentLevelUpHistoryModel>{
            "shopDay": 240,
            "companion": 2,
            "companionId": "ram",
            "basePrice": 2100,
            "price": 2100,
            "discounted": false,
            "taken": "2026-10-15T21:23:14Z",
            "updated": "2026-10-15T20:27:11Z"
        }),
        new TournamentLevelUpHistoryBase(14, <TournamentLevelUpHistoryModel>{
            "shopDay": 240,
            "companion": 111,
            "companionId": "w4c1",
            "basePrice": 1200,
            "price": 1200,
            "discounted": false,
            "taken": "2026-10-15T21:23:14Z",
            "updated": "2026-10-15T20:27:11Z"
        })    
]
}
