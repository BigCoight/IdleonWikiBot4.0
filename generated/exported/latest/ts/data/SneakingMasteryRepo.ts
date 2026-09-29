import { GameText } from '../model/gameText';
import { SneakingMasteryModel } from '../model/sneakingMasteryModel';

export class SneakingMasteryBase { constructor(public index: number, public data: SneakingMasteryModel) { } }



export const initSneakingMasteryRepo = () => {
    return [    
        new SneakingMasteryBase(0, <SneakingMasteryModel>{
            "rank": 1,
            "bonus": new GameText("Gemstone_Ninja_Knowledge_{_+30%_DROP_RATE")
        }),
        new SneakingMasteryBase(1, <SneakingMasteryModel>{
            "rank": 2,
            "bonus": new GameText("New_Gold_Charms_added_{_+10%_ALL_STAT")
        }),
        new SneakingMasteryBase(2, <SneakingMasteryModel>{
            "rank": 3,
            "bonus": new GameText("Bargain_Ninja_Knowledge_{_+5_All_Talent_LV")
        }),
        new SneakingMasteryBase(3, <SneakingMasteryModel>{
            "rank": 4,
            "bonus": new GameText("+30_Max_LV_for_Sneaking_Items_{_1.10#_DMG_MULTI")
        }),
        new SneakingMasteryBase(4, <SneakingMasteryModel>{
            "rank": 5,
            "bonus": new GameText("Centurion_Ninja_Knowledge_{_+10%_DAILY_CORAL")
        }),
        new SneakingMasteryBase(5, <SneakingMasteryModel>{
            "rank": 6,
            "bonus": new GameText("Haha_yea_there's_no_bonus_here_yet.")
        }),
        new SneakingMasteryBase(6, <SneakingMasteryModel>{
            "rank": 7,
            "bonus": new GameText("Haha_yea_there's_no_bonus_here_yet.")
        }),
        new SneakingMasteryBase(7, <SneakingMasteryModel>{
            "rank": 8,
            "bonus": new GameText("Haha_yea_there's_no_bonus_here_yet.")
        })    
]
}
