import { GameText } from '../model/gameText';
import { OrionBonusModel } from '../model/orionBonusModel';

export class OrionBonusBase { constructor(public index: number, public data: OrionBonusModel) { } }



export const initOrionBonusRepo = () => {
    return [    
        new OrionBonusBase(0, <OrionBonusModel>{
            "index": 0,
            "bonus": new GameText("+{%_Class_XP")
        }),
        new OrionBonusBase(1, <OrionBonusModel>{
            "index": 1,
            "bonus": new GameText("+{_Base_DMG")
        }),
        new OrionBonusBase(2, <OrionBonusModel>{
            "index": 2,
            "bonus": new GameText("+{%_Total_DMG")
        }),
        new OrionBonusBase(3, <OrionBonusModel>{
            "index": 3,
            "bonus": new GameText("+{%_Skill_XP")
        }),
        new OrionBonusBase(4, <OrionBonusModel>{
            "index": 4,
            "bonus": new GameText("+{%_Drop_Rate")
        }),
        new OrionBonusBase(5, <OrionBonusModel>{
            "index": 5,
            "bonus": new GameText("+{_All_Stat")
        })    
]
}
