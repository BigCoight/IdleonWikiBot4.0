import { CaptainBonusModel } from '../model/captainBonusModel';
import { GameText } from '../model/gameText';

export class CaptainBonusBase { constructor(public index: number, public data: CaptainBonusModel) { } }



export const initCaptainBonusRepo = () => {
    return [    
        new CaptainBonusBase(0, <CaptainBonusModel>{
            "min": 10,
            "max": 60,
            "filler": 0,
            "bonus": new GameText("+{%_Boat_Speed")
        }),
        new CaptainBonusBase(1, <CaptainBonusModel>{
            "min": 30,
            "max": 100,
            "filler": 0,
            "bonus": new GameText("+{%_Loot_Value")
        }),
        new CaptainBonusBase(2, <CaptainBonusModel>{
            "min": 30,
            "max": 100,
            "filler": 0,
            "bonus": new GameText("+{%_Cloud_Discover_Rate")
        }),
        new CaptainBonusBase(3, <CaptainBonusModel>{
            "min": 10,
            "max": 50,
            "filler": 0,
            "bonus": new GameText("+{%_Artifact_Find_Chance")
        }),
        new CaptainBonusBase(4, <CaptainBonusModel>{
            "min": 10,
            "max": 40,
            "filler": 0,
            "bonus": new GameText("+{%_Rare_Chest_Chance")
        })    
]
}
