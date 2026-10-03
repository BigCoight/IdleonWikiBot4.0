import { BubbaUpgradeModel } from '../model/bubbaUpgradeModel';
import { GameText } from '../model/gameText';

export class BubbaUpgradeBase { constructor(public index: number, public data: BubbaUpgradeModel) { } }



export const initBubbaUpgradeRepo = () => {
    return [    
        new BubbaUpgradeBase(0, <BubbaUpgradeModel>{
            "name": new GameText("1st_Slice"),
            "costMultiplier": 1,
            "costExponent": 1.07,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Produce_+{_Meat_Slices_per_second._@_Click_the_upgrade_again_to_upgrade_it!_@_Or,_Hold_Down_on_an_upgrade_to_upgrade_fast!"),
            "discount": false
        }),
        new BubbaUpgradeBase(1, <BubbaUpgradeModel>{
            "name": new GameText("Happi_Boi"),
            "costMultiplier": 1,
            "costExponent": 1.3,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Unlocks_the_Happiness_Meter,_multiplying_Meat_Slice_production!_@_You_can_pat_Bubba_$_times_per_hour,_giving_+{_Happiness_each_time._@_Your_next_pats_come_in_~"),
            "discount": false
        }),
        new BubbaUpgradeBase(2, <BubbaUpgradeModel>{
            "name": new GameText("Good_Meat"),
            "costMultiplier": 0.6,
            "costExponent": 1.07,
            "bonus": 2,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Boosts_Meat_Slice_production_by_+{%"),
            "discount": false
        }),
        new BubbaUpgradeBase(3, <BubbaUpgradeModel>{
            "name": new GameText("Bubba_Boon"),
            "costMultiplier": 1,
            "costExponent": 10,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Gain_a_permanent_bonus_for_the_rest_of_IdleOn!_@_This_upgrade_never_resets,_so_those_bonuses_at_the_bottom_are_permanent!"),
            "discount": false
        }),
        new BubbaUpgradeBase(4, <BubbaUpgradeModel>{
            "name": new GameText("Bargain"),
            "costMultiplier": 1,
            "costExponent": 1.12,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("All_upgrades_are_$%_cheaper"),
            "discount": true
        }),
        new BubbaUpgradeBase(5, <BubbaUpgradeModel>{
            "name": new GameText("Buyer_Grin"),
            "costMultiplier": 1.3,
            "costExponent": 1.5,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Bubba_gains_+$_Happiness_for_every_upgrade_you_purchase!"),
            "discount": false
        }),
        new BubbaUpgradeBase(6, <BubbaUpgradeModel>{
            "name": new GameText("Charisma"),
            "costMultiplier": 1,
            "costExponent": 1.1,
            "bonus": 5,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Unlocks_the_Charisma_Chart,_boosting_stats_as_you_level_up_attributes!_@_Click_the_(?)_Icon_to_get_started!_@_This_upgrade_boosts_attribute_Lv_Up_speed_by_+{%"),
            "discount": false
        }),
        new BubbaUpgradeBase(7, <BubbaUpgradeModel>{
            "name": new GameText("2nd_Slice"),
            "costMultiplier": 1,
            "costExponent": 1.1,
            "bonus": 6,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Produce_an_extra_+{_Meat_Slices_per_second"),
            "discount": false
        }),
        new BubbaUpgradeBase(8, <BubbaUpgradeModel>{
            "name": new GameText("Megaflesh"),
            "costMultiplier": 1.6,
            "costExponent": 125,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Reset_it_all._Get_a_permanent_Megaflesh."),
            "discount": false
        }),
        new BubbaUpgradeBase(9, <BubbaUpgradeModel>{
            "name": new GameText("Fun_Gifts"),
            "costMultiplier": 0.4,
            "costExponent": 3000,
            "bonus": 1,
            "maxLevel": 6,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Start_each_run_with_a_new_gift._You_can_choose_from_{_different_options!"),
            "discount": false
        }),
        new BubbaUpgradeBase(10, <BubbaUpgradeModel>{
            "name": new GameText("Open_Gift"),
            "costMultiplier": 1,
            "costExponent": 3,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Trigger_the_effect_of_your_gifts!_Remember,_each_one_has_a_unique_effect!"),
            "discount": false
        }),
        new BubbaUpgradeBase(11, <BubbaUpgradeModel>{
            "name": new GameText("Great_Meat"),
            "costMultiplier": 1,
            "costExponent": 1.1,
            "bonus": 8,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Boosts_Meat_Slice_production_by_+{%"),
            "discount": false
        }),
        new BubbaUpgradeBase(12, <BubbaUpgradeModel>{
            "name": new GameText("Dice_Roll"),
            "costMultiplier": 1,
            "costExponent": 25,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Unlocks_the_Frozen_Dice,_which_boost_Meat_Slice_production_by_the_sum_of_their_rolls._Each_upgrade_here_rerolls_dice._@_Price_resets_in_~"),
            "discount": false
        }),
        new BubbaUpgradeBase(13, <BubbaUpgradeModel>{
            "name": new GameText("Super_Chart"),
            "costMultiplier": 1,
            "costExponent": 1.8,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("All_Attributes_from_Bubba's_Charisma_Chart_give_a_}x_higher_bonus!"),
            "discount": false
        }),
        new BubbaUpgradeBase(14, <BubbaUpgradeModel>{
            "name": new GameText("More_Dice"),
            "costMultiplier": 1,
            "costExponent": 75000,
            "bonus": 1,
            "maxLevel": 6,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Increase_the_number_of_Dice_you_roll_by_+{"),
            "discount": false
        }),
        new BubbaUpgradeBase(15, <BubbaUpgradeModel>{
            "name": new GameText("Smoker"),
            "costMultiplier": 1,
            "costExponent": 1.2,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Unlock_the_Smoker,_making_Smoked_Meats_that_multiply_Meat_Slice_production!_@_Each_upgrade_makes_a_Smoked_Meat_based_on_how_long_you_wait!_@_Your_smoker_has_been_smoking_for_~"),
            "discount": false
        }),
        new BubbaUpgradeBase(16, <BubbaUpgradeModel>{
            "name": new GameText("More_Sides"),
            "costMultiplier": 1,
            "costExponent": 1000,
            "bonus": 1,
            "maxLevel": 9,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Increase_the_number_of_sides_of_each_Dice_by_+{,_so_your_highest_possible_dice_roll_is_now_$!"),
            "discount": false
        }),
        new BubbaUpgradeBase(17, <BubbaUpgradeModel>{
            "name": new GameText("Uber_Gifts"),
            "costMultiplier": 1,
            "costExponent": 1.6,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("The_passive_bonus_of_your_gifts_is_}x_higher!"),
            "discount": false
        }),
        new BubbaUpgradeBase(18, <BubbaUpgradeModel>{
            "name": new GameText("Cost_Saver"),
            "costMultiplier": 1,
            "costExponent": 1.23,
            "bonus": 2,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("All_upgrades_are_$%_cheaper"),
            "discount": true
        }),
        new BubbaUpgradeBase(19, <BubbaUpgradeModel>{
            "name": new GameText("Best_Meat"),
            "costMultiplier": 1,
            "costExponent": 1.12,
            "bonus": 25,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Boosts_Meat_Slice_production_by_+{%"),
            "discount": false
        }),
        new BubbaUpgradeBase(20, <BubbaUpgradeModel>{
            "name": new GameText("Real_Love"),
            "costMultiplier": 1,
            "costExponent": 1.5,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("All_happiness_gained_for_Bubba_from_all_sources_is_now_}x_higher!"),
            "discount": false
        }),
        new BubbaUpgradeBase(21, <BubbaUpgradeModel>{
            "name": new GameText("Spare_Coins"),
            "costMultiplier": 1,
            "costExponent": 1.8,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("{%_chance_to_find_a_random_coin_when_upgrading,_each_one_multiplying_Meat_Slice_production._Better_coins_are_rarer..."),
            "discount": false
        }),
        new BubbaUpgradeBase(22, <BubbaUpgradeModel>{
            "name": new GameText("Loaded_Dice"),
            "costMultiplier": 1,
            "costExponent": 1.3,
            "bonus": 1,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Your_dice_are_all_{%_luckier._This_will_make_low_rolls_rarer,_and_big_rolls_more_common!"),
            "discount": false
        }),
        new BubbaUpgradeBase(23, <BubbaUpgradeModel>{
            "name": new GameText("3rd_Slice"),
            "costMultiplier": 1,
            "costExponent": 1.22,
            "bonus": 50,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("Produce_and_extra_+{_Meat_Slices_per_second"),
            "discount": false
        }),
        new BubbaUpgradeBase(24, <BubbaUpgradeModel>{
            "name": new GameText("Crossover"),
            "costMultiplier": 1,
            "costExponent": 1.75,
            "bonus": 5,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("+{%_Meat_Slice_production_per_POW_10_fish_you_own_over_at_Poppy's_Fish_Pond!"),
            "discount": false
        }),
        new BubbaUpgradeBase(25, <BubbaUpgradeModel>{
            "name": new GameText("2X_Smoke"),
            "costMultiplier": 1,
            "costExponent": 1.12,
            "bonus": 2,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("You_now_get_double_Smoked_Meat_when_curing!_Not_every_time,_but_{%_of_the_time!"),
            "discount": false
        }),
        new BubbaUpgradeBase(26, <BubbaUpgradeModel>{
            "name": new GameText("Perma_Sale"),
            "costMultiplier": 1,
            "costExponent": 1.3,
            "bonus": 4,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("All_upgrades_are_$%_cheaper"),
            "discount": true
        }),
        new BubbaUpgradeBase(27, <BubbaUpgradeModel>{
            "name": new GameText("Big_Ol_Coin"),
            "costMultiplier": 1,
            "costExponent": 1.5,
            "bonus": 2,
            "maxLevel": 999,
            "unreadColumn5": 0,
            "unreadColumn6": 0,
            "description": new GameText("{%_chance_to_find_two_coins_instead_of_one_when_finding_Spare_Coins!"),
            "discount": false
        })    
]
}
