import { BreedingArenaBonusModel } from '../model/breedingArenaBonusModel';
import { GameText } from '../model/gameText';

export class BreedingArenaBonusBase { constructor(public index: number, public data: BreedingArenaBonusModel) { } }



export const initBreedingArenaBonusRepo = () => {
    return [    
        new BreedingArenaBonusBase(0, <BreedingArenaBonusModel>{
            "rank": 0,
            "description": new GameText("UNLOCKS_3RD_MOB|BATTLE_SLOT")
        }),
        new BreedingArenaBonusBase(1, <BreedingArenaBonusModel>{
            "rank": 1,
            "description": new GameText("+25%_LIBRARY|VIP_MEMBERSHIP")
        }),
        new BreedingArenaBonusBase(2, <BreedingArenaBonusModel>{
            "rank": 2,
            "description": new GameText("1.20X_TOTAL|DAMAGE")
        }),
        new BreedingArenaBonusBase(3, <BreedingArenaBonusModel>{
            "rank": 3,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new BreedingArenaBonusBase(4, <BreedingArenaBonusModel>{
            "rank": 4,
            "description": new GameText("UNLOCKS_4TH_MOB|BATTLE_SLOT")
        }),
        new BreedingArenaBonusBase(5, <BreedingArenaBonusModel>{
            "rank": 5,
            "description": new GameText("1.5X_MONSTER|CASH")
        }),
        new BreedingArenaBonusBase(6, <BreedingArenaBonusModel>{
            "rank": 6,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new BreedingArenaBonusBase(7, <BreedingArenaBonusModel>{
            "rank": 7,
            "description": new GameText("-50%_KITCHEN|UPGRADE_COSTS")
        }),
        new BreedingArenaBonusBase(8, <BreedingArenaBonusModel>{
            "rank": 8,
            "description": new GameText("UNLOCKS_5TH_MOB|BATTLE_SLOT")
        }),
        new BreedingArenaBonusBase(9, <BreedingArenaBonusModel>{
            "rank": 9,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE")
        }),
        new BreedingArenaBonusBase(10, <BreedingArenaBonusModel>{
            "rank": 10,
            "description": new GameText("+60%_LIBRARY|VIP_MEMBERSHIP")
        }),
        new BreedingArenaBonusBase(11, <BreedingArenaBonusModel>{
            "rank": 11,
            "description": new GameText("CAN_EQUIP_3rd|LARGE_BUBBLE")
        }),
        new BreedingArenaBonusBase(12, <BreedingArenaBonusModel>{
            "rank": 12,
            "description": new GameText("UNLOCKS_6TH_MOB|BATTLE_SLOT")
        }),
        new BreedingArenaBonusBase(13, <BreedingArenaBonusModel>{
            "rank": 13,
            "description": new GameText("+20%_LINE_WIDTH|FOR_ALL_PLAYERS")
        }),
        new BreedingArenaBonusBase(14, <BreedingArenaBonusModel>{
            "rank": 14,
            "description": new GameText("2X_MONSTER_CASH")
        }),
        new BreedingArenaBonusBase(15, <BreedingArenaBonusModel>{
            "rank": 15,
            "description": new GameText("1.40X_TOTAL|DAMAGE")
        })    
]
}
