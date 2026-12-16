import { ClamworksUpgradeRowModel } from '../model/clamworksUpgradeRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ClamworksUpgradeRowBase { constructor(public index: number, public data: ClamworksUpgradeRowModel) { } }



export const initClamworksUpgrade = () => {
    return [    
        new ClamworksUpgradeRowBase(0, <ClamworksUpgradeRowModel>{
            "index": 0,
            "name": new GameText("PEARL_VALUE"),
            "description": new GameText("Pearls_you_find_are_worth_$_instead_of_just_1"),
            "bonusPerLevel": 1,
            "costGrowth": 1.2,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(1, <ClamworksUpgradeRowModel>{
            "index": 1,
            "name": new GameText("CLAM_COMRADES"),
            "description": new GameText("Increases_the_total_number_of_clams_on_the_map_to_$"),
            "bonusPerLevel": 1,
            "costGrowth": 5,
            "curve": undefined,
            "shows": undefined,
            "formula": "floor(min(25, 2 + L))"
        }),
        new ClamworksUpgradeRowBase(2, <ClamworksUpgradeRowModel>{
            "index": 2,
            "name": new GameText("LUCKY_DAY"),
            "description": new GameText("Pearls_have_a_$%_chance_to_be_worth_10x_when_picked_up!"),
            "bonusPerLevel": 3,
            "costGrowth": 1.5,
            "curve": {
                "kind": "cheaper",
                "per": 3,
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
        new ClamworksUpgradeRowBase(3, <ClamworksUpgradeRowModel>{
            "index": 3,
            "name": new GameText("MULTI-SCALPING"),
            "description": new GameText("Boosts_pearl_value_based_on_your_Multikill!_Currently_gives_}x"),
            "bonusPerLevel": 1,
            "costGrowth": 1.4,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(4, <ClamworksUpgradeRowModel>{
            "index": 4,
            "name": new GameText("FRUGALITY"),
            "description": new GameText("All_upgrades_are_$%_cheaper"),
            "bonusPerLevel": 12,
            "costGrowth": 1.15,
            "curve": {
                "kind": "cheaper",
                "per": 12,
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
        new ClamworksUpgradeRowBase(5, <ClamworksUpgradeRowModel>{
            "index": 5,
            "name": new GameText("PURE_PEARLS"),
            "description": new GameText("Clams_now_drop_pure_pearls!_These_are_worth_$x_more_than_normal!"),
            "bonusPerLevel": 50,
            "costGrowth": 1.5,
            "curve": {
                "kind": "add",
                "per": 50,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(6, <ClamworksUpgradeRowModel>{
            "index": 6,
            "name": new GameText("ENCYSTATION_UP"),
            "description": new GameText("Boosts_the_drop_rate_of_pearls_by_}x"),
            "bonusPerLevel": 10,
            "costGrowth": 1.35,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(7, <ClamworksUpgradeRowModel>{
            "index": 7,
            "name": new GameText("SHINIER_PEARLS"),
            "description": new GameText("Increases_the_value_of_all_pearls_found_by_}x"),
            "bonusPerLevel": 10,
            "costGrowth": 1.25,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksUpgradeRowBase(8, <ClamworksUpgradeRowModel>{
            "index": 8,
            "name": new GameText("ANTI_INFLATION"),
            "description": new GameText("All_upgrades_are_}x_cheaper"),
            "bonusPerLevel": 16,
            "costGrowth": 1.22,
            "curve": undefined,
            "shows": undefined,
            "formula": undefined
        })    
]
}
