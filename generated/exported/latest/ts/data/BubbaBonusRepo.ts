import { BubbaBonusModel } from '../model/bubbaBonusModel';
import { GameText } from '../model/gameText';

export class BubbaBonusBase { constructor(public index: number, public data: BubbaBonusModel) { } }



export const initBubbaBonusRepo = () => {
    return [    
        new BubbaBonusBase(0, <BubbaBonusModel>{
            "index": 1,
            "bonus": new GameText("+{%_Build_Rate"),
            "bonusPerLevel": 10
        }),
        new BubbaBonusBase(1, <BubbaBonusModel>{
            "index": 2,
            "bonus": new GameText("+{%_Critter_Gain"),
            "bonusPerLevel": 5
        }),
        new BubbaBonusBase(2, <BubbaBonusModel>{
            "index": 3,
            "bonus": new GameText("+{%_Soul_Gain"),
            "bonusPerLevel": 5
        }),
        new BubbaBonusBase(3, <BubbaBonusModel>{
            "index": 4,
            "bonus": new GameText("+{%_Total_DMG"),
            "bonusPerLevel": 15
        }),
        new BubbaBonusBase(4, <BubbaBonusModel>{
            "index": 5,
            "bonus": new GameText("+{%_All_Kills"),
            "bonusPerLevel": 1
        }),
        new BubbaBonusBase(5, <BubbaBonusModel>{
            "index": 6,
            "bonus": new GameText("{%_XP_Multi"),
            "bonusPerLevel": 4
        }),
        new BubbaBonusBase(6, <BubbaBonusModel>{
            "index": 7,
            "bonus": new GameText("-{%_Atom_Cost"),
            "bonusPerLevel": 3
        })    
]
}
