import { GameText } from '../model/gameText';
import { MinigameUpgradeModel } from '../model/minigameUpgradeModel';

export class MinigameUpgradeBase { constructor(public index: number, public data: MinigameUpgradeModel) { } }



export const initDartsUpgradeRepo = () => {
    return [    
        new MinigameUpgradeBase(0, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 0,
            "text": new GameText("+{%_Extra_Damage_against_Monsters!"),
            "levelSlot": 435
        }),
        new MinigameUpgradeBase(1, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 1,
            "text": new GameText("+{_Talent_PTS_for_the_first_page!"),
            "levelSlot": 436
        }),
        new MinigameUpgradeBase(2, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 2,
            "text": new GameText("All_Vault_upgrades_are_}x_Cheaper!"),
            "levelSlot": 437
        }),
        new MinigameUpgradeBase(3, <MinigameUpgradeModel>{
            "minigame": "Darts",
            "index": 3,
            "text": new GameText("+{%_Movement_Speed,_so_you_can_run_faster!"),
            "levelSlot": 438
        })    
]
}
