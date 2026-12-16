import { ClamworksScurgeUpgradeRowModel } from '../model/clamworksScurgeUpgradeRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ClamworksScurgeUpgradeRowBase { constructor(public index: number, public data: ClamworksScurgeUpgradeRowModel) { } }



export const initClamworksScurgeUpgrade = () => {
    return [    
        new ClamworksScurgeUpgradeRowBase(0, <ClamworksScurgeUpgradeRowModel>{
            "index": 0,
            "name": new GameText("RECKONING"),
            "description": new GameText("Active_clam_kills_give_+$_@__Scurge_EXP,_with_each_Scurge_Lv_earning_green_pearls!"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 0,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(1, <ClamworksScurgeUpgradeRowModel>{
            "index": 1,
            "name": new GameText("PEARL_INFECTION"),
            "description": new GameText("Increases_the_value_of_all_pearls_found_by_}x"),
            "bonusPerLevel": 50,
            "cost": 1,
            "levelRequired": 5,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(2, <ClamworksScurgeUpgradeRowModel>{
            "index": 2,
            "name": new GameText("SELF_AFFLICTION"),
            "description": new GameText("Reduce_your_DMG_by_$x,_and_get_}x_more_Scurge_EXP!_(Hold_down_to_reset)"),
            "bonusPerLevel": 200,
            "cost": 1,
            "levelRequired": 10,
            "curve": {
                "kind": "power",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(3, <ClamworksScurgeUpgradeRowModel>{
            "index": 3,
            "name": new GameText("COST_DISSOLVING"),
            "description": new GameText("All_pearl_upgrades_are_$%_cheaper"),
            "bonusPerLevel": 25,
            "cost": 1,
            "levelRequired": 25,
            "curve": {
                "kind": "cheaper",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(4, <ClamworksScurgeUpgradeRowModel>{
            "index": 4,
            "name": new GameText("EVEN_BETTER"),
            "description": new GameText("Boost_Scurge_EXP_gain_by_}x"),
            "bonusPerLevel": 150,
            "cost": 1,
            "levelRequired": 50,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(5, <ClamworksScurgeUpgradeRowModel>{
            "index": 5,
            "name": new GameText("CROSS_CULTING"),
            "description": new GameText("Each_Upgrade_LV_on_this_page_lowers_cost_of_the_pearl_upgrade_in_the_same_slot_by_}x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 100,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(6, <ClamworksScurgeUpgradeRowModel>{
            "index": 6,
            "name": new GameText("GRAVESTART"),
            "description": new GameText("Start_with_$%_Scurge_EXP_instead_of_0%_every_time_you_level_up"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 250,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 75,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(7, <ClamworksScurgeUpgradeRowModel>{
            "index": 7,
            "name": new GameText("SWARMING"),
            "description": new GameText("Get_a_}x_Scurge_EXP_multi_for_each_real_player_in_the_map!_@_Total_Bonus:$x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 500,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        }),
        new ClamworksScurgeUpgradeRowBase(8, <ClamworksScurgeUpgradeRowModel>{
            "index": 8,
            "name": new GameText("TRUE_SCURGE"),
            "description": new GameText("Each_Scurge_LV_gives_a_}x_multiplier_to_Pearl_Value"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 1000,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        })    
]
}
