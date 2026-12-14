import { GameText } from '../model/gameText';
import { GamingUpgradeModel } from '../model/gamingUpgradeModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class GamingUpgradeBase { constructor(public index: number, public data: GamingUpgradeModel) { } }



export const initGamingUpgradeRepo = () => {
    return [    
        new GamingUpgradeBase(0, <GamingUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "(1 + 4 * L) * pow(1.065, L)"
            },
            "name": new GameText("Sprout_Value"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Sprouts_give_{_when_collected._This_is_known_as_their_'base_value'.")
        }),
        new GamingUpgradeBase(1, <GamingUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "5000 * (1 + 99 * 0) / ((1 + 2 * L / 100) * (1 + 0 / 100) * (1 + 0 / 100) * (1 + (0 + 0) / 100) * (1 + (3 + 0 / 100) * 0))"
            },
            "name": new GameText("Sprout_Speed"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Sprouts_grow_back_every_{_on_average._This_time_is_also_1_growth_cycle.")
        }),
        new GamingUpgradeBase(2, <GamingUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "jsround(min(24, 3 + L + 0))"
            },
            "name": new GameText("Sprout_Capacity"),
            "unreadColumn1": 1,
            "unreadColumn2": 1,
            "unreadColumn3": 1,
            "unreadColumn4": 1,
            "desc": new GameText("Your_garden_can_hold_up_to_{_sprouts._Current_storage_shown_in_top_left.")
        })    
]
}
