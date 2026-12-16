import { FriendBonusEraModel } from '../model/friendBonusEraModel';
import { FriendBonusesRecordModel } from '../model/friendBonusesRecordModel';

export class FriendBonusEraBase { constructor(public index: number, public data: FriendBonusEraModel) { } }



export const initFriendBonusHistoryRepo = () => {
    return [    
        new FriendBonusEraBase(0, <FriendBonusEraModel>{
            "first": "1.00",
            "last": "1.18c",
            "published": "2025-11-06",
            "record": {
                "bonuses": [
                    {
                        "index": 0,
                        "text": "{% Total Damage",
                        "base": 100
                    },
                    {
                        "index": 1,
                        "text": "{% Class EXP gain",
                        "base": 30
                    },
                    {
                        "index": 2,
                        "text": "{% Skill Efficiency",
                        "base": 50
                    },
                    {
                        "index": 3,
                        "text": "{% Drop Rate",
                        "base": 25
                    },
                    {
                        "index": 4,
                        "text": "{% Skill EXP gain",
                        "base": 30
                    },
                    {
                        "index": 5,
                        "text": "{% more Coins",
                        "base": 40
                    }
                ],
                "curve": {
                    "cap": 1,
                    "floor": 0.2,
                    "scale": 1,
                    "level_cap": 12000,
                    "half": 3000
                },
                "offered": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                ],
                "offeredBy": undefined,
                "shares": [
                    {
                        "companion": 30,
                        "percent": 100,
                        "plus": false
                    }
                ]
            }
        }),
        new FriendBonusEraBase(1, <FriendBonusEraModel>{
            "first": "1.19",
            "last": "1.19b",
            "published": "2026-06-21",
            "record": {
                "bonuses": [
                    {
                        "index": 0,
                        "text": "{% Total Damage",
                        "base": 100
                    },
                    {
                        "index": 1,
                        "text": "{% Class EXP gain",
                        "base": 30
                    },
                    {
                        "index": 2,
                        "text": "{% Skill Efficiency",
                        "base": 50
                    },
                    {
                        "index": 3,
                        "text": "{% Drop Rate",
                        "base": 25
                    },
                    {
                        "index": 4,
                        "text": "{% Skill EXP gain",
                        "base": 30
                    },
                    {
                        "index": 5,
                        "text": "{% more Coins",
                        "base": 40
                    },
                    {
                        "index": 6,
                        "text": "{% Extra Kills",
                        "base": 10
                    }
                ],
                "curve": {
                    "cap": 1.5,
                    "floor": 0.25,
                    "scale": 1.5,
                    "level_cap": 30000,
                    "half": 12000
                },
                "offered": undefined,
                "offeredBy": "A_friendBons",
                "shares": [
                    {
                        "companion": 30,
                        "percent": 100,
                        "plus": false
                    }
                ]
            }
        }),
        new FriendBonusEraBase(2, <FriendBonusEraModel>{
            "first": "1.20",
            "last": "1.26",
            "published": "2026-08-25",
            "record": {
                "bonuses": [
                    {
                        "index": 0,
                        "text": "{% Total Damage",
                        "base": 100
                    },
                    {
                        "index": 1,
                        "text": "{% Class EXP gain",
                        "base": 30
                    },
                    {
                        "index": 2,
                        "text": "{% Skill Efficiency",
                        "base": 50
                    },
                    {
                        "index": 3,
                        "text": "{% Drop Rate",
                        "base": 25
                    },
                    {
                        "index": 4,
                        "text": "{% Skill EXP gain",
                        "base": 30
                    },
                    {
                        "index": 5,
                        "text": "{% more Coins",
                        "base": 40
                    },
                    {
                        "index": 6,
                        "text": "{% Extra Kills",
                        "base": 10
                    }
                ],
                "curve": {
                    "cap": 1.5,
                    "floor": 0.25,
                    "scale": 1.5,
                    "level_cap": 30000,
                    "half": 12000
                },
                "offered": undefined,
                "offeredBy": "A_friendBons",
                "shares": [
                    {
                        "companion": 30,
                        "percent": 100,
                        "plus": false
                    },
                    {
                        "companion": 44,
                        "percent": 25,
                        "plus": true
                    }
                ]
            }
        })    
]
}
