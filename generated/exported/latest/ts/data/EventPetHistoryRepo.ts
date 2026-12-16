import { EventPetEraModel } from '../model/eventPetEraModel';
import { PetGambleModel } from '../model/petGambleModel';
import { WishGambleModel } from '../model/wishGambleModel';

export class EventPetEraBase { constructor(public index: number, public data: EventPetEraModel) { } }



export const initEventPetHistoryRepo = () => {
    return [    
        new EventPetEraBase(0, <EventPetEraModel>{
            "kind": "wish",
            "first": "1.04",
            "last": "1.26",
            "published": "2025-12-08",
            "event": "SummerSummer",
            "wish": {
                "box": 501,
                "cost": 275,
                "base": 80,
                "divide": 100,
                "pity": 80
            },
            "pet": undefined,
            "companion": undefined,
            "carries": false
        }),
        new EventPetEraBase(1, <EventPetEraModel>{
            "kind": "pet",
            "first": "1.09",
            "last": "1.12a",
            "published": "2026-03-17",
            "event": "NowayyyYes",
            "wish": undefined,
            "pet": {
                "box": 601,
                "pet": 160,
                "cost": 290,
                "least": 3000,
                "base": 100,
                "cap": 99,
                "divide": 2,
                "pity": 60
            },
            "companion": "slimeB",
            "carries": true
        }),
        new EventPetEraBase(2, <EventPetEraModel>{
            "kind": "pet",
            "first": "1.13",
            "last": "1.18c",
            "published": "2026-04-17",
            "event": "EventioG",
            "wish": undefined,
            "pet": {
                "box": 601,
                "pet": 161,
                "cost": 295,
                "least": 3000,
                "base": 100,
                "cap": 99,
                "divide": 2,
                "pity": 60
            },
            "companion": "poppy",
            "carries": true
        }),
        new EventPetEraBase(3, <EventPetEraModel>{
            "kind": "pet",
            "first": "1.19",
            "last": "1.20b",
            "published": "2026-06-21",
            "event": "SummerFunner",
            "wish": undefined,
            "pet": {
                "box": 601,
                "pet": 169,
                "cost": 295,
                "least": 3000,
                "base": 100,
                "cap": 99,
                "divide": 2,
                "pity": 60
            },
            "companion": "fm_goose",
            "carries": true
        }),
        new EventPetEraBase(4, <EventPetEraModel>{
            "kind": "pet",
            "first": "1.20c",
            "last": "1.23a",
            "published": undefined,
            "event": "CropFun",
            "wish": undefined,
            "pet": {
                "box": 601,
                "pet": 174,
                "cost": 375,
                "least": 3000,
                "base": 100,
                "cap": 99,
                "divide": 2,
                "pity": 60
            },
            "companion": "fm_rat",
            "carries": true
        }),
        new EventPetEraBase(5, <EventPetEraModel>{
            "kind": "pet",
            "first": "1.24",
            "last": "1.26",
            "published": "2026-10-21",
            "event": "SpoopyYes",
            "wish": undefined,
            "pet": {
                "box": 601,
                "pet": 173,
                "cost": 390,
                "least": 3000,
                "base": 100,
                "cap": 99,
                "divide": 2,
                "pity": 60
            },
            "companion": "r0d",
            "carries": true
        })    
]
}
