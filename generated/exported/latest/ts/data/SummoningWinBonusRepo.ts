import { GameText } from '../model/gameText';
import { SummoningWinBonusModel } from '../model/summoningWinBonusModel';

export class SummoningWinBonusBase { constructor(public index: number, public data: SummoningWinBonusModel) { } }



export const initSummoningWinBonusRepo = () => {
    return [    
        new SummoningWinBonusBase(0, <SummoningWinBonusModel>{
            "index": 0,
            "description": new GameText("<x_Total_DMG")
        }),
        new SummoningWinBonusBase(1, <SummoningWinBonusModel>{
            "index": 1,
            "description": new GameText("<x_Jade_Gain")
        }),
        new SummoningWinBonusBase(2, <SummoningWinBonusModel>{
            "index": 2,
            "description": new GameText("<x_Farming_SPD")
        }),
        new SummoningWinBonusBase(3, <SummoningWinBonusModel>{
            "index": 3,
            "description": new GameText("<x_Artifact_Find")
        }),
        new SummoningWinBonusBase(4, <SummoningWinBonusModel>{
            "index": 4,
            "description": new GameText("+{_Lab_Con_Range")
        }),
        new SummoningWinBonusBase(5, <SummoningWinBonusModel>{
            "index": 5,
            "description": new GameText("<x_All_Essence")
        }),
        new SummoningWinBonusBase(6, <SummoningWinBonusModel>{
            "index": 6,
            "description": new GameText("<x_Sneak_EXP")
        }),
        new SummoningWinBonusBase(7, <SummoningWinBonusModel>{
            "index": 7,
            "description": new GameText("<x_Sigil_SPD")
        }),
        new SummoningWinBonusBase(8, <SummoningWinBonusModel>{
            "index": 8,
            "description": new GameText("<x_Farming_EXP")
        }),
        new SummoningWinBonusBase(9, <SummoningWinBonusModel>{
            "index": 9,
            "description": new GameText("+{%_Drop_Rate")
        }),
        new SummoningWinBonusBase(10, <SummoningWinBonusModel>{
            "index": 10,
            "description": new GameText("<x_Crop_EVO")
        }),
        new SummoningWinBonusBase(11, <SummoningWinBonusModel>{
            "index": 11,
            "description": new GameText("+{%_AFK_Gains")
        }),
        new SummoningWinBonusBase(12, <SummoningWinBonusModel>{
            "index": 12,
            "description": new GameText("+{%_Skill_EXP")
        }),
        new SummoningWinBonusBase(13, <SummoningWinBonusModel>{
            "index": 13,
            "description": new GameText("<x_Construct_SPD")
        }),
        new SummoningWinBonusBase(14, <SummoningWinBonusModel>{
            "index": 14,
            "description": new GameText("<x_Skill_Effncy.")
        }),
        new SummoningWinBonusBase(15, <SummoningWinBonusModel>{
            "index": 15,
            "description": new GameText("<x_Cooking_SPD")
        }),
        new SummoningWinBonusBase(16, <SummoningWinBonusModel>{
            "index": 16,
            "description": new GameText("<x_Gaming_Bits")
        }),
        new SummoningWinBonusBase(17, <SummoningWinBonusModel>{
            "index": 17,
            "description": new GameText("<x_Shiny_EXP")
        }),
        new SummoningWinBonusBase(18, <SummoningWinBonusModel>{
            "index": 18,
            "description": new GameText("+{%_All_Stat")
        }),
        new SummoningWinBonusBase(19, <SummoningWinBonusModel>{
            "index": 19,
            "description": new GameText("+{_Library_Max")
        }),
        new SummoningWinBonusBase(20, <SummoningWinBonusModel>{
            "index": 20,
            "description": new GameText("+{_Stamp_LV/day")
        }),
        new SummoningWinBonusBase(21, <SummoningWinBonusModel>{
            "index": 21,
            "description": new GameText("+{%_Villager_EXP")
        }),
        new SummoningWinBonusBase(22, <SummoningWinBonusModel>{
            "index": 22,
            "description": new GameText("+{%_Ballot_Bonus")
        }),
        new SummoningWinBonusBase(23, <SummoningWinBonusModel>{
            "index": 23,
            "description": new GameText("+{%_Class_EXP")
        }),
        new SummoningWinBonusBase(24, <SummoningWinBonusModel>{
            "index": 24,
            "description": new GameText("+{_Equinox_Max_LV")
        }),
        new SummoningWinBonusBase(25, <SummoningWinBonusModel>{
            "index": 25,
            "description": new GameText("+{%_Monument_AFK")
        }),
        new SummoningWinBonusBase(26, <SummoningWinBonusModel>{
            "index": 26,
            "description": new GameText("<x_Meal_Bonuses")
        }),
        new SummoningWinBonusBase(27, <SummoningWinBonusModel>{
            "index": 27,
            "description": new GameText("<x_Spelunk_POW")
        }),
        new SummoningWinBonusBase(28, <SummoningWinBonusModel>{
            "index": 28,
            "description": new GameText("<x_Amber_Gain")
        }),
        new SummoningWinBonusBase(29, <SummoningWinBonusModel>{
            "index": 29,
            "description": new GameText("+{%_for_World_7")
        }),
        new SummoningWinBonusBase(30, <SummoningWinBonusModel>{
            "index": 30,
            "description": new GameText("+{%_for_World_7")
        }),
        new SummoningWinBonusBase(31, <SummoningWinBonusModel>{
            "index": 31,
            "description": new GameText("<x_Winner_Bonuses")
        })    
]
}
