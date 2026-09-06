import { ArenaBonusModel } from '../model/arenaBonusModel';
import { GameText } from '../model/gameText';

export class ArenaBonusBase { constructor(public index: number, public data: ArenaBonusModel) { } }



export const initArenaBonusRepo = () => {
    return [    
        new ArenaBonusBase(0, <ArenaBonusModel>{
            "rank": 0,
            "description": new GameText("UNLOCKS_3RD_MOB|BATTLE_SLOT")
        }),
        new ArenaBonusBase(1, <ArenaBonusModel>{
            "rank": 1,
            "description": new GameText("+25%_LIBRARY|VIP_MEMBERSHIP")
        }),
        new ArenaBonusBase(2, <ArenaBonusModel>{
            "rank": 2,
            "description": new GameText("1.20X_TOTAL|DAMAGE")
        }),
        new ArenaBonusBase(3, <ArenaBonusModel>{
            "rank": 3,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new ArenaBonusBase(4, <ArenaBonusModel>{
            "rank": 4,
            "description": new GameText("UNLOCKS_4TH_MOB|BATTLE_SLOT")
        }),
        new ArenaBonusBase(5, <ArenaBonusModel>{
            "rank": 5,
            "description": new GameText("1.5X_MONSTER|CASH")
        }),
        new ArenaBonusBase(6, <ArenaBonusModel>{
            "rank": 6,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new ArenaBonusBase(7, <ArenaBonusModel>{
            "rank": 7,
            "description": new GameText("-50%_KITCHEN|UPGRADE_COSTS")
        }),
        new ArenaBonusBase(8, <ArenaBonusModel>{
            "rank": 8,
            "description": new GameText("UNLOCKS_5TH_MOB|BATTLE_SLOT")
        }),
        new ArenaBonusBase(9, <ArenaBonusModel>{
            "rank": 9,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new ArenaBonusBase(10, <ArenaBonusModel>{
            "rank": 10,
            "description": new GameText("+60%_LIBRARY|VIP_MEMBERSHIP")
        }),
        new ArenaBonusBase(11, <ArenaBonusModel>{
            "rank": 11,
            "description": new GameText("CAN_EQUIP_3rd|LARGE_BUBBLE")
        }),
        new ArenaBonusBase(12, <ArenaBonusModel>{
            "rank": 12,
            "description": new GameText("UNLOCKS_6TH_MOB|BATTLE_SLOT")
        }),
        new ArenaBonusBase(13, <ArenaBonusModel>{
            "rank": 13,
            "description": new GameText("+20%_LINE_WIDTH|FOR_ALL_PLAYERS")
        }),
        new ArenaBonusBase(14, <ArenaBonusModel>{
            "rank": 14,
            "description": new GameText("2X_MONSTER_CASH")
        }),
        new ArenaBonusBase(15, <ArenaBonusModel>{
            "rank": 15,
            "description": new GameText("1.40X_TOTAL|DAMAGE")
        })    
]
}
