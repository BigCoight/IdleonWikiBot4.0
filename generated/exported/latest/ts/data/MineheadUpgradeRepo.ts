import { GameText } from '../model/gameText';
import { SushiStationUpgradeModel } from '../model/sushiStationUpgradeModel';

export class SushiStationUpgradeBase { constructor(public index: number, public data: SushiStationUpgradeModel) { } }



export const initMineheadUpgradeRepo = () => {
    return [    
        new SushiStationUpgradeBase(0, <SushiStationUpgradeModel>{
            "name": new GameText("Base_Damage_I"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_base_damage_in_the_classic_game_of_Depth_Charge_by_+{"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(1, <SushiStationUpgradeModel>{
            "name": new GameText("Numbahs"),
            "maxLevel": 17,
            "costExponent": 6,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Increase_the_max_possible_Tile_Number_you_can_find_to_$!_These_are_a_MULTI_for_damage!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(2, <SushiStationUpgradeModel>{
            "name": new GameText("Grid_Expansion"),
            "maxLevel": 16,
            "costExponent": 7.5,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("$"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(3, <SushiStationUpgradeModel>{
            "name": new GameText("Bettah_Numbahs"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_odds_of_getting_bigger_Tile_Numbers_by_}x"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(4, <SushiStationUpgradeModel>{
            "name": new GameText("Mega_Damage_I"),
            "maxLevel": 9999,
            "costExponent": 1.12,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("Permanently_increases_all_damage_you_deal_in_the_classic_game_of_Depth_Charge_by_+{%"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(5, <SushiStationUpgradeModel>{
            "name": new GameText("Miney_Farmey_I"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("Boosts_the_amount_of_Mine_Currency_you_generate_per_hour_by_+{%"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(6, <SushiStationUpgradeModel>{
            "name": new GameText("Extra_Lives"),
            "maxLevel": 7,
            "costExponent": 250,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Start_each_game_with_+1_extra_life!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(7, <SushiStationUpgradeModel>{
            "name": new GameText("Base_Damage_II"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 3,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_base_damage_in_the_classic_game_of_Depth_Charge_by_+{"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(8, <SushiStationUpgradeModel>{
            "name": new GameText("Golden_Tiles"),
            "maxLevel": 16,
            "costExponent": 8,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Click_on_up_to_{_Golden_Tiles_per_game,_which_are_guaranteed_to_be_safe_from_Depth_Charges!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(9, <SushiStationUpgradeModel>{
            "name": new GameText("Big_Hit_Combos"),
            "maxLevel": 9999,
            "costExponent": 1.3,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Increases_damage_by_+{%_for_every_tile_revealed,_resetting_at_the_start_of_each_turn."),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(10, <SushiStationUpgradeModel>{
            "name": new GameText("Boom_Blocker"),
            "maxLevel": 2,
            "costExponent": 1000000000,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Start_each_game_of_Depth_Charge_with_+{_Blocks._Depth_Charges_HATE_this_feature!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(11, <SushiStationUpgradeModel>{
            "name": new GameText("Final_Round_Fury"),
            "maxLevel": 9999,
            "costExponent": 1.3,
            "bonusPerLevel": 2,
            "costMultiplier": 0,
            "description": new GameText("Your_damage_is_}x_higher_when_down_to_your_last_life!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(12, <SushiStationUpgradeModel>{
            "name": new GameText("Multiplier_Madness"),
            "maxLevel": 10,
            "costExponent": 35,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("You_can_now_find_Multiplier_Tiles,_up_to_$!_These_multiply_damage_for_the_current_turn."),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(13, <SushiStationUpgradeModel>{
            "name": new GameText("Moar_Moar_Multi's"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 6,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_odds_of_getting_bigger_Multiplier_Tiles_by_}x"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(14, <SushiStationUpgradeModel>{
            "name": new GameText("Triple_Crown_Hunter"),
            "maxLevel": 250,
            "costExponent": 1.16,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Tiles_can_now_have_a_Blue_Crown_background,_reveal_3_to_multiply_current_damage_by_$"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(15, <SushiStationUpgradeModel>{
            "name": new GameText("Crown_Craze"),
            "maxLevel": 100,
            "costExponent": 1.4,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_odds_of_revealing_Blue_Crown_backgrounds_by_}x"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(16, <SushiStationUpgradeModel>{
            "name": new GameText("Legal_Cheating_Button"),
            "maxLevel": 20,
            "costExponent": 6,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Reveals_a_Depth_Charges,_has_{_uses,_but_has_a_25%_chance_to_break_until_next_turn!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(17, <SushiStationUpgradeModel>{
            "name": new GameText("Awesome_Additives"),
            "maxLevel": 10,
            "costExponent": 35,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("You_can_now_find_Additive_Tiles,_up_to_$!_These_boost_your_damage_for_the_ENTIRE_game!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(18, <SushiStationUpgradeModel>{
            "name": new GameText("Always_Adding"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_odds_of_revealing_bigger_Additive_Tiles_by_}x"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(19, <SushiStationUpgradeModel>{
            "name": new GameText("Clutch_Overtime_Block"),
            "maxLevel": 1,
            "costExponent": 100000,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("When_down_to_your_last_life,_get_+{_Block!_Depth_Charges_STILL_HATE_this_feature!!!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(20, <SushiStationUpgradeModel>{
            "name": new GameText("Classic_Flags"),
            "maxLevel": 8,
            "costExponent": 500,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("You_can_place_down_{_Flags,_which_show_the_amount_of_surrounding_Depth_Charges!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(21, <SushiStationUpgradeModel>{
            "name": new GameText("Mega_Damage_II"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 20,
            "costMultiplier": 0,
            "description": new GameText("Permanently_increases_all_damage_you_deal_in_the_classic_game_of_Depth_Charge_by_+{%"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(22, <SushiStationUpgradeModel>{
            "name": new GameText("Miney_Farmey_II"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 15,
            "costMultiplier": 0,
            "description": new GameText("Boosts_the_amount_of_Mine_Currency_you_generate_per_hour_by_+{%"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(23, <SushiStationUpgradeModel>{
            "name": new GameText("Jackpot_Time"),
            "maxLevel": 9999,
            "costExponent": 1.14,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_odds_of_finding_Jackpot_tiles!_You've_currently_got_a_1_in_$_chance!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(24, <SushiStationUpgradeModel>{
            "name": new GameText("Record_Breaking_Jackpots"),
            "maxLevel": 6,
            "costExponent": 1000,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Jackpot_Tiles_now_reveal_$_tiles_when_found!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(25, <SushiStationUpgradeModel>{
            "name": new GameText("Base_Damage_III"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 12,
            "costMultiplier": 0,
            "description": new GameText("Boosts_your_base_damage_in_the_classic_game_of_Depth_Charge_by_+{"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(26, <SushiStationUpgradeModel>{
            "name": new GameText("El'_Cheapo_Upgrado"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("All_upgrades_are_$%_cheaper,_now_and_forever!"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(27, <SushiStationUpgradeModel>{
            "name": new GameText("Mega_Damage_III"),
            "maxLevel": 9999,
            "costExponent": 1.12,
            "bonusPerLevel": 50,
            "costMultiplier": 0,
            "description": new GameText("Permanently_increases_all_damage_you_deal_in_the_classic_game_of_Depth_Charge_by_+{%"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(28, <SushiStationUpgradeModel>{
            "name": new GameText("Miney_Damagey_Synergy"),
            "maxLevel": 9999,
            "costExponent": 1.25,
            "bonusPerLevel": 2,
            "costMultiplier": 0,
            "description": new GameText("$"),
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(29, <SushiStationUpgradeModel>{
            "name": new GameText("Rift_Guy's_Upgrade"),
            "maxLevel": 0,
            "costExponent": 9999999,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Uh,_yea._This_is_MY_upgrade,_NOT_yours._I_maxed_it_out_because_I'm_me,_duh."),
            "displayOrder": 0
        })    
]
}
