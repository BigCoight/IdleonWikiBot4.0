import { GameText } from '../model/gameText';
import { MinigameUpgradeModel } from '../model/minigameUpgradeModel';

export class MinigameUpgradeBase { constructor(public index: number, public data: MinigameUpgradeModel) { } }



export const initHoopsUpgradeRepo = () => {
    return [    
        new MinigameUpgradeBase(0, <MinigameUpgradeModel>{
            "minigame": "Hoops",
            "index": 0,
            "text": new GameText("+{%_Damage_to_Monsters"),
            "levelSlot": 419
        }),
        new MinigameUpgradeBase(1, <MinigameUpgradeModel>{
            "minigame": "Hoops",
            "index": 1,
            "text": new GameText("+{%_Coins_dropped_by_monsters"),
            "levelSlot": 420
        }),
        new MinigameUpgradeBase(2, <MinigameUpgradeModel>{
            "minigame": "Hoops",
            "index": 2,
            "text": new GameText("+{%_Class_EXP_when_killing_monsters"),
            "levelSlot": 421
        }),
        new MinigameUpgradeBase(3, <MinigameUpgradeModel>{
            "minigame": "Hoops",
            "index": 3,
            "text": new GameText("+{%_Efficiency_for_all_Skills,_like_Mining_and_Choppin!"),
            "levelSlot": 422
        })    
]
}
