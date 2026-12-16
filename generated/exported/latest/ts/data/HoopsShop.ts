import { GameText } from '../model/gameText';
import { HoopsShopRowModel } from '../model/hoopsShopRowModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class HoopsShopRowBase { constructor(public index: number, public data: HoopsShopRowModel) { } }



export const initHoopsShop = () => {
    return [    
        new HoopsShopRowBase(0, <HoopsShopRowModel>{
            "minigame": "Hoops",
            "index": 0,
            "text": new GameText("+{%_Damage_to_Monsters"),
            "levelSlot": 419,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "HoopsUpgCost",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new HoopsShopRowBase(1, <HoopsShopRowModel>{
            "minigame": "Hoops",
            "index": 1,
            "text": new GameText("+{%_Coins_dropped_by_monsters"),
            "levelSlot": 420,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "HoopsUpgCost",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new HoopsShopRowBase(2, <HoopsShopRowModel>{
            "minigame": "Hoops",
            "index": 2,
            "text": new GameText("+{%_Class_EXP_when_killing_monsters"),
            "levelSlot": 421,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "HoopsUpgCost",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new HoopsShopRowBase(3, <HoopsShopRowModel>{
            "minigame": "Hoops",
            "index": 3,
            "text": new GameText("+{%_Efficiency_for_all_Skills,_like_Mining_and_Choppin!"),
            "levelSlot": 422,
            "cost": {
                "fact": "minigame_cost_rules",
                "rule": "HoopsUpgCost",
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
