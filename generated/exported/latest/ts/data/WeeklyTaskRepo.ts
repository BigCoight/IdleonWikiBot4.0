import { GameText } from '../model/gameText';
import { WeeklyTaskModel } from '../model/weeklyTaskModel';

export class WeeklyTaskBase { constructor(public index: number, public data: WeeklyTaskModel) { } }



export const initWeeklyTaskRepo = () => {
    return [    
        new WeeklyTaskBase(0, <WeeklyTaskModel>{
            "desc": new GameText("You_notice_a_weakspot_that_could_be_further_exposed_with_a_swing_of_your_pickaxe..."),
            "reqFor50": 60,
            "requirement": new GameText("Mining_LV_of_{"),
            "icon": new GameText("a")
        }),
        new WeeklyTaskBase(1, <WeeklyTaskModel>{
            "desc": new GameText("A_small_hole_on_the_speaker_glistens_in_the_light,_just_large_enough_to_fit_a_fishing_hook_in..."),
            "reqFor50": 50,
            "requirement": new GameText("Fishing_LV_of_{"),
            "icon": new GameText("b")
        }),
        new WeeklyTaskBase(2, <WeeklyTaskModel>{
            "desc": new GameText("It_looks_like_the_boss_is_literally_made_of_wood..._fortunately_your_hatchet_is_on_hand."),
            "reqFor50": 60,
            "requirement": new GameText("Choppin_LV_of_{"),
            "icon": new GameText("c")
        }),
        new WeeklyTaskBase(3, <WeeklyTaskModel>{
            "desc": new GameText("The_air_feels_electric,_as_though_there_are_spirits_abound._Maybe_they_could_be_of_assistance..."),
            "reqFor50": 50,
            "requirement": new GameText("Worship_LV_of_{"),
            "icon": new GameText("d")
        }),
        new WeeklyTaskBase(4, <WeeklyTaskModel>{
            "desc": new GameText("Knowing_which_toxins_will_be_most_effective_will_aid_in_your_next_move..."),
            "reqFor50": 50,
            "requirement": new GameText("Alchemy_LV_of_{"),
            "icon": new GameText("e")
        }),
        new WeeklyTaskBase(5, <WeeklyTaskModel>{
            "desc": new GameText("Perhaps_a_bone_could_be_dislodged_by_entangling_it_with_the_end_of_your_net..."),
            "reqFor50": 50,
            "requirement": new GameText("Catching_LV_of_{"),
            "icon": new GameText("f")
        }),
        new WeeklyTaskBase(6, <WeeklyTaskModel>{
            "desc": new GameText("Trapping_critters_has_given_you_a_keen_sense_of_where_best_to_strike..."),
            "reqFor50": 40,
            "requirement": new GameText("Trapping_LV_of_{"),
            "icon": new GameText("g")
        }),
        new WeeklyTaskBase(7, <WeeklyTaskModel>{
            "desc": new GameText("You_don't_quite_know_why,_but_your_ability_to_cook_various_meals_fills_you_with_confidence!"),
            "reqFor50": 35,
            "requirement": new GameText("Cooking_LV_of_{"),
            "icon": new GameText("h")
        }),
        new WeeklyTaskBase(8, <WeeklyTaskModel>{
            "desc": new GameText("All_that_time_spent_in_the_tube_has_got_to_be_useful_for_something,_right?_Maybe_this_situation?"),
            "reqFor50": 60,
            "requirement": new GameText("Laboratory_LV_of_{"),
            "icon": new GameText("i")
        }),
        new WeeklyTaskBase(9, <WeeklyTaskModel>{
            "desc": new GameText("You_notice_the_divine_signaling_to_you_from_their_volcanos_with_what_is_likely_helpful_advice..."),
            "reqFor50": 50,
            "requirement": new GameText("Divinity_LV_of_{"),
            "icon": new GameText("j")
        }),
        new WeeklyTaskBase(10, <WeeklyTaskModel>{
            "desc": new GameText("A_good_bill_of_health_can_help_turn_any_fight_around,_regardless_of_the_opponent."),
            "reqFor50": 50000,
            "requirement": new GameText("Max_HP_of_{"),
            "icon": new GameText("k")
        }),
        new WeeklyTaskBase(11, <WeeklyTaskModel>{
            "desc": new GameText("The_wisdom_that_comes_with_large_mana_reserves_will_make_your_moves_that_more_effective..."),
            "reqFor50": 50000,
            "requirement": new GameText("Max_MP_of_{"),
            "icon": new GameText("l")
        }),
        new WeeklyTaskBase(12, <WeeklyTaskModel>{
            "desc": new GameText("You_take_a_moment_to_pinpoint_the_small_areas_of_weakness_to_aim_for..."),
            "reqFor50": 200000,
            "requirement": new GameText("Accuracy_of_{"),
            "icon": new GameText("m")
        }),
        new WeeklyTaskBase(13, <WeeklyTaskModel>{
            "desc": new GameText("You've_heard_that_great_defence_is_the_best_offence,_and_are_hoping_it_holds_true_here..."),
            "reqFor50": 100000,
            "requirement": new GameText("Defence_of_{"),
            "icon": new GameText("n")
        }),
        new WeeklyTaskBase(14, <WeeklyTaskModel>{
            "desc": new GameText("With_a_spring_in_your_step,_you_consider_how_best_to_use_your_agile_frame_to_your_advantage..."),
            "reqFor50": 220,
            "requirement": new GameText("Movement_Speed_of_{"),
            "icon": new GameText("o")
        }),
        new WeeklyTaskBase(15, <WeeklyTaskModel>{
            "desc": new GameText("There's_got_to_be_something_useful_in_that_massive_inventory_of_yours..."),
            "reqFor50": 10000,
            "requirement": new GameText("Material_Carry_Cap_of_{"),
            "icon": new GameText("p")
        }),
        new WeeklyTaskBase(16, <WeeklyTaskModel>{
            "desc": new GameText("You've_learned_a_thing_or_two_from_all_your_past_endeavors,_making_your_next_move_all_the_better..."),
            "reqFor50": 100,
            "requirement": new GameText("{_Completed_Quests"),
            "icon": new GameText("q")
        }),
        new WeeklyTaskBase(17, <WeeklyTaskModel>{
            "desc": new GameText("Cake_by_cake_has_fallen_before_you,_and_how_different_could_a_massive_boss_really_be_from_a_cake?"),
            "reqFor50": 5,
            "requirement": new GameText("{_Digits_of_Crabcake_Kills"),
            "icon": new GameText("r")
        }),
        new WeeklyTaskBase(18, <WeeklyTaskModel>{
            "desc": new GameText("You_lean_on_the_vast_amount_of_experience_you've_accumulated_to_drive_your_decision..."),
            "reqFor50": 175,
            "requirement": new GameText("Class_LV_of_{"),
            "icon": new GameText("s")
        }),
        new WeeklyTaskBase(19, <WeeklyTaskModel>{
            "desc": new GameText("Even_something_as_trivial_as_defeating_the_weakest_opponent_can_be_helpful_if_done_endlessly..."),
            "reqFor50": 5,
            "requirement": new GameText("{_Digits_of_Green_Mushroom_Kills"),
            "icon": new GameText("t")
        }),
        new WeeklyTaskBase(20, <WeeklyTaskModel>{
            "desc": new GameText("Standing_firm_against_charging_mobs_has_given_you_determination_in_situations_like_this..."),
            "reqFor50": 5,
            "requirement": new GameText("{_Digits_of_Ram_Kills"),
            "icon": new GameText("u")
        }),
        new WeeklyTaskBase(21, <WeeklyTaskModel>{
            "desc": new GameText("The_hours_you've_spent_learning_to_fight_with_a_height_disadvantage_are_sure_to_pay_off_here..."),
            "reqFor50": 5,
            "requirement": new GameText("{_Digits_of_Stiltmole_Kills"),
            "icon": new GameText("v")
        }),
        new WeeklyTaskBase(22, <WeeklyTaskModel>{
            "desc": new GameText("Knowledge_and_skills_can_only_get_you_so_far,_but_THIS_is_something_you_can_always_rely_on..."),
            "reqFor50": 7,
            "requirement": new GameText("{_Digits_of_Max_Damage"),
            "icon": new GameText("w")
        }),
        new WeeklyTaskBase(23, <WeeklyTaskModel>{
            "desc": new GameText("Dissecting_the_choccie_monsters_gives_a_deep_understanding_of..._wait_how_does_this_help?"),
            "reqFor50": 5,
            "requirement": new GameText("{_Digits_of_Choccie_Kills"),
            "icon": new GameText("y")
        }),
        new WeeklyTaskBase(24, <WeeklyTaskModel>{
            "desc": new GameText("Construction_is_a_lot_more_than_just_building,_it's_also_about_breaking_stuff..."),
            "reqFor50": 50,
            "requirement": new GameText("Construction_LV_of_{"),
            "icon": new GameText("z")
        })    
]
}
