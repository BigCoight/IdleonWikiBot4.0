import { GameText } from '../model/gameText';
import { MinigameUpgradeModel } from '../model/minigameUpgradeModel';

export class MinigameUpgradeBase { constructor(public index: number, public data: MinigameUpgradeModel) { } }



export const initMinigameUpgradeFacts = () => {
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
        }),
        new MinigameUpgradeBase(4, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 0,
            "text": new GameText("+{%_Extra_Damage_against_Monsters!"),
            "levelSlot": 435
        }),
        new MinigameUpgradeBase(5, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 1,
            "text": new GameText("+{_Talent_PTS_for_the_first_page!"),
            "levelSlot": 436
        }),
        new MinigameUpgradeBase(6, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 2,
            "text": new GameText("All_Vault_upgrades_are_}x_Cheaper!"),
            "levelSlot": 437
        }),
        new MinigameUpgradeBase(7, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 3,
            "text": new GameText("+{%_Movement_Speed,_so_you_can_run_faster!"),
            "levelSlot": 438
        })    
]
}
