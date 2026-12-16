import { DartsShopRowModel } from '../model/dartsShopRowModel';
import { GameText } from '../model/gameText';
import { RulePriceModel } from '../model/rulePriceModel';

export class DartsShopRowBase { constructor(public index: number, public data: DartsShopRowModel) { } }



export const initDartsShop = () => {
    return [    
        new DartsShopRowBase(0, <DartsShopRowModel>{
            "minigame": "Darts",
            "index": 0,
            "text": new GameText("+{%_Extra_Damage_against_Monsters!"),
            "levelSlot": 435,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "DartsUpgCost",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new DartsShopRowBase(1, <DartsShopRowModel>{
            "minigame": "Darts",
            "index": 1,
            "text": new GameText("+{_Talent_PTS_for_the_first_page!"),
            "levelSlot": 436,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "DartsUpgCost",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new DartsShopRowBase(2, <DartsShopRowModel>{
            "minigame": "Darts",
            "index": 2,
            "text": new GameText("All_Vault_upgrades_are_}x_Cheaper!"),
            "levelSlot": 437,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "DartsUpgCost",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new DartsShopRowBase(3, <DartsShopRowModel>{
            "minigame": "Darts",
            "index": 3,
            "text": new GameText("+{%_Movement_Speed,_so_you_can_run_faster!"),
            "levelSlot": 438,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "DartsUpgCost",
                "arguments": [
                    3,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        })    
]
}
