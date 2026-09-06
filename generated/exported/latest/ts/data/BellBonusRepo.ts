import { BellBonusModel } from '../model/bellBonusModel';
import { GameText } from '../model/gameText';

export class BellBonusBase { constructor(public index: number, public data: BellBonusModel) { } }



export const initBellBonusRepo = () => {
    return [    
        new BellBonusBase(0, <BellBonusModel>{
            "index": 0,
            "description": new GameText("+{%_BUCKET|FILL_RATE"),
            "value": 10
        }),
        new BellBonusBase(1, <BellBonusModel>{
            "index": 1,
            "description": new GameText("+{%_ALL|VILLAGER_EXP"),
            "value": 0.5
        }),
        new BellBonusBase(2, <BellBonusModel>{
            "index": 2,
            "description": new GameText("+{%_HARP|NOTE_GAINS"),
            "value": 10
        }),
        new BellBonusBase(3, <BellBonusModel>{
            "index": 3,
            "description": new GameText("+{%_DAILY|LAMP_WISHES"),
            "value": 0.3
        }),
        new BellBonusBase(4, <BellBonusModel>{
            "index": 4,
            "description": new GameText("+{%_EXTRA|RUPIE_CHANCE"),
            "value": 0.5
        }),
        new BellBonusBase(5, <BellBonusModel>{
            "index": 5,
            "description": new GameText("+{%_DOUBLE|TORCH_CHANCE"),
            "value": 2
        }),
        new BellBonusBase(6, <BellBonusModel>{
            "index": 6,
            "description": new GameText("+{%_COINS|FROM_FOUNTAIN"),
            "value": 0.2
        })    
]
}
