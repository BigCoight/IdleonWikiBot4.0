import { FriendBonusOfferModel } from '../model/friendBonusOfferModel';

export class FriendBonusOfferBase { constructor(public index: number, public data: FriendBonusOfferModel) { } }



export const initFriendBonusOfferRepo = () => {
    return [    
        new FriendBonusOfferBase(0, <FriendBonusOfferModel>{
            "index": 0,
            "name": "Total Damage",
            "text": "{% Total Damage",
            "base": 100,
            "most": 132.14285714285714,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "100 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(1, <FriendBonusOfferModel>{
            "index": 1,
            "name": "Class EXP gain",
            "text": "{% Class EXP gain",
            "base": 30,
            "most": 39.64285714285714,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "30 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(2, <FriendBonusOfferModel>{
            "index": 2,
            "name": "Skill Efficiency",
            "text": "{% Skill Efficiency",
            "base": 50,
            "most": 66.07142857142857,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "50 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(3, <FriendBonusOfferModel>{
            "index": 3,
            "name": "Drop Rate",
            "text": "{% Drop Rate",
            "base": 25,
            "most": 33.035714285714285,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "25 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(4, <FriendBonusOfferModel>{
            "index": 4,
            "name": "Skill EXP gain",
            "text": "{% Skill EXP gain",
            "base": 30,
            "most": 39.64285714285714,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "30 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(5, <FriendBonusOfferModel>{
            "index": 5,
            "name": "more Coins",
            "text": "{% more Coins",
            "base": 40,
            "most": 52.857142857142854,
            "published": "2025-11-06",
            "first": "1.00",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": true,
            "lastListed": undefined,
            "unlistedSince": undefined,
            "formula": "40 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        }),
        new FriendBonusOfferBase(6, <FriendBonusOfferModel>{
            "index": 6,
            "name": "Extra Kills",
            "text": "{% Extra Kills",
            "base": 10,
            "most": 13.214285714285714,
            "published": "2026-06-21",
            "first": "1.19",
            "until": undefined,
            "untilBuild": undefined,
            "server": true,
            "serverRead": "2026-12-14",
            "inServerList": false,
            "lastListed": "2026-09-28",
            "unlistedSince": "2026-10-14",
            "formula": "10 * min(1.5, 0.25 + 1.5 * min(30000, max(0, L)) / (min(30000, max(0, L)) + 12000))"
        })    
]
}
