import { GameText } from '../model/gameText';
import { MegaRewardModel } from '../model/megaRewardModel';

export class MegaRewardBase { constructor(public index: number, public data: MegaRewardModel) { } }



export const initMegaRewardFacts = () => {
    return [    
        new MegaRewardBase(0, <MegaRewardModel>{
            "owner": "orion",
            "index": 0,
            "name": new GameText("Maple_Megafeather"),
            "description": new GameText("Multiplies_all_Feather_generation_by_10x._Multiplicative,_so_extra_powerful!"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(1, <MegaRewardModel>{
            "owner": "orion",
            "index": 1,
            "name": new GameText("Amethyst_Megafeather"),
            "description": new GameText("Boosts_all_of_Orion's_Bonuses_by_double_their_base_amount."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(2, <MegaRewardModel>{
            "owner": "orion",
            "index": 2,
            "name": new GameText("Frostraven_Megafeather"),
            "description": new GameText("All_upgrades_cost_1%_less_feathers_per_LV_of_Feather_Generation."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(3, <MegaRewardModel>{
            "owner": "orion",
            "index": 3,
            "name": new GameText("Phoenix_Megafeather"),
            "description": new GameText("Instead_of_double,_all_of_Orion's_Bonuses_are_now_triple."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(4, <MegaRewardModel>{
            "owner": "orion",
            "index": 4,
            "name": new GameText("Obsidian_Megafeather"),
            "description": new GameText("The_Feather_Cheapener_upgrades_now_give_+2_and_+4_Feathers/sec_each_LV,_respectively."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(5, <MegaRewardModel>{
            "owner": "orion",
            "index": 5,
            "name": new GameText("Evergreen_Megafeather"),
            "description": new GameText("Forget_triple,_Orion's_Bonuses_are_now_quadruple!"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(6, <MegaRewardModel>{
            "owner": "orion",
            "index": 6,
            "name": new GameText("Pristine_Megafeather"),
            "description": new GameText("The_upgrade_Feather_Restart_now_gives_a_5x_feather_bonus_instead_of_the_previous_3x."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(7, <MegaRewardModel>{
            "owner": "orion",
            "index": 7,
            "name": new GameText("Lavathian_Megafeather"),
            "description": new GameText("Quadruple?_Pfft_more_like_Noobruple,_Orion's_Bonuses_are_now_Quintuple_as_big,_that's_5x!"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(8, <MegaRewardModel>{
            "owner": "orion",
            "index": 8,
            "name": new GameText("Midas_Megafeather"),
            "description": new GameText("The_cost_of_Feather_Generation_upgrade_now_goes_up_25%_slower."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(9, <MegaRewardModel>{
            "owner": "orion",
            "index": 9,
            "name": new GameText("Fractal_Megafeather"),
            "description": new GameText("Orion's_bonuses_are_now_{x_higher_than_they_were_at_first."),
            "repeatFirst": 6,
            "repeatStep": 0.5
        }),
        new MegaRewardBase(10, <MegaRewardModel>{
            "owner": "poppy",
            "index": 0,
            "name": new GameText("Squid_Megafish"),
            "description": new GameText("Unlocks_the_first_3_upgrades_in_the_Tar_Pit,_visit_through_top_left_corner"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(11, <MegaRewardModel>{
            "owner": "poppy",
            "index": 1,
            "name": new GameText("Sequin_Megafish"),
            "description": new GameText("Boosts_all_of_Poppy's_Bonuses_by_1.5x_their_base_amount"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(12, <MegaRewardModel>{
            "owner": "poppy",
            "index": 2,
            "name": new GameText("Nautilus_Megafish"),
            "description": new GameText("Adds_two_more_Reset_Spirals_to_upgrade,_and_gives_+5_Pts_when_Fisheroo_Resetting"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(13, <MegaRewardModel>{
            "owner": "poppy",
            "index": 3,
            "name": new GameText("Koi_Megafish"),
            "description": new GameText("Boosts_all_of_Poppy's_Bonuses_by_2x_their_base_amount."),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(14, <MegaRewardModel>{
            "owner": "poppy",
            "index": 4,
            "name": new GameText("Angler_Megafish"),
            "description": new GameText("Unlocks_another_3_upgrades_in_the_Tar_Pit,_and_boosts_Tartar_Fish_gain_by_3x"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(15, <MegaRewardModel>{
            "owner": "poppy",
            "index": 5,
            "name": new GameText("Leech_Megafish"),
            "description": new GameText("The_Fishing_Buddy_upgrade_now_gives_+50%_Bluefin_caught_and_+50%_Shiny_Speed_per_Lv_past_Lv.5!"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(16, <MegaRewardModel>{
            "owner": "poppy",
            "index": 6,
            "name": new GameText("Aquaray_Megafish"),
            "description": new GameText("Boosts_all_of_Poppy's_Bonuses_by_2.5x_their_base_amount"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(17, <MegaRewardModel>{
            "owner": "poppy",
            "index": 7,
            "name": new GameText("Jettison_Megafish"),
            "description": new GameText("Unlocks_the_final_2_upgrades_in_the_Tar_Pit,_and_boosts_Tartar_Fish_gain_by_another_3x"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(18, <MegaRewardModel>{
            "owner": "poppy",
            "index": 8,
            "name": new GameText("Shoal_Megafish"),
            "description": new GameText("Boosts_all_of_Poppy's_Bonuses_by_3x_their_base_amount"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(19, <MegaRewardModel>{
            "owner": "poppy",
            "index": 9,
            "name": new GameText("Eel_Megafish"),
            "description": new GameText("Shiny_fishing_is_1%_faster_per_upgrade_LV_of_the_Tasty_Fishbait_upgrade"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(20, <MegaRewardModel>{
            "owner": "poppy",
            "index": 10,
            "name": new GameText("Marlin_Megafish"),
            "description": new GameText("All_upgrades,_including_Tar_Pit_upgrades,_are_5%_cheaper_per_LV_of_King_Worm_upgrade"),
            "repeatFirst": undefined,
            "repeatStep": undefined
        }),
        new MegaRewardBase(21, <MegaRewardModel>{
            "owner": "poppy",
            "index": 11,
            "name": new GameText("Eclectic_Megafish"),
            "description": new GameText("Poppy's_bonuses_are_now_{x_higher_than_they_were_at_first"),
            "repeatFirst": 3.5,
            "repeatStep": 0.25
        })    
]
}
