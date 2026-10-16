import { BreedingArenaBonusModel } from '../model/breedingArenaBonusModel';
import { GameText } from '../model/gameText';

export class BreedingArenaBonusBase { constructor(public index: number, public data: BreedingArenaBonusModel) { } }



export const initBreedingArenaBonusRepo = () => {
    return [    
        new BreedingArenaBonusBase(0, <BreedingArenaBonusModel>{
            "rank": 0,
            "description": new GameText("UNLOCKS_3RD_MOB|BATTLE_SLOT"),
            "round": 2
        }),
        new BreedingArenaBonusBase(1, <BreedingArenaBonusModel>{
            "rank": 1,
            "description": new GameText("+25%_LIBRARY|VIP_MEMBERSHIP"),
            "round": 5
        }),
        new BreedingArenaBonusBase(2, <BreedingArenaBonusModel>{
            "rank": 2,
            "description": new GameText("1.20X_TOTAL|DAMAGE"),
            "round": 8
        }),
        new BreedingArenaBonusBase(3, <BreedingArenaBonusModel>{
            "rank": 3,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE"),
            "round": 12
        }),
        new BreedingArenaBonusBase(4, <BreedingArenaBonusModel>{
            "rank": 4,
            "description": new GameText("UNLOCKS_4TH_MOB|BATTLE_SLOT"),
            "round": 15
        }),
        new BreedingArenaBonusBase(5, <BreedingArenaBonusModel>{
            "rank": 5,
            "description": new GameText("1.5X_MONSTER|CASH"),
            "round": 20
        }),
        new BreedingArenaBonusBase(6, <BreedingArenaBonusModel>{
            "rank": 6,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE"),
            "round": 25
        }),
        new BreedingArenaBonusBase(7, <BreedingArenaBonusModel>{
            "rank": 7,
            "description": new GameText("-50%_KITCHEN|UPGRADE_COSTS"),
            "round": 35
        }),
        new BreedingArenaBonusBase(8, <BreedingArenaBonusModel>{
            "rank": 8,
            "description": new GameText("UNLOCKS_5TH_MOB|BATTLE_SLOT"),
            "round": 50
        }),
        new BreedingArenaBonusBase(9, <BreedingArenaBonusModel>{
            "rank": 9,
            "description": new GameText("NEW_POST_OFFICE|UPGRADE_CRATE"),
            "round": 65
        }),
        new BreedingArenaBonusBase(10, <BreedingArenaBonusModel>{
            "rank": 10,
            "description": new GameText("+60%_LIBRARY|VIP_MEMBERSHIP"),
            "round": 80
        }),
        new BreedingArenaBonusBase(11, <BreedingArenaBonusModel>{
            "rank": 11,
            "description": new GameText("CAN_EQUIP_3rd|LARGE_BUBBLE"),
            "round": 100
        }),
        new BreedingArenaBonusBase(12, <BreedingArenaBonusModel>{
            "rank": 12,
            "description": new GameText("UNLOCKS_6TH_MOB|BATTLE_SLOT"),
            "round": 125
        }),
        new BreedingArenaBonusBase(13, <BreedingArenaBonusModel>{
            "rank": 13,
            "description": new GameText("+20%_LINE_WIDTH|FOR_ALL_PLAYERS"),
            "round": 150
        }),
        new BreedingArenaBonusBase(14, <BreedingArenaBonusModel>{
            "rank": 14,
            "description": new GameText("2X_MONSTER_CASH"),
            "round": 175
        }),
        new BreedingArenaBonusBase(15, <BreedingArenaBonusModel>{
            "rank": 15,
            "description": new GameText("1.40X_TOTAL|DAMAGE"),
            "round": 200
        }),
        new BreedingArenaBonusBase(16, <BreedingArenaBonusModel>{
            "rank": 16,
            "description": new GameText("1.25X_GREY_DNA|FROM_TRASHING"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(17, <BreedingArenaBonusModel>{
            "rank": 17,
            "description": new GameText("5X_ORION|FEATHER_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(18, <BreedingArenaBonusModel>{
            "rank": 18,
            "description": new GameText("+25%_RESEARCH|EXP_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(19, <BreedingArenaBonusModel>{
            "rank": 19,
            "description": new GameText("1.30X_TOTAL|SPELUNKING_POW"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(20, <BreedingArenaBonusModel>{
            "rank": 20,
            "description": new GameText("+10%_HOURLY|LUMI_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(21, <BreedingArenaBonusModel>{
            "rank": 21,
            "description": new GameText("10X_COOKING|SPEED"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(22, <BreedingArenaBonusModel>{
            "rank": 22,
            "description": new GameText("1.25X_GREY_DNA|FROM_TRASHING"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(23, <BreedingArenaBonusModel>{
            "rank": 23,
            "description": new GameText("4X_POPPY|FISH_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(24, <BreedingArenaBonusModel>{
            "rank": 24,
            "description": new GameText("1.50X_TOTAL|SPELUNKING_POW"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(25, <BreedingArenaBonusModel>{
            "rank": 25,
            "description": new GameText("35%_RESEARCH|EXP_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(26, <BreedingArenaBonusModel>{
            "rank": 26,
            "description": new GameText("3X_BUBBA|MEAT_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(27, <BreedingArenaBonusModel>{
            "rank": 27,
            "description": new GameText("1.25X_GREY_DNA|FROM_TRASHING"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(28, <BreedingArenaBonusModel>{
            "rank": 28,
            "description": new GameText("20X_COOKING|SPEED"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(29, <BreedingArenaBonusModel>{
            "rank": 29,
            "description": new GameText("1.25X_GREY_DNA|FROM_TRASHING"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(30, <BreedingArenaBonusModel>{
            "rank": 30,
            "description": new GameText("+25%_HOURLY|LUMI_GAINS"),
            "round": undefined
        }),
        new BreedingArenaBonusBase(31, <BreedingArenaBonusModel>{
            "rank": 31,
            "description": new GameText("1.20X_CLASS_EXP"),
            "round": undefined
        })    
]
}
