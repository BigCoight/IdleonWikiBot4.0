import { GameText } from '../model/gameText';
import { GamingUpgradeModel } from '../model/gamingUpgradeModel';

export class GamingUpgradeBase { constructor(public index: number, public data: GamingUpgradeModel) { } }



export const initGamingUpgradeRepo = () => {
    return [    
        new GamingUpgradeBase(0, <GamingUpgradeModel>{
            "name": new GameText("Sprout_Value"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Sprouts_give_{_when_collected._This_is_known_as_their_'base_value'.")
        }),
        new GamingUpgradeBase(1, <GamingUpgradeModel>{
            "name": new GameText("Sprout_Speed"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Sprouts_grow_back_every_{_on_average._This_time_is_also_1_growth_cycle.")
        }),
        new GamingUpgradeBase(2, <GamingUpgradeModel>{
            "name": new GameText("Sprout_Capacity"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Your_garden_can_hold_up_to_{_sprouts._Current_storage_shown_in_top_left.")
        })    
]
}
