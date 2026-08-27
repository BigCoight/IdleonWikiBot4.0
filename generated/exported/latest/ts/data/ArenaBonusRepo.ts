import { ArenaBonusModel } from '../model/arenaBonusModel';

export class ArenaBonusBase { constructor(public index: number, public data: ArenaBonusModel) { } }



export const initArenaBonusRepo = () => {
    return [    
        new ArenaBonusBase(0, <ArenaBonusModel>{
            "rank": 0,
            "description": "UNLOCKS 3RD MOB BATTLE SLOT"
        }),
        new ArenaBonusBase(1, <ArenaBonusModel>{
            "rank": 1,
            "description": "+25% LIBRARY VIP MEMBERSHIP"
        }),
        new ArenaBonusBase(2, <ArenaBonusModel>{
            "rank": 2,
            "description": "1.20X TOTAL DAMAGE"
        }),
        new ArenaBonusBase(3, <ArenaBonusModel>{
            "rank": 3,
            "description": "NEW POST OFFICE UPGRADE CRATE"
        }),
        new ArenaBonusBase(4, <ArenaBonusModel>{
            "rank": 4,
            "description": "UNLOCKS 4TH MOB BATTLE SLOT"
        }),
        new ArenaBonusBase(5, <ArenaBonusModel>{
            "rank": 5,
            "description": "1.5X MONSTER CASH"
        }),
        new ArenaBonusBase(6, <ArenaBonusModel>{
            "rank": 6,
            "description": "NEW POST OFFICE UPGRADE CRATE"
        }),
        new ArenaBonusBase(7, <ArenaBonusModel>{
            "rank": 7,
            "description": "-50% KITCHEN UPGRADE COSTS"
        }),
        new ArenaBonusBase(8, <ArenaBonusModel>{
            "rank": 8,
            "description": "UNLOCKS 5TH MOB BATTLE SLOT"
        }),
        new ArenaBonusBase(9, <ArenaBonusModel>{
            "rank": 9,
            "description": "NEW POST OFFICE UPGRADE CRATE"
        }),
        new ArenaBonusBase(10, <ArenaBonusModel>{
            "rank": 10,
            "description": "+60% LIBRARY VIP MEMBERSHIP"
        }),
        new ArenaBonusBase(11, <ArenaBonusModel>{
            "rank": 11,
            "description": "CAN EQUIP 3rd LARGE BUBBLE"
        }),
        new ArenaBonusBase(12, <ArenaBonusModel>{
            "rank": 12,
            "description": "UNLOCKS 6TH MOB BATTLE SLOT"
        }),
        new ArenaBonusBase(13, <ArenaBonusModel>{
            "rank": 13,
            "description": "+20% LINE WIDTH FOR ALL PLAYERS"
        }),
        new ArenaBonusBase(14, <ArenaBonusModel>{
            "rank": 14,
            "description": "2X MONSTER CASH"
        }),
        new ArenaBonusBase(15, <ArenaBonusModel>{
            "rank": 15,
            "description": "1.40X TOTAL DAMAGE"
        })    
]
}
