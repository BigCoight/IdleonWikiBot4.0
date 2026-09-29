import { GameText } from '../model/gameText';
import { GamingImportModel } from '../model/gamingImportModel';

export class GamingImportBase { constructor(public index: number, public data: GamingImportModel) { } }



export const initGamingImportRepo = () => {
    return [    
        new GamingImportBase(0, <GamingImportModel>{
            "index": 0,
            "name": new GameText("Little_Sprinkler"),
            "flavour": new GameText("A_small_metal_sprinkler,_and_a_trusty_ally_to_have_in_the_garden._It's_heart_is_in_the_right_place,_but_it_won't_do_much_if_your_garden_has_no_space."),
            "effect": new GameText("Instantly_grows_sprouts_when_activated.|Recharges_over_time."),
            "bonus": new GameText("Recharges_+{%_faster"),
            "costMantissa": 2,
            "costExponent": 5
        }),
        new GamingImportBase(1, <GamingImportModel>{
            "index": 1,
            "name": new GameText("Dirty_Shovel"),
            "flavour": new GameText("It_may_be_rusty_and_old,_but_this_reliable_tool_can_find_pure_gold!_With_rumors_of_a_million_multiplier_nugget,_this_is_sure_to_come_in_handy!"),
            "effect": new GameText("Digs_up_gold_nuggets_when_activated.|Only_the_biggest_nugget_found_affects_₣_multi"),
            "bonus": new GameText("+{%_big_nugget_luck"),
            "costMantissa": 3,
            "costExponent": 6
        }),
        new GamingImportBase(2, <GamingImportModel>{
            "index": 2,
            "name": new GameText("Autumn_Squirrel"),
            "flavour": new GameText("Everyones_favorite_garden_rodent,_other_than_the_King_Rat_of_Olde._This_furry_fella_just_cant_help_but_gather_all_the_nuts_it_can_find!"),
            "effect": new GameText("Gives_all_acorns_it_has_found_since_your_last_visit.|Acorns_are_spent_in_the_Acorn_Shop"),
            "bonus": new GameText("+{%_acorns_found"),
            "costMantissa": 5,
            "costExponent": 8
        }),
        new GamingImportBase(3, <GamingImportModel>{
            "index": 3,
            "name": new GameText("Elegant_Seashell"),
            "flavour": new GameText("The_seashell_emits_a_soothing_ocean_noise._The_good_vibes_stop_once_you_realize_that_ninja_tsunamis_will_use_this_as_a_distraction_to_sneak_up_on_you."),
            "effect": new GameText("Boosts_₣_from_plants_based_on_Shell_Rank.|Increase_Shell_Rank_when_enough_plants_evolve."),
            "bonus": new GameText("+{%_₣_per_Rank"),
            "costMantissa": 1,
            "costExponent": 12
        }),
        new GamingImportBase(4, <GamingImportModel>{
            "index": 4,
            "name": new GameText("Kitsune_Roxie"),
            "flavour": new GameText("Totally_kawaii,_totally_enjoys_sleeping!_IMPORTANT:_Kitsune_Rock_cannot_be_toggled_while_plants_are_unpicked."),
            "effect": new GameText("Plants_grow_4x_faster_but_all_give_3x_less_₣|Tap_rock_to_turn_this_effect_ON_or_OFF"),
            "bonus": new GameText("+{%_faster_active_bonus"),
            "costMantissa": 15,
            "costExponent": 14
        }),
        new GamingImportBase(5, <GamingImportModel>{
            "index": 5,
            "name": new GameText("Bog_Log"),
            "flavour": new GameText("Underneath_each_log_lies_either_a_star,_which_will_give_you_instant_garden_growth,_or_death,_which_will_end_your_career_as_a_log_flipper."),
            "effect": new GameText("Lets_you_play_the_Log_Minigame,_which|awards_Instant_Progress_if_you_find_stars!"),
            "bonus": new GameText("{%_chance_for_free_game"),
            "costMantissa": 80,
            "costExponent": 17
        }),
        new GamingImportBase(6, <GamingImportModel>{
            "index": 6,
            "name": new GameText("POiNG_Controller"),
            "flavour": new GameText("Retro_technology_capable_of_moving_a_rectangle_into_the_direct_path_of_a_circle,_in_the_hopes_that_the_opposing_rectangle_wont_do_it_as_well."),
            "effect": new GameText("Lets_you_play_POiNG,_and_adds_a_new|₣_Multi_based_on_your_Highscore"),
            "bonus": new GameText("No_bonus._It's_all_skill."),
            "costMantissa": 375,
            "costExponent": 21
        }),
        new GamingImportBase(7, <GamingImportModel>{
            "index": 7,
            "name": new GameText("Immortal_Snail"),
            "flavour": new GameText("This_snail_will_slowly_drive_you_crazy._With_each_Lv,_the_snail_grows_stronger,_and_thanks_to_the_Snail_Sprout_Treaty_of_1951,_your_garden_does_too."),
            "effect": new GameText("Every_day,_the_snail_will_collect_mail.|Spend_the_mail_to_upgrade_the_snail."),
            "bonus": new GameText("+{%_chance_for_2x_daily_mail"),
            "costMantissa": 611,
            "costExponent": 27
        }),
        new GamingImportBase(8, <GamingImportModel>{
            "index": 8,
            "name": new GameText("King_Rat_of_Olde"),
            "flavour": new GameText("He_used_to_rule_the_garden..._IMPORTANT_INFO:_Higher_evolved_Royale_Sprouts_have_higher_chances_of_finding_new_Crowns!"),
            "effect": new GameText("Boosts_₣_for_every_Crown_found,|and_generates_King_Tokens_to_spend_on_upgrades"),
            "bonus": new GameText("+{%_chance_to_find_Crowns"),
            "costMantissa": 1,
            "costExponent": 50
        }),
        new GamingImportBase(9, <GamingImportModel>{
            "index": 9,
            "name": new GameText("idk"),
            "flavour": new GameText("idk"),
            "effect": new GameText(""),
            "bonus": new GameText("box10"),
            "costMantissa": 99,
            "costExponent": 60
        })    
]
}
