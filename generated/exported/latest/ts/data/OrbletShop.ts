import { GameText } from '../model/gameText';
import { OrbletShopRowModel } from '../model/orbletShopRowModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class OrbletShopRowBase { constructor(public index: number, public data: OrbletShopRowModel) { } }



export const initOrbletShop = () => {
    return [    
        new OrbletShopRowBase(0, <OrbletShopRowModel>{
            "index": 0,
            "position": 1,
            "name": new GameText("EMULSION"),
            "kind": "upgrade",
            "description": new GameText("{%_chance_to_get_1M_statues_worth_of_Statue_EXP_when_a_Zenith_Cluster_is_formed!"),
            "bonusPerLevel": 1,
            "maxLevel": 5,
            "levels": 5,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 12755112
        }),
        new OrbletShopRowBase(1, <OrbletShopRowModel>{
            "index": 1,
            "position": 2,
            "name": new GameText("HYDRATION"),
            "kind": "upgrade",
            "description": new GameText("+{%_Resource_Collection_for_all_Outposts"),
            "bonusPerLevel": 5,
            "maxLevel": 200,
            "levels": 200,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 181480392.66978616
        }),
        new OrbletShopRowBase(2, <OrbletShopRowModel>{
            "index": 2,
            "position": 3,
            "name": new GameText("TALENTED"),
            "kind": "upgrade",
            "description": new GameText("+{_Talent_Points_for_Royal_Guardians"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 3484954
        }),
        new OrbletShopRowBase(3, <OrbletShopRowModel>{
            "index": 3,
            "position": 4,
            "name": new GameText("FULL_CLEAR"),
            "kind": "upgrade",
            "description": new GameText("+{%_extra_kills_for_Clearing_Mobs_in_order_to_build_new_outposts!"),
            "bonusPerLevel": 1,
            "maxLevel": 50,
            "levels": 50,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 2803756
        }),
        new OrbletShopRowBase(4, <OrbletShopRowModel>{
            "index": 4,
            "position": 5,
            "name": new GameText("GLORIFICATION"),
            "kind": "glory",
            "description": new GameText("$"),
            "bonusPerLevel": 4,
            "maxLevel": undefined,
            "levels": 50,
            "price": 32,
            "shownPrice": 25,
            "offer": "10% chance to Glorify the current Outpost",
            "glorified": "This outpost is Glorified! It gets +10 PTS, 2x Rank EXP, and +1 Worker.",
            "noOutpost": "This map has no outpost.",
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 7007594.23578467
        }),
        new OrbletShopRowBase(5, <OrbletShopRowModel>{
            "index": 5,
            "position": 6,
            "name": new GameText("INTERVENE"),
            "kind": "upgrade",
            "description": new GameText("}x_higher_chance_for_Regal_Intervention_to_trigger!"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 20867526.949180398
        }),
        new OrbletShopRowBase(6, <OrbletShopRowModel>{
            "index": 6,
            "position": 7,
            "name": new GameText("STRONK_RANK"),
            "kind": "upgrade",
            "description": new GameText("All_kingdom_units_generate_Rank_EXP_+{%_faster"),
            "bonusPerLevel": 5,
            "maxLevel": 50,
            "levels": 50,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 2276060
        }),
        new OrbletShopRowBase(7, <OrbletShopRowModel>{
            "index": 7,
            "position": 8,
            "name": new GameText("BARGAIN"),
            "kind": "upgrade",
            "description": new GameText("All_Masterclass_upgrades_cost_+{%_less_than_before"),
            "bonusPerLevel": 10,
            "maxLevel": 25,
            "levels": 25,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 5050323.366004705
        }),
        new OrbletShopRowBase(8, <OrbletShopRowModel>{
            "index": 8,
            "position": 9,
            "name": new GameText("LONG_RANGE"),
            "kind": "upgrade",
            "description": new GameText("All_Outposts_get_+{px_longer_connection_range"),
            "bonusPerLevel": 1,
            "maxLevel": 20,
            "levels": 20,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 12308
        }),
        new OrbletShopRowBase(9, <OrbletShopRowModel>{
            "index": 9,
            "position": 10,
            "name": new GameText("PARCHMORE"),
            "kind": "upgrade",
            "description": new GameText("+{%_Parchment_of_Enchantment_Drop_Rate_from_Verminous_Rats"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined,
            "cost": {
                "fact": "orblet_market_rules",
                "rule": "OrbletMarketCost",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "costToMax": 3914379755.7212076
        })    
]
}
