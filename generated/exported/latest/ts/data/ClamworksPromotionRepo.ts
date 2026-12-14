import { ClamworksPromotionModel } from '../model/clamworksPromotionModel';
import { GameText } from '../model/gameText';

export class ClamworksPromotionBase { constructor(public index: number, public data: ClamworksPromotionModel) { } }



export const initClamworksPromotionRepo = () => {
    return [    
        new ClamworksPromotionBase(0, <ClamworksPromotionModel>{
            "index": 0,
            "promotion": 1,
            "bonus": new GameText("+1_Grade_for_2_Gallery_Slots")
        }),
        new ClamworksPromotionBase(1, <ClamworksPromotionModel>{
            "index": 1,
            "promotion": 2,
            "bonus": new GameText("+1_Legend_Talent_PTS")
        }),
        new ClamworksPromotionBase(2, <ClamworksPromotionModel>{
            "index": 2,
            "promotion": 3,
            "bonus": new GameText("+10_LV/day_for_Kattlekruk_bubbles")
        }),
        new ClamworksPromotionBase(3, <ClamworksPromotionModel>{
            "index": 3,
            "promotion": 4,
            "bonus": new GameText("+5%_Meritocracy_Multi_bonus")
        }),
        new ClamworksPromotionBase(4, <ClamworksPromotionModel>{
            "index": 4,
            "promotion": 5,
            "bonus": new GameText("+1_Legend_Talent_PTS")
        }),
        new ClamworksPromotionBase(5, <ClamworksPromotionModel>{
            "index": 5,
            "promotion": 6,
            "bonus": new GameText("+20%_extra_Daily_Coral")
        }),
        new ClamworksPromotionBase(6, <ClamworksPromotionModel>{
            "index": 6,
            "promotion": 7,
            "bonus": new GameText("+15_LV/day_from_Brain_Coral")
        }),
        new ClamworksPromotionBase(7, <ClamworksPromotionModel>{
            "index": 7,
            "promotion": 8,
            "bonus": new GameText("+3%_Gallery_Bonus_Multi")
        }),
        new ClamworksPromotionBase(8, <ClamworksPromotionModel>{
            "index": 8,
            "promotion": 9,
            "bonus": new GameText("+25%_Lumi_Gains_Rate")
        }),
        new ClamworksPromotionBase(9, <ClamworksPromotionModel>{
            "index": 9,
            "promotion": 10,
            "bonus": new GameText("1.25x_Research_EXP_gain")
        }),
        new ClamworksPromotionBase(10, <ClamworksPromotionModel>{
            "index": 10,
            "promotion": 11,
            "bonus": new GameText("10x_Cooking_Speed")
        }),
        new ClamworksPromotionBase(11, <ClamworksPromotionModel>{
            "index": 11,
            "promotion": 12,
            "bonus": new GameText("2x_Spelunking_POW")
        })    
]
}
