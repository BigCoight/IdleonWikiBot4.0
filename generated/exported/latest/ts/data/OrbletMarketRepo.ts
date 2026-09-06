import { GameText } from '../model/gameText';
import { OrbletMarketUpgradeModel } from '../model/orbletMarketUpgradeModel';

export class OrbletMarketUpgradeBase { constructor(public index: number, public data: OrbletMarketUpgradeModel) { } }



export const initOrbletMarketRepo = () => {
    return [    
        new OrbletMarketUpgradeBase(0, <OrbletMarketUpgradeModel>{
            "name": new GameText("EMULSION"),
            "x1": 2,
            "x2": 50,
            "x3": 5,
            "x4": 1,
            "x5": 1,
            "description": new GameText("{%_chance_to_get_1M_statues_worth_of_Statue_EXP_when_a_Zenith_Cluster_is_formed!")
        }),
        new OrbletMarketUpgradeBase(1, <OrbletMarketUpgradeModel>{
            "name": new GameText("HYDRATION"),
            "x1": 3,
            "x2": 1.08,
            "x3": 200,
            "x4": 5,
            "x5": 1,
            "description": new GameText("+{%_Resource_Collection_for_all_Outposts")
        }),
        new OrbletMarketUpgradeBase(2, <OrbletMarketUpgradeModel>{
            "name": new GameText("TALENTED"),
            "x1": 5,
            "x2": 1.12,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": new GameText("+{_Talent_Points_for_Royal_Guardians")
        }),
        new OrbletMarketUpgradeBase(3, <OrbletMarketUpgradeModel>{
            "name": new GameText("FULL_CLEAR"),
            "x1": 10,
            "x2": 1.25,
            "x3": 50,
            "x4": 1,
            "x5": 4,
            "description": new GameText("+{%_extra_kills_for_Clearing_Mobs_in_order_to_build_new_outposts!")
        }),
        new OrbletMarketUpgradeBase(4, <OrbletMarketUpgradeModel>{
            "name": new GameText("GLORIFICATION"),
            "x1": 25,
            "x2": 1.25,
            "x3": 50,
            "x4": 4,
            "x5": 1,
            "description": new GameText("$")
        }),
        new OrbletMarketUpgradeBase(5, <OrbletMarketUpgradeModel>{
            "name": new GameText("INTERVENE"),
            "x1": 20,
            "x2": 1.125,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": new GameText("}x_higher_chance_for_Regal_Intervention_to_trigger!")
        }),
        new OrbletMarketUpgradeBase(6, <OrbletMarketUpgradeModel>{
            "name": new GameText("STRONK_RANK"),
            "x1": 50,
            "x2": 1.2,
            "x3": 50,
            "x4": 5,
            "x5": 1,
            "description": new GameText("All_kingdom_units_generate_Rank_EXP_+{%_faster")
        }),
        new OrbletMarketUpgradeBase(7, <OrbletMarketUpgradeModel>{
            "name": new GameText("BARGAIN"),
            "x1": 100,
            "x2": 1.5,
            "x3": 25,
            "x4": 10,
            "x5": 1,
            "description": new GameText("All_Masterclass_upgrades_cost_+{%_less_than_before")
        }),
        new OrbletMarketUpgradeBase(8, <OrbletMarketUpgradeModel>{
            "name": new GameText("LONG_RANGE"),
            "x1": 200,
            "x2": 1.105,
            "x3": 20,
            "x4": 1,
            "x5": 1,
            "description": new GameText("All_Outposts_get_+{px_longer_connection_range")
        }),
        new OrbletMarketUpgradeBase(9, <OrbletMarketUpgradeModel>{
            "name": new GameText("PARCHMORE"),
            "x1": 500,
            "x2": 1.15,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": new GameText("+{%_Parchment_of_Enchantment_Drop_Rate_from_Verminous_Rats")
        })    
]
}
