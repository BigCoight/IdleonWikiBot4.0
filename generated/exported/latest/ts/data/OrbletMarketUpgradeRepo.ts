import { GameText } from '../model/gameText';
import { OrbletMarketUpgradeModel } from '../model/orbletMarketUpgradeModel';

export class OrbletMarketUpgradeBase { constructor(public index: number, public data: OrbletMarketUpgradeModel) { } }



export const initOrbletMarketUpgradeRepo = () => {
    return [    
        new OrbletMarketUpgradeBase(0, <OrbletMarketUpgradeModel>{
            "name": new GameText("EMULSION"),
            "baseCost": 2,
            "costScaling": 50,
            "maxLevel": 5,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("{%_chance_to_get_1M_statues_worth_of_Statue_EXP_when_a_Zenith_Cluster_is_formed!")
        }),
        new OrbletMarketUpgradeBase(1, <OrbletMarketUpgradeModel>{
            "name": new GameText("HYDRATION"),
            "baseCost": 3,
            "costScaling": 1.08,
            "maxLevel": 200,
            "bonusPerLevel": 5,
            "filler": 1,
            "description": new GameText("+{%_Resource_Collection_for_all_Outposts")
        }),
        new OrbletMarketUpgradeBase(2, <OrbletMarketUpgradeModel>{
            "name": new GameText("TALENTED"),
            "baseCost": 5,
            "costScaling": 1.12,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("+{_Talent_Points_for_Royal_Guardians")
        }),
        new OrbletMarketUpgradeBase(3, <OrbletMarketUpgradeModel>{
            "name": new GameText("FULL_CLEAR"),
            "baseCost": 10,
            "costScaling": 1.25,
            "maxLevel": 50,
            "bonusPerLevel": 1,
            "filler": 4,
            "description": new GameText("+{%_extra_kills_for_Clearing_Mobs_in_order_to_build_new_outposts!")
        }),
        new OrbletMarketUpgradeBase(4, <OrbletMarketUpgradeModel>{
            "name": new GameText("GLORIFICATION"),
            "baseCost": 25,
            "costScaling": 1.25,
            "maxLevel": 50,
            "bonusPerLevel": 4,
            "filler": 1,
            "description": new GameText("$")
        }),
        new OrbletMarketUpgradeBase(5, <OrbletMarketUpgradeModel>{
            "name": new GameText("INTERVENE"),
            "baseCost": 20,
            "costScaling": 1.125,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("}x_higher_chance_for_Regal_Intervention_to_trigger!")
        }),
        new OrbletMarketUpgradeBase(6, <OrbletMarketUpgradeModel>{
            "name": new GameText("STRONK_RANK"),
            "baseCost": 50,
            "costScaling": 1.2,
            "maxLevel": 50,
            "bonusPerLevel": 5,
            "filler": 1,
            "description": new GameText("All_kingdom_units_generate_Rank_EXP_+{%_faster")
        }),
        new OrbletMarketUpgradeBase(7, <OrbletMarketUpgradeModel>{
            "name": new GameText("BARGAIN"),
            "baseCost": 100,
            "costScaling": 1.5,
            "maxLevel": 25,
            "bonusPerLevel": 10,
            "filler": 1,
            "description": new GameText("All_Masterclass_upgrades_cost_+{%_less_than_before")
        }),
        new OrbletMarketUpgradeBase(8, <OrbletMarketUpgradeModel>{
            "name": new GameText("LONG_RANGE"),
            "baseCost": 200,
            "costScaling": 1.105,
            "maxLevel": 20,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("All_Outposts_get_+{px_longer_connection_range")
        }),
        new OrbletMarketUpgradeBase(9, <OrbletMarketUpgradeModel>{
            "name": new GameText("PARCHMORE"),
            "baseCost": 500,
            "costScaling": 1.15,
            "maxLevel": 100,
            "bonusPerLevel": 1,
            "filler": 1,
            "description": new GameText("+{%_Parchment_of_Enchantment_Drop_Rate_from_Verminous_Rats")
        })    
]
}
