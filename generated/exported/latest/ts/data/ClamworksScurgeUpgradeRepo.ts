import { ClamworksScurgeUpgradeModel } from '../model/clamworksScurgeUpgradeModel';
import { GameText } from '../model/gameText';

export class ClamworksScurgeUpgradeBase { constructor(public index: number, public data: ClamworksScurgeUpgradeModel) { } }



export const initClamworksScurgeUpgradeRepo = () => {
    return [    
        new ClamworksScurgeUpgradeBase(0, <ClamworksScurgeUpgradeModel>{
            "index": 0,
            "name": new GameText("RECKONING"),
            "description": new GameText("Active_clam_kills_give_+$_@__Scurge_EXP,_with_each_Scurge_Lv_earning_green_pearls!"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 0
        }),
        new ClamworksScurgeUpgradeBase(1, <ClamworksScurgeUpgradeModel>{
            "index": 1,
            "name": new GameText("PEARL_INFECTION"),
            "description": new GameText("Increases_the_value_of_all_pearls_found_by_}x"),
            "bonusPerLevel": 50,
            "cost": 1,
            "levelRequired": 5
        }),
        new ClamworksScurgeUpgradeBase(2, <ClamworksScurgeUpgradeModel>{
            "index": 2,
            "name": new GameText("SELF_AFFLICTION"),
            "description": new GameText("Reduce_your_DMG_by_$x,_and_get_}x_more_Scurge_EXP!_(Hold_down_to_reset)"),
            "bonusPerLevel": 200,
            "cost": 1,
            "levelRequired": 10
        }),
        new ClamworksScurgeUpgradeBase(3, <ClamworksScurgeUpgradeModel>{
            "index": 3,
            "name": new GameText("COST_DISSOLVING"),
            "description": new GameText("All_pearl_upgrades_are_$%_cheaper"),
            "bonusPerLevel": 25,
            "cost": 1,
            "levelRequired": 25
        }),
        new ClamworksScurgeUpgradeBase(4, <ClamworksScurgeUpgradeModel>{
            "index": 4,
            "name": new GameText("EVEN_BETTER"),
            "description": new GameText("Boost_Scurge_EXP_gain_by_}x"),
            "bonusPerLevel": 150,
            "cost": 1,
            "levelRequired": 50
        }),
        new ClamworksScurgeUpgradeBase(5, <ClamworksScurgeUpgradeModel>{
            "index": 5,
            "name": new GameText("CROSS_CULTING"),
            "description": new GameText("Each_Upgrade_LV_on_this_page_lowers_cost_of_the_pearl_upgrade_in_the_same_slot_by_}x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 100
        }),
        new ClamworksScurgeUpgradeBase(6, <ClamworksScurgeUpgradeModel>{
            "index": 6,
            "name": new GameText("GRAVESTART"),
            "description": new GameText("Start_with_$%_Scurge_EXP_instead_of_0%_every_time_you_level_up"),
            "bonusPerLevel": 1,
            "cost": 1,
            "levelRequired": 250
        }),
        new ClamworksScurgeUpgradeBase(7, <ClamworksScurgeUpgradeModel>{
            "index": 7,
            "name": new GameText("SWARMING"),
            "description": new GameText("Get_a_}x_Scurge_EXP_multi_for_each_real_player_in_the_map!_@_Total_Bonus:$x"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 500
        }),
        new ClamworksScurgeUpgradeBase(8, <ClamworksScurgeUpgradeModel>{
            "index": 8,
            "name": new GameText("TRUE_SCURGE"),
            "description": new GameText("Each_Scurge_LV_gives_a_}x_multiplier_to_Pearl_Value"),
            "bonusPerLevel": 10,
            "cost": 1,
            "levelRequired": 1000
        })    
]
}
