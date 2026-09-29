import { GameText } from '../model/gameText';
import { TomeBonusModel } from '../model/tomeBonusModel';

export class TomeBonusBase { constructor(public index: number, public data: TomeBonusModel) { } }



export const initTomeBonusRepo = () => {
    return [    
        new TomeBonusBase(0, <TomeBonusModel>{
            "index": 0,
            "bonus": new GameText("+{%_DMG")
        }),
        new TomeBonusBase(1, <TomeBonusModel>{
            "index": 1,
            "bonus": new GameText("+{%_Skill_Eff")
        }),
        new TomeBonusBase(2, <TomeBonusModel>{
            "index": 2,
            "bonus": new GameText("+{%_Drop_Rate")
        }),
        new TomeBonusBase(3, <TomeBonusModel>{
            "index": 3,
            "bonus": new GameText("+{%_STR")
        }),
        new TomeBonusBase(4, <TomeBonusModel>{
            "index": 4,
            "bonus": new GameText("+{%_AGI")
        }),
        new TomeBonusBase(5, <TomeBonusModel>{
            "index": 5,
            "bonus": new GameText("+{%_WIS")
        })    
]
}
