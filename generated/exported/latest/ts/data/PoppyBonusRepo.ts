import { GameText } from '../model/gameText';
import { PoppyBonusModel } from '../model/poppyBonusModel';

export class PoppyBonusBase { constructor(public index: number, public data: PoppyBonusModel) { } }



export const initPoppyBonusRepo = () => {
    return [    
        new PoppyBonusBase(0, <PoppyBonusModel>{
            "index": 0,
            "bonus": new GameText("+{%_Fish_Efficiency")
        }),
        new PoppyBonusBase(1, <PoppyBonusModel>{
            "index": 1,
            "bonus": new GameText("+{_Defence")
        }),
        new PoppyBonusBase(2, <PoppyBonusModel>{
            "index": 2,
            "bonus": new GameText("+{%_Fishing_XP")
        }),
        new PoppyBonusBase(3, <PoppyBonusModel>{
            "index": 3,
            "bonus": new GameText("+{%_Accuracy")
        }),
        new PoppyBonusBase(4, <PoppyBonusModel>{
            "index": 4,
            "bonus": new GameText("+{%_Total_DMG")
        }),
        new PoppyBonusBase(5, <PoppyBonusModel>{
            "index": 5,
            "bonus": new GameText("+{%_AFK_Gains")
        }),
        new PoppyBonusBase(6, <PoppyBonusModel>{
            "index": 6,
            "bonus": new GameText("+{%_Cash")
        })    
]
}
