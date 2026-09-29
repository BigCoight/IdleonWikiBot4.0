import { GameText } from '../model/gameText';
import { SailingCaptainBonusModel } from '../model/sailingCaptainBonusModel';

export class SailingCaptainBonusBase { constructor(public index: number, public data: SailingCaptainBonusModel) { } }



export const initSailingCaptainBonusRepo = () => {
    return [    
        new SailingCaptainBonusBase(0, <SailingCaptainBonusModel>{
            "min": 10,
            "max": 60,
            "filler": 0,
            "bonus": new GameText("+{%_Boat_Speed")
        }),
        new SailingCaptainBonusBase(1, <SailingCaptainBonusModel>{
            "min": 30,
            "max": 100,
            "filler": 0,
            "bonus": new GameText("+{%_Loot_Value")
        }),
        new SailingCaptainBonusBase(2, <SailingCaptainBonusModel>{
            "min": 30,
            "max": 100,
            "filler": 0,
            "bonus": new GameText("+{%_Cloud_Discover_Rate")
        }),
        new SailingCaptainBonusBase(3, <SailingCaptainBonusModel>{
            "min": 10,
            "max": 50,
            "filler": 0,
            "bonus": new GameText("+{%_Artifact_Find_Chance")
        }),
        new SailingCaptainBonusBase(4, <SailingCaptainBonusModel>{
            "min": 10,
            "max": 40,
            "filler": 0,
            "bonus": new GameText("+{%_Rare_Chest_Chance")
        })    
]
}
