import { GameText } from '../model/gameText';
import { TaskDescriptionModel } from '../model/taskDescriptionModel';

export class TaskDescriptionBase { constructor(public index: number, public data: TaskDescriptionModel) { } }



export const initTaskDescriptionRepo = () => {
    return [    
        new TaskDescriptionBase(0, <TaskDescriptionModel>{
            "name": new GameText("Faceless_Deathmachine"),
            "description": new GameText("Defeat_a_total_of_{_monsters._Thats_{_},_all_thanks_to_you!"),
            "x1": new GameText("broken_homes|more_widows|sad_children|grieving_families|life_insurance_claims|extra_gravestones|bitter_memories|steps_to_extinction|lives_cut_short|loot_rolls"),
            "x2": 5,
            "secondLine": new GameText("1|0|Was_it_worth_it?_All_that_bloodshed,_all_for_nothi--_oh_wow_thats_some_cool_loot!"),
            "thresholds": [
                2000,
                10000,
                20000,
                100000,
                500000,
                2000000,
                6000000,
                12000000,
                25000000,
                50000000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(1, <TaskDescriptionModel>{
            "name": new GameText("Just_One_More_Before_Bed"),
            "description": new GameText("Level_up_{_times._This_is_shared_between_all_characters,_as_is_every_other_task!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("1|0|Be_honest,_you_just_kept_playing_in_bed_from_your_phone_didn't_you"),
            "thresholds": [
                30,
                70,
                150,
                300,
                600,
                1200,
                2500,
                8000,
                15000,
                25000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(2, <TaskDescriptionModel>{
            "name": new GameText("Super_Explosive_Gameplay"),
            "description": new GameText("Claim_{_hours_of_AFK_gains."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("1|0|The_waiiiiiiiting_is_the_hardest_parrrt._Well,_and_the_everything_else_too."),
            "thresholds": [
                10,
                70,
                300,
                1000,
                2500,
                8000,
                20000,
                60000,
                140000,
                250000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(3, <TaskDescriptionModel>{
            "name": new GameText("Nakedknuckle_Boxing"),
            "description": new GameText("Defeat_{_}s_with_no_weapon_equipped._Must_be_done_actively,_ya_knob!"),
            "x1": new GameText("Bored_Bean|Slime|Carrotman|Gigafrog|Poop|Rat|Nutto|Amarok|Baba_Yaga|Dr_Defecaus"),
            "x2": 5,
            "secondLine": new GameText("2|1|This_quest_really_sounds_like_it'd_be_about_something_else,_doesn't_it."),
            "thresholds": [
                50,
                50,
                100,
                150,
                200,
                250,
                300,
                5,
                5,
                5
            ],
            "group": 0
        }),
        new TaskDescriptionBase(4, <TaskDescriptionModel>{
            "name": new GameText("Pack_Mule_Crafter"),
            "description": new GameText("Craft_{_different_Items._No_using_Storage_Chest,_leaving_town,_or_dropping_items!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("2|1|Imagine_even_thinking_about_possibly_using_the_Storage_Chest._Bah,_preposterous!"),
            "thresholds": [
                3,
                8,
                14,
                24,
                34,
                45,
                55,
                70,
                90,
                110
            ],
            "group": 0
        }),
        new TaskDescriptionBase(5, <TaskDescriptionModel>{
            "name": new GameText("Stamp_Coolection"),
            "description": new GameText("Upgrade_your_stamps_a_total_of_{_times._Dont_let_them_piggies_steal_'em_back!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("2|0|Wow_that's_a_dope_collection,_you_could_impress_people_IRL_with_it_I'm_sure!"),
            "thresholds": [
                15,
                40,
                150,
                300,
                500,
                800,
                1250,
                1800,
                3000,
                5000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(6, <TaskDescriptionModel>{
            "name": new GameText("Such_Rock_Very_Dog_Wow"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_Amarock_without_pooping_your_pants_IRL_out_of_fear!|Defeat_Amarock_5_times._That_first_one_didn't_count_I_wasn't_looking!|Defeat_Amarock_with_Boxing_Gloves_equipped_from_the_start_of_the_fight.|Defeat_Amarok_without_taking_ANY_damage._Not_a_single_hit,_not_even_one!|Defeat_Amarok_on_your_1st,_2nd,_3rd,_and_4th_player,_in_that_order!|Defeat_Amarok_on_Chaotic_mode.|Defeat_Amarok_on_Chaotic_mode,_without_equipping_a_weapon_or_helmet!|Kill_Amarok_on_Chaotic_mode_on_6_players._This_must_be_done_in_order!|Defeat_Amarok_on_Nightmare._Heh,_imagine_having_a_nightmare_about_pixel_art|Defeat_Amarok_on_Nightmare_with_no_Talent_Points_Spent._Star_Talents_are_fine."),
            "x2": 5,
            "secondLine": new GameText("2|1|The_Wolf_Golem_says_they_were_under_strict_command_to_steal_the_gem,_but_from_who..?"),
            "thresholds": [
                1,
                5,
                1,
                1,
                4,
                1,
                1,
                6,
                1,
                1
            ],
            "group": 0
        }),
        new TaskDescriptionBase(7, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Hunter"),
            "description": new GameText("Complete_{_Blunder_Hills_achievements,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText(""),
            "x2": 5,
            "secondLine": new GameText("2|0|Filler_lol"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 0
        }),
        new TaskDescriptionBase(8, <TaskDescriptionModel>{
            "name": new GameText("It's_a_me,_Regularigi!"),
            "description": new GameText("Defeat_{_Poops._Try_to_resist_your_urge_to_jump_on_them_though..."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(9, <TaskDescriptionModel>{
            "name": new GameText("Sayin'_yo_to_your_bro"),
            "description": new GameText("Say_hi_to_Funguy._Like..._literally_say_hi."),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(10, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_A"),
            "description": new GameText("Chop_{_oak_logs._Minigames_will_probably_make_this_easier!"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                250,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(11, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_B"),
            "description": new GameText("Chop_{_bleach_logs._Minigames_will_probably_make_this_easier!"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(12, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_C"),
            "description": new GameText("Chop_{_jungle_logs._Minigames_will_probably_make_this_easier!"),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(13, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_D"),
            "description": new GameText("Chop_{_forest_fibre_logs._Minigames_will_probably_make_this_easier!"),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(14, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_E"),
            "description": new GameText("Chop_{_toilet_logs._You_can_find_this_tree_somewhere_smelly!"),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                75,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(15, <TaskDescriptionModel>{
            "name": new GameText("Cant_stop_my_Chop_F"),
            "description": new GameText("Chop_{_veiny_logs._You_can_find_this_tree_somewhere_tree-y!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(16, <TaskDescriptionModel>{
            "name": new GameText("..._so_I_started_swingin_A"),
            "description": new GameText("Mine_{_copper_ores."),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(17, <TaskDescriptionModel>{
            "name": new GameText("..._so_I_started_swingin_B"),
            "description": new GameText("Mine_{_iron_ores."),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                125,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(18, <TaskDescriptionModel>{
            "name": new GameText("..._so_I_started_swingin_C"),
            "description": new GameText("Mine_{_gold_ores."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(19, <TaskDescriptionModel>{
            "name": new GameText("..._so_I_started_swingin_D"),
            "description": new GameText("Mine_{_platinum_ores."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(20, <TaskDescriptionModel>{
            "name": new GameText("Escapin'_the_'laws"),
            "description": new GameText("Save_the_Picnic_Stowaway_from_having_lunch_with_his_Inlaws"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(21, <TaskDescriptionModel>{
            "name": new GameText("Spiketrap_Strikeout"),
            "description": new GameText("Get_a_score_of_at_least_3_in_the_Spiketrap_Surprise_minigame."),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                3,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(22, <TaskDescriptionModel>{
            "name": new GameText("Lol_get_rekt_rocco_doggo"),
            "description": new GameText("Say_'sit_noob'_over_the_destroyed_rubble_of_a_very_big_bad_doggy"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(23, <TaskDescriptionModel>{
            "name": new GameText("Oh_no,_not_mikey!"),
            "description": new GameText("Sell_one_of_your_boss_keys_to_the_tiki_vendor_in_the_Forest_Villa_town."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(24, <TaskDescriptionModel>{
            "name": new GameText("Baboon_Yoda"),
            "description": new GameText("Gaze_upon_Bolby_Yoga..._or_is_it_Baba_Yo_Gabba_Gabba?_Just_go_see_the_House_Boss"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(25, <TaskDescriptionModel>{
            "name": new GameText("Pranking_the_prankster"),
            "description": new GameText("Drop_a_green_leaf_on_Stiltzcho."),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(26, <TaskDescriptionModel>{
            "name": new GameText("No_Purchase_Necessary"),
            "description": new GameText("Wear_a_Gem_Shop_hat._Or_say_in_chat_'Gimme_a_free_pass_Lava_or_Ill_rate_1_star'."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(27, <TaskDescriptionModel>{
            "name": new GameText("Here_Friend!"),
            "description": new GameText("Send_a_bonus_to_a_friend!_Easily_done_through_the_Friends_Tab_in_the_Codex!"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(28, <TaskDescriptionModel>{
            "name": new GameText("Best_Friend_Forever!"),
            "description": new GameText("Add_someone_to_your_friends_list!_Make_sure_to_enable_'2x_tap'_in_the_Options!"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(29, <TaskDescriptionModel>{
            "name": new GameText("Look_son,_a_legend!"),
            "description": new GameText("Double_tap_on_a_player_who_is_over_Lv._50!_Make_sure_to_enable_'2x_tap'_in_the_Options!"),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(30, <TaskDescriptionModel>{
            "name": new GameText("Statue_Simp"),
            "description": new GameText("Deposit_a_statue_because_I_told_you_to,_you_simp!_lol..._whats_a_simp_btw?"),
            "x1": new GameText("Blank420q"),
            "x2": 2,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(31, <TaskDescriptionModel>{
            "name": new GameText("Forge_Foreman_Grillin"),
            "description": new GameText("Grill_some_raw_iron_into_a_sizzlin_stack_of_25_Iron_Bars!_Juicy!"),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(32, <TaskDescriptionModel>{
            "name": new GameText("The_sun_burns_my_eyes!"),
            "description": new GameText("Craft_5_Farmer_Brims."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                5,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(33, <TaskDescriptionModel>{
            "name": new GameText("The_grass_ticles_my_feet!"),
            "description": new GameText("Craft_1_Flip_Flops."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(34, <TaskDescriptionModel>{
            "name": new GameText("The_thorns_cut_my_ankle!"),
            "description": new GameText("Craft_3_Torn_Jeans._Hopefully_it_isnt_their_right_ankle_being_scraped..."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                3,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(35, <TaskDescriptionModel>{
            "name": new GameText("The_wind_chills_my_body!"),
            "description": new GameText("Craft_4_Orange_Tee's,_better_make_them_Extra_Large_too."),
            "x1": new GameText("Blank420q"),
            "x2": 3,
            "secondLine": new GameText("0"),
            "thresholds": [
                4,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(36, <TaskDescriptionModel>{
            "name": new GameText("Road_to_Max_Damage"),
            "description": new GameText("Deal_{_damage_in_a_single_attack._Crit_damage_counts!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|The_most_damage_you've_ever_done_in_one_hit_is_{!"),
            "thresholds": [
                600,
                2000,
                6000,
                25000,
                50000,
                100000,
                200000,
                400000,
                750000,
                999999
            ],
            "group": 1
        }),
        new TaskDescriptionBase(37, <TaskDescriptionModel>{
            "name": new GameText("Investing_in..._bubbles?"),
            "description": new GameText("Reach_a_total_level_of_{_across_all_your_Alchemy_Bubbles._No,_vials_don't_count."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Ahahahaha,_it's_a_giraffe!!!"),
            "thresholds": [
                15,
                60,
                130,
                300,
                650,
                1200,
                2700,
                5000,
                10000,
                16000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(38, <TaskDescriptionModel>{
            "name": new GameText("Avast,_Bankruptcy_Ho!"),
            "description": new GameText("Buy_a_total_of_{_Golden_Dubloons._Ye_can_do_this_across_multiple_days,_arrgh!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Ye_thinks_ye_plundered_the_store,_but_ye_got_plundered_by_thar_store_arrgagagaga!"),
            "thresholds": [
                5,
                20,
                75,
                200,
                700,
                2200,
                6000,
                10000,
                25000,
                100000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(39, <TaskDescriptionModel>{
            "name": new GameText("Maximum_Efficiency"),
            "description": new GameText("Have_at_least_}_Skill_efficiency_in_{_different_skills_across_your_account."),
            "x1": new GameText("500|1500|3000|5000|10000|25000|50000|250000|1000000|5000000|10000000"),
            "x2": 11,
            "secondLine": new GameText("2|1|YouresoefficientIbetspacebars_wouldbeunnecessaryforyou!"),
            "thresholds": [
                2,
                2,
                3,
                3,
                4,
                4,
                5,
                5,
                6,
                6
            ],
            "group": 1
        }),
        new TaskDescriptionBase(40, <TaskDescriptionModel>{
            "name": new GameText("No_Time_to_Brews!"),
            "description": new GameText("Have_the_speed_of_your_4_Bubble_Cauldrons_add_up_to_at_least_{/hr."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|So_much_speed..._and_yet_so_few_bubbles_left_to_unlock_haha!"),
            "thresholds": [
                30,
                100,
                225,
                400,
                800,
                1500,
                6000,
                12000,
                50000,
                150000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(41, <TaskDescriptionModel>{
            "name": new GameText("The_Unstoppable_USPS"),
            "description": new GameText("Complete_a_total_of_{_Post_Office_Orders_across_all_companies."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Congrats!_Postboy_Pablob_has_decided_to_promote_you!_But_who_cares,_that_doesn't_affect_gameplay."),
            "thresholds": [
                10,
                25,
                50,
                75,
                110,
                180,
                275,
                500,
                750,
                1111
            ],
            "group": 1
        }),
        new TaskDescriptionBase(42, <TaskDescriptionModel>{
            "name": new GameText("Twilight_Tombstone"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_Efaunt_without_playing_his_ribs_like_a_xylophone,_tempting_as_it_may_be|Defeat_Efaunt_5_times..._no,_7_times.|Defeat_Efaunt_without_a_Helmet_and_Shirt.|Defeat_Efaunt_in_under_2_minutes|Defeat_Efaunt_on_6_players,_in_order_starting_with_the_1st.|Defeat_all_arms_of_Chaotic_Efaunt|Defeat_Chaotic_Efaunt_without_taking_any_damage|Defeat_Nightmare_Efaunt|Defeat_Nightmare_Efaunt_in_less_than_120_seconds|Defeat_Nightmare_Efaunt_with_no_helmet_or_weapon."),
            "x2": 10,
            "secondLine": new GameText("2|1|The_elephant_shakes_his_head,_saying_he_was_just_doing_as_'the_big_one'_instructed."),
            "thresholds": [
                1,
                7,
                1,
                1,
                6,
                1,
                1,
                1,
                1,
                1
            ],
            "group": 1
        }),
        new TaskDescriptionBase(43, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Cowboy"),
            "description": new GameText("Complete_{_Yum-Yum_Desert_achieves,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Filler_haha"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 1
        }),
        new TaskDescriptionBase(44, <TaskDescriptionModel>{
            "name": new GameText("Fishin_for_Fishies_A"),
            "description": new GameText("Reel_in_{_Goldfish._No,_theyre_not_smiling_back,_why_do_u_ask?"),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(45, <TaskDescriptionModel>{
            "name": new GameText("Fishin_for_Fishies_B"),
            "description": new GameText("Reel_in_{_Hermit_Cans._Mhmmmm,_oily!"),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(46, <TaskDescriptionModel>{
            "name": new GameText("Fishin_for_Fishies_C"),
            "description": new GameText("Reel_in_{_Jellyfish._Don't_use_their_tentacles_as_shoelaces!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(47, <TaskDescriptionModel>{
            "name": new GameText("Fishin_for_Fishies_D"),
            "description": new GameText("Reel_in_{_Bloaches._Go_on_then,_no_use_reading_any_longer!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                20,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(48, <TaskDescriptionModel>{
            "name": new GameText("Doing_the_Dev's_Job_A"),
            "description": new GameText("Catch_{_bugs,_specifically_Flies."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(49, <TaskDescriptionModel>{
            "name": new GameText("Doing_the_Dev's_Job_B"),
            "description": new GameText("Catch_{_bugs,_specifically_Butterflies."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(50, <TaskDescriptionModel>{
            "name": new GameText("Doing_the_Dev's_Job_C"),
            "description": new GameText("Catch_{_bugs,_specifically_Cereal."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(51, <TaskDescriptionModel>{
            "name": new GameText("Doing_the_Dev's_Job_D"),
            "description": new GameText("Catch_{_bugs,_specifically_Fruitflies."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(52, <TaskDescriptionModel>{
            "name": new GameText("Obol,_More_like_Garbo!"),
            "description": new GameText("Turn_{_Obols_into_fragments."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                2,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(53, <TaskDescriptionModel>{
            "name": new GameText("Well_Yes,_but_Actually_No"),
            "description": new GameText("Say_'Those_would_be_cool_crusade_bosses'_at_the_Sands_of_Time"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(54, <TaskDescriptionModel>{
            "name": new GameText("Lol_Gottem!"),
            "description": new GameText("Get_hit_by_the_desert_boss's_most_deadly_attack"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(55, <TaskDescriptionModel>{
            "name": new GameText("Into_the_Mix_You_Go!"),
            "description": new GameText("Drop_Bobjoepickle_into_the_Cauldron._Good_luck!"),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(56, <TaskDescriptionModel>{
            "name": new GameText("Lift_with_your_Back!"),
            "description": new GameText("Pick_up_{_Items._Also,_don't_lift_with_your_back_IRL,_only_in_game!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                300,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(57, <TaskDescriptionModel>{
            "name": new GameText("Take_a_Breather"),
            "description": new GameText("No_Daily_Task_today,_have_a_rest_day!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(58, <TaskDescriptionModel>{
            "name": new GameText("Pie_is_Better!"),
            "description": new GameText("Defeat_{_Crabcakes_actively."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(59, <TaskDescriptionModel>{
            "name": new GameText("I_am_the_High_Tide"),
            "description": new GameText("Defeat_{_Sandcastles_actively."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(60, <TaskDescriptionModel>{
            "name": new GameText("Boppin'_Spuds"),
            "description": new GameText("Defeat_{_Mashed_Potatos_actively."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(61, <TaskDescriptionModel>{
            "name": new GameText("Why_so_Salty?"),
            "description": new GameText("Refine_a_total_of_{_Salts_of_any_type."),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("1|0|As_long_as_you_remember_to_throw_it_over_your_left_shoulder_you'll_be_fine."),
            "thresholds": [
                25,
                150,
                600,
                2500,
                7000,
                25000,
                100000,
                200000,
                750000,
                2000000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(62, <TaskDescriptionModel>{
            "name": new GameText("Poof,_Cogone!"),
            "description": new GameText("Trash_a_total_of_{_Cogs._Er,_I_mean_crocs..._no,_I_did_mean_cogs."),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("1|0|The_cogs_are_gone!_At_least_all_the_ones_you_trashed._The_rest_are_still_there."),
            "thresholds": [
                10,
                40,
                120,
                250,
                500,
                1000,
                1650,
                2500,
                4500,
                8000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(63, <TaskDescriptionModel>{
            "name": new GameText("My_Shrines,_m'lord."),
            "description": new GameText("In_a_single_map,_have_the_total_lv_of_all_shrines_be_at_least_{"),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("1|1|My_shrines_aren't_even_half_the_LV_of_yours!_Please,_go_teach_mine_how_to_be_better."),
            "thresholds": [
                4,
                12,
                24,
                35,
                48,
                70,
                86,
                100,
                120,
                150
            ],
            "group": 2
        }),
        new TaskDescriptionBase(64, <TaskDescriptionModel>{
            "name": new GameText("Printer_go_Brrrr"),
            "description": new GameText("Print_a_total_of_{_resources._If_only_you_could_sample_gems..."),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("2|0|And_brrr_it_went,_all_through_the_night."),
            "thresholds": [
                5000,
                25000,
                100000,
                300000,
                1000000,
                2000000,
                5000000,
                15000000,
                40000000,
                100000000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(65, <TaskDescriptionModel>{
            "name": new GameText("The_True_TD_Wizard"),
            "description": new GameText("Have_your_'Best_Waves'_in_Worship_add_up_to_at_least_{"),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("2|0|Congratulations!!!_What,_what_are_you_looking_at?_I_was_talking_to_the_wizards..."),
            "thresholds": [
                25,
                40,
                70,
                100,
                130,
                170,
                220,
                280,
                370,
                500
            ],
            "group": 2
        }),
        new TaskDescriptionBase(66, <TaskDescriptionModel>{
            "name": new GameText("Come_'ere_Critters!"),
            "description": new GameText("Collect_a_total_of_{_Traps._+2%_shiny_chance_each_time_you_complete_this!_"),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("2|0|Remember_when_you_naively_placed_all_those_10_minute_traps?_Haha_good_times."),
            "thresholds": [
                10,
                50,
                200,
                500,
                1200,
                2000,
                4000,
                8000,
                15000,
                30000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(67, <TaskDescriptionModel>{
            "name": new GameText("Chill_Out_Big_Boy!"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_Chizoar_without_making_a_pun_about_how_'cool'_they_are.|Defeat_Chizoar_5_times._Like,_for_real_this_time,_just_5.|Defeat_Chizoar_without_a_helmet,_shirt,_or_pants.|Defeat_Chizoar_before_he_spawns_ice_orbs_a_2nd_time.|Defeat_Chizoar_on_8_players,_in_order_starting_with_the_1st.|Defeat_Chaotic_Chizoar|Defeat_Chaotic_Chizoar_without_taking_any_damage|Defeat_Nightmare_Chizoar|Defeat_Nightmare_Chizoar_before_he_spawns_ice_orbs_a_3rd_time.|Defeat_Nightmare_Chizoar_on_4_players,_in_order_starting_from_the_1st."),
            "x2": 17,
            "secondLine": new GameText("2|1|The_cloaked_figure_crumbles,_revealing_it_was_posessed_by_a_greater_power"),
            "thresholds": [
                1,
                5,
                1,
                1,
                8,
                1,
                1,
                1,
                1,
                4
            ],
            "group": 2
        }),
        new TaskDescriptionBase(68, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Inuit"),
            "description": new GameText("Complete_{_Frostbite_Tundra_achieves,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText("Blank420q"),
            "x2": 15,
            "secondLine": new GameText("2|0|There_snow_better_feeling_than_an_ice_fully_completed_achievement_list!"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 2
        }),
        new TaskDescriptionBase(69, <TaskDescriptionModel>{
            "name": new GameText("Critter_Collector_A"),
            "description": new GameText("Collect_{_Froge_from_a_trap._Just_don't_let_it_hop_away!"),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(70, <TaskDescriptionModel>{
            "name": new GameText("Critter_Collector_B"),
            "description": new GameText("Collect_{_scorpie_trap._Just_don't_let_it_sting_you_in_'that'_area!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(71, <TaskDescriptionModel>{
            "name": new GameText("Critter_Collector_C"),
            "description": new GameText("Collect_{_Mousey_from_a_trap._Just_don't_let_it_gross_you_out!"),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(72, <TaskDescriptionModel>{
            "name": new GameText("Critter_Collector_D"),
            "description": new GameText("Collect_{_Pingy_from_a_trap._Just_don't_let_it_ping_you_in_discord!"),
            "x1": new GameText("Blank420q"),
            "x2": 7,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(73, <TaskDescriptionModel>{
            "name": new GameText("Worship_my_Skill_A"),
            "description": new GameText("Defeat_{_Glublins_in_Tower_Defence._Good,_they're_ugly_anyway!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(74, <TaskDescriptionModel>{
            "name": new GameText("Worship_my_Skill_B"),
            "description": new GameText("Defeat_{_Moonmoons_in_Tower_Defence."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(75, <TaskDescriptionModel>{
            "name": new GameText("Worship_my_Skill_C"),
            "description": new GameText("Defeat_{_Nuttos_in_Tower_Defence."),
            "x1": new GameText("Blank420q"),
            "x2": 7,
            "secondLine": new GameText("0"),
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(76, <TaskDescriptionModel>{
            "name": new GameText("Worship_my_Skill_D"),
            "description": new GameText("Defeat_{_Snowmen_in_Tower_Defence."),
            "x1": new GameText("Blank420q"),
            "x2": 8,
            "secondLine": new GameText("0"),
            "thresholds": [
                60,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(77, <TaskDescriptionModel>{
            "name": new GameText("Cogs,_Crocs,_Clocks!"),
            "description": new GameText("Make_{_Cogs._You_can_make_them_in_Quick-ref_by_the_way!!"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                4,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(78, <TaskDescriptionModel>{
            "name": new GameText("Star_Spangled_Bookworm"),
            "description": new GameText("Checkout_'Star_Player'_Talent_for_any_class,_{_times."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(79, <TaskDescriptionModel>{
            "name": new GameText("Begone,_Skeleton!"),
            "description": new GameText("Defeat_{_Xylobones_in_the_Colosseum,_summoned_from_the_Skull_Rock."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                10,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(80, <TaskDescriptionModel>{
            "name": new GameText("Wizard_Boom_Boom_Pow"),
            "description": new GameText("Defeat_{_of_any_monster_in_Tower_Defence."),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                300,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(81, <TaskDescriptionModel>{
            "name": new GameText("LMNOP_Up_in_Here"),
            "description": new GameText("Say_'LMNOP_Gang'_next_to_anyone_whose_name_starts_with_L,M,N,O_or_P"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(82, <TaskDescriptionModel>{
            "name": new GameText("Dying_To_Refine"),
            "description": new GameText("Refine_any_salt._Yep,_super_painless,_right?"),
            "x1": new GameText("Blank420q"),
            "x2": 7,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(83, <TaskDescriptionModel>{
            "name": new GameText("But_they're_so_Cute!"),
            "description": new GameText("Defeat_{_Sheepies_actively"),
            "x1": new GameText("Blank420q"),
            "x2": 5,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(84, <TaskDescriptionModel>{
            "name": new GameText("You're_So_Hot!"),
            "description": new GameText("Melt_{_Bloques_actively._You_know,_like_defeat_them."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(85, <TaskDescriptionModel>{
            "name": new GameText("You_broke_my_Glasses!"),
            "description": new GameText("Defeat_{_Quenchies_actively."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(86, <TaskDescriptionModel>{
            "name": new GameText("Firing_Up_Le_Grill"),
            "description": new GameText("Have_{_Fire_when_finishing_a_recipe_in_a_kitchen."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|1|I_may_be_called_LavaFlame2,_but_you're_more_Fiery_than_me!"),
            "thresholds": [
                200,
                1000,
                6000,
                40000,
                200000,
                1000000,
                6000000,
                50000000,
                200000000,
                1750000000
            ],
            "group": 3
        }),
        new TaskDescriptionBase(87, <TaskDescriptionModel>{
            "name": new GameText("Dishin'_Out_Some_Meals"),
            "description": new GameText("Upgrade_Meal_}_to_Lv._{_within_the_Dinner_Menu!"),
            "x1": new GameText("Turkey_a_la_Thank|Salad|Garlic_Bread|Cabbage|Sawdust|Bunt_Cake|Mutton|Massive_Fig|Giant_Tomato|BillJackPepper"),
            "x2": 10,
            "secondLine": new GameText("1|1|All_that_meal_prep_and_it's_still_RAW!_PATHETIC!"),
            "thresholds": [
                2,
                5,
                7,
                10,
                14,
                17,
                20,
                23,
                27,
                30
            ],
            "group": 3
        }),
        new TaskDescriptionBase(88, <TaskDescriptionModel>{
            "name": new GameText("Cracking_Eggs"),
            "description": new GameText("Breed_a_}_Mob_{_times."),
            "x1": new GameText("Squirrel|Piggo|Mallay|Wild_Boar|Mecho_Mouse|Choccie|Cool_Bird|Chippy|Panda|Hedgehog"),
            "x2": 10,
            "secondLine": new GameText("1|1|I_tell_u_hwat_that_right_thers_quite_the_animal_farm_ya_got_pardner!"),
            "thresholds": [
                5,
                10,
                30,
                50,
                100,
                150,
                200,
                400,
                600,
                1500
            ],
            "group": 3
        }),
        new TaskDescriptionBase(89, <TaskDescriptionModel>{
            "name": new GameText("Mob_Bullet_Bursting"),
            "description": new GameText("Deal_{_dmg_in_a_Mob_Battle_within_a_5sec_timeframe."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|1|Wow_that_was_a_KILLER_team_you_used_just_now!"),
            "thresholds": [
                200,
                1250,
                4000,
                15000,
                80000,
                400000,
                2500000,
                10000000,
                75000000,
                300000000
            ],
            "group": 3
        }),
        new TaskDescriptionBase(90, <TaskDescriptionModel>{
            "name": new GameText("Light_'em_Up_Up_Up"),
            "description": new GameText("Light_up_{_lab_features_at_the_same_time._Bonuses_and_jewels_both_count!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|IM_ON_FIIIIIIIREEE!!!!"),
            "thresholds": [
                4,
                8,
                12,
                16,
                21,
                26,
                32,
                35,
                37,
                42
            ],
            "group": 3
        }),
        new TaskDescriptionBase(91, <TaskDescriptionModel>{
            "name": new GameText("Consolidating_Chips"),
            "description": new GameText("Equip_{_chips_across_all_players_in_the_Lab._Gonna_need_some_lab_levels_for_this"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|So_many_chips,_so_little_space..."),
            "thresholds": [
                4,
                9,
                15,
                20,
                26,
                32,
                40,
                50,
                60,
                70
            ],
            "group": 3
        }),
        new TaskDescriptionBase(92, <TaskDescriptionModel>{
            "name": new GameText("Begone_Troll!"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_the_Massive_Troll._He's_the_one_who_trolled_you_a_while_back...|Succeed_at_20_of_the_Troll's_mindgames,_aka_when_he_lets_you_hit_him|Defeat_the_Massive_Troll_without_failing_a_single_Mindgame._He_heals_when_you_fail_one.|Defeat_the_Troll_on_5_players,_in_order,_starting_with_the_1st|Kill_the_Chaotic_Massive_Troll,_or_CMT_for_short,_or_Chaotical_Massiveie_Trolle_for_long|Kill_Chaotic_Massive_Troll_on_6_players,_starting_with_the_1st.|Kill_Chaotic_Massive_Troll_within_the_first_10_mindgames|Defeat_the_Nightmare_Massive_Troll,_or_Nightmare_Massive_T_for_short|Defeat_Nightmare_Troll_on_10_players,_in_order_from_the_1st|Defeat_Nightmare_Troll_within_5_mindgames,_equipping_the_red_boxing_gloves"),
            "x2": 10,
            "secondLine": new GameText("2|1|The_troll_obviously_isn't_dying_despite_insisting_he_is..._very_suspicious..."),
            "thresholds": [
                1,
                20,
                1,
                5,
                1,
                6,
                1,
                1,
                10,
                1
            ],
            "group": 3
        }),
        new TaskDescriptionBase(93, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Astronaut"),
            "description": new GameText("Complete_{_Hyperion_Nebula_achieves,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Filler_haha"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 3
        }),
        new TaskDescriptionBase(94, <TaskDescriptionModel>{
            "name": new GameText("Cracked_Crystals"),
            "description": new GameText("Defeat_{_Crystal_monster_from_any_world."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 3
        }),
        new TaskDescriptionBase(95, <TaskDescriptionModel>{
            "name": new GameText("Miniboss_Masher"),
            "description": new GameText("Defeat_{_Miniboss_from_any_world."),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 3
        }),
        new TaskDescriptionBase(96, <TaskDescriptionModel>{
            "name": new GameText("Sailin'_Round_Town"),
            "description": new GameText("Travel_a_total_of_{m_in_sailing."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Now_do_you_understand,_that_the_singular_piece_isn't_fake???"),
            "thresholds": [
                100,
                1000,
                5000,
                50000,
                500000,
                2500000,
                20000000,
                100000000,
                400000000,
                2000000000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(97, <TaskDescriptionModel>{
            "name": new GameText("Decked_out_Decks"),
            "description": new GameText("Upgrade_your_boats_{_times._In_other_words,_the_Lv_of_all_your_boats_combined."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Thems_some_fiiiine_lookin'_boats!_I_guess_you_really_are_the_captian_now!"),
            "thresholds": [
                20,
                160,
                360,
                640,
                1000,
                1440,
                2000,
                2750,
                3600,
                5000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(98, <TaskDescriptionModel>{
            "name": new GameText("Divinilicious_Licks"),
            "description": new GameText("Have_the_total_Divinity_LV_of_all_your_characters_add_up_to_{"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|If_Idleoneers_could_draw,_they'd_draw_their_gods_in_their_image."),
            "thresholds": [
                25,
                60,
                100,
                150,
                225,
                300,
                450,
                600,
                750,
                900
            ],
            "group": 4
        }),
        new TaskDescriptionBase(99, <TaskDescriptionModel>{
            "name": new GameText("Truly_Riveting_Gaming"),
            "description": new GameText("Pick_a_total_of_{_plants_in_gaming."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Wow!_You_should_go_wishlist_IdleOn_Gardening_Deluxe,_my_next_spinoff_game!_Haha_jk,_unless...?"),
            "thresholds": [
                25,
                100,
                200,
                500,
                2000,
                7500,
                15000,
                25000,
                75000,
                200000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(100, <TaskDescriptionModel>{
            "name": new GameText("Now_I_Aint_Sayin_You_A..."),
            "description": new GameText("Get_A_Gold_Nugget_Multi_of_at_least_{x."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|You're_quite_the_Digger_mate!_But_u_don't_hang_'round_no_broken_spade..."),
            "thresholds": [
                10,
                100,
                500,
                2500,
                10000,
                25000,
                50000,
                100000,
                200000,
                999999
            ],
            "group": 4
        }),
        new TaskDescriptionBase(101, <TaskDescriptionModel>{
            "name": new GameText("Slab_of_Legend"),
            "description": new GameText("Find_a_total_of_{_items_in_the_Slab."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|You_found_EVERYTHING!_Well,_everything_until_I_add_more_hehe!"),
            "thresholds": [
                500,
                600,
                700,
                800,
                900,
                1000,
                1100,
                1200,
                1300,
                1405
            ],
            "group": 4
        }),
        new TaskDescriptionBase(102, <TaskDescriptionModel>{
            "name": new GameText("Cracking_The_Kruk!"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_the_evil_KattleKruk_Divinity_from_within_his_Volcano|Defeat_Kattlekruk_without_letting_moles_heal_him_more_than_5_times|Defeat_Kattlekruk_on_6_players,_in_order,_starting_with_the_1st|Kill_Chaotic_Kattlekruk.|Kill_Chaotic_Kattlekruk_without_letting_moles_heal_more_than_3_times.|Defeat_Chaotic_Kattlekruk_within_30_seconds_of_entering.|Defeat_Chaotic_Kattlekruk_on_7_players,_in_order_from_the_1st|Defeat_Nightmare_Kattlekruk,_the_scariest_boss_of_all_time.|Defeat_Nightmare_Kattlekruk_before_he_heals_even_once_from_moles|Defeat_Nightmare_Kattlekruk_on_10_players,_in_order_from_the_1st"),
            "x2": 10,
            "secondLine": new GameText("2|1|Kattlekruk's_demeanor_gives_you_the_feeling_there_are_powers_greater_than_the_Gods"),
            "thresholds": [
                1,
                1,
                6,
                1,
                1,
                1,
                7,
                1,
                1,
                10
            ],
            "group": 4
        }),
        new TaskDescriptionBase(103, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Promethean"),
            "description": new GameText("Complete_{_Smolderin_Plateau_achieves,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Filler_haha"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 4
        }),
        new TaskDescriptionBase(104, <TaskDescriptionModel>{
            "name": new GameText("Nope"),
            "description": new GameText("You_have_enough_daily_stuff_already._Go_do_the_other_world's_daily_task!"),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 4
        }),
        new TaskDescriptionBase(105, <TaskDescriptionModel>{
            "name": new GameText("Nuh_uh"),
            "description": new GameText("Seriously,_you_don't_need_more_daily_stuff_to_do._I_wont_let_you."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 4
        }),
        new TaskDescriptionBase(106, <TaskDescriptionModel>{
            "name": new GameText("Crop_Numbah"),
            "description": new GameText("Have_a_total_of_{_digits_across_all_crops_owned,_so_813_apples_is_+3_digits"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Thats_a_LOT_of_crops..._yea_best_I_can_give_is_4_magic_beans."),
            "thresholds": [
                30,
                60,
                120,
                180,
                250,
                350,
                500,
                750,
                1000,
                1400
            ],
            "group": 5
        }),
        new TaskDescriptionBase(107, <TaskDescriptionModel>{
            "name": new GameText("OG,_Oh_Geez"),
            "description": new GameText("Overgrow_your_crops_a_total_of_{_times."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Oh_Geez..._you_lost_so_much_gains_by_waiting_for_1024x_all_those_times!"),
            "thresholds": [
                100,
                300,
                1000,
                2500,
                5000,
                10000,
                25000,
                50000,
                100000,
                250000
            ],
            "group": 5
        }),
        new TaskDescriptionBase(108, <TaskDescriptionModel>{
            "name": new GameText("Peak_Sneak"),
            "description": new GameText("Have_at_least_one_Ninja_Twin_with_a_Sneaking_LV_of_{"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Woah_impressive,_when_did_you_finish_this?_I_didn't_even_notice..."),
            "thresholds": [
                20,
                30,
                50,
                75,
                100,
                120,
                140,
                160,
                180,
                210
            ],
            "group": 5
        }),
        new TaskDescriptionBase(109, <TaskDescriptionModel>{
            "name": new GameText("Gold's_Charm"),
            "description": new GameText("Have_the_total_+LV_of_all_your_best_Gold_Charms_in_Sneaking_add_up_to_{"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|All_those_LVs_and_you_still_want_more,_when_will_it_be_enough?"),
            "thresholds": [
                20,
                50,
                100,
                150,
                200,
                250,
                300,
                350,
                400,
                500
            ],
            "group": 5
        }),
        new TaskDescriptionBase(110, <TaskDescriptionModel>{
            "name": new GameText("Essential_Digits"),
            "description": new GameText("Have_a_total_of_{_digits_across_all_essence_owned_within_Summoning."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Essentially_speaking,_you_have_a_lot_of_unspent_essence."),
            "thresholds": [
                4,
                10,
                15,
                20,
                30,
                45,
                60,
                80,
                100,
                125
            ],
            "group": 5
        }),
        new TaskDescriptionBase(111, <TaskDescriptionModel>{
            "name": new GameText("I'll_Take_It"),
            "description": new GameText("Find_{_items_while_sneaking_around."),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|You_stole_all_those_items._Hope_you're_proud..._oh_you_are?_Well_good!"),
            "thresholds": [
                10,
                25,
                100,
                250,
                500,
                1000,
                2000,
                3500,
                7500,
                15000
            ],
            "group": 5
        }),
        new TaskDescriptionBase(112, <TaskDescriptionModel>{
            "name": new GameText("Pillaging_The_Emperor!"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_the_Emperor_on_his_own_sacred_Castle_Grounds|Reach_Showdown_3_by_defeating_the_Emperor_twice|Defeat_the_Emperor_on_3_players,_in_order,_starting_with_the_1st|Reach_Showdown_5_by_defeating_the_Emperor_twice.|Reach_Showdown_10_by_defeating_the_Emperor_nine_times.|Reach_Showdown_15_by_defeating_the_Emperor_fourteen_times.|Reach_Showdown_21_by_defeating_the_Emperor_twenty_times|Reach_Showdown_50_by_defeating_the_Emperor_fourty_nine_times|Reach_Showdown_75_by_defeating_the_Emperor_seventy_four_times|Reach_Showdown_100_by_defeating_the_Emperor_ninety_nine_times"),
            "x2": 10,
            "secondLine": new GameText("2|1|Kattlekruk's_demeanor_gives_you_the_feeling_there_are_powers_greater_than_the_Gods"),
            "thresholds": [
                1,
                1,
                3,
                1,
                1,
                1,
                1,
                1,
                1,
                1
            ],
            "group": 5
        }),
        new TaskDescriptionBase(113, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Theist"),
            "description": new GameText("Complete_{_Spirited_Valley_achieves,_accessed_with_that_button_in_the_top_left!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Filler_haha"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 5
        }),
        new TaskDescriptionBase(114, <TaskDescriptionModel>{
            "name": new GameText("Nope"),
            "description": new GameText("You_have_enough_daily_stuff_already._Go_do_the_other_world's_daily_task!"),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 5
        }),
        new TaskDescriptionBase(115, <TaskDescriptionModel>{
            "name": new GameText("Nuh_uh"),
            "description": new GameText("Seriously,_you_don't_need_more_daily_stuff_to_do._I_wont_let_you."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 5
        }),
        new TaskDescriptionBase(116, <TaskDescriptionModel>{
            "name": new GameText("Marathon_Delver"),
            "description": new GameText("Use_up_{_or_more_Stamina_in_a_single_Spelunking_Delve"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Ok,_now_go_use_up_IRL_Stamina_on_a_real_marathon!"),
            "thresholds": [
                100,
                500,
                3100,
                8000,
                20000,
                40000,
                80000,
                150000,
                250000,
                500000
            ],
            "group": 6
        }),
        new TaskDescriptionBase(117, <TaskDescriptionModel>{
            "name": new GameText("Record_Depths"),
            "description": new GameText("Have_a_total_Best_Depth_of_{_across_all_tunnels,_including_Manic_Mode!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Quit_while_you're_ahead..._or,_below?_I_guess?"),
            "thresholds": [
                50,
                300,
                1000,
                2500,
                5000,
                10000,
                25000,
                50000,
                100000,
                10000
            ],
            "group": 6
        }),
        new TaskDescriptionBase(118, <TaskDescriptionModel>{
            "name": new GameText("Minehead_1HKO"),
            "description": new GameText("Deal_{_Damage_in_a_single_round_of_Minehead's_Depth_Charge!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Aw_shucks,_I_knew_you_liked_minehead_all_along!"),
            "thresholds": [
                5000,
                20000,
                100000,
                500000,
                2500000,
                10000000,
                50000000,
                250000000,
                1000000000,
                2000000000
            ],
            "group": 6
        }),
        new TaskDescriptionBase(119, <TaskDescriptionModel>{
            "name": new GameText("Smarti_Sushi"),
            "description": new GameText("Reach_a_total_Knowledge_LV_across_all_your_Sushi_of_{"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|It's_not_real_knowledge_ya_know,_it's_just_pixellated_sushi."),
            "thresholds": [
                100,
                200,
                300,
                500,
                750,
                1000,
                1300,
                1600,
                2000,
                2500
            ],
            "group": 6
        }),
        new TaskDescriptionBase(120, <TaskDescriptionModel>{
            "name": new GameText("Undisclosed_Task"),
            "description": new GameText("To_be_revealed_in_World_7_Part_3!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|Essentially_speaking,_you_have_a_lot_of_unspent_essence."),
            "thresholds": [
                4,
                10,
                15,
                20,
                30,
                45,
                60,
                80,
                100,
                125
            ],
            "group": 6
        }),
        new TaskDescriptionBase(121, <TaskDescriptionModel>{
            "name": new GameText("Undisclosed_Task"),
            "description": new GameText("To_be_revealed_in_World_7_Part_3!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("1|0|You_stole_all_those_items._Hope_you're_proud..._oh_you_are?_Well_good!"),
            "thresholds": [
                10,
                25,
                100,
                250,
                500,
                1000,
                2000,
                3500,
                7500,
                15000
            ],
            "group": 6
        }),
        new TaskDescriptionBase(122, <TaskDescriptionModel>{
            "name": new GameText("Sinking_the_Nautilus!"),
            "description": new GameText("}"),
            "x1": new GameText("Defeat_the_World_7_boss!|Reach_Showdown_3_by_defeating_the_Emperor_twice|Defeat_the_Emperor_on_3_players,_in_order,_starting_with_the_1st|Reach_Showdown_5_by_defeating_the_Emperor_twice.|Reach_Showdown_10_by_defeating_the_Emperor_nine_times.|Reach_Showdown_15_by_defeating_the_Emperor_fourteen_times.|Reach_Showdown_21_by_defeating_the_Emperor_twenty_times|Reach_Showdown_50_by_defeating_the_Emperor_fourty_nine_times|Reach_Showdown_75_by_defeating_the_Emperor_seventy_four_times|Reach_Showdown_100_by_defeating_the_Emperor_ninety_nine_times"),
            "x2": 10,
            "secondLine": new GameText("2|1|Kattlekruk's_demeanor_gives_you_the_feeling_there_are_powers_greater_than_the_Gods"),
            "thresholds": [
                1,
                1,
                3,
                1,
                1,
                1,
                1,
                1,
                1,
                1
            ],
            "group": 6
        }),
        new TaskDescriptionBase(123, <TaskDescriptionModel>{
            "name": new GameText("Achievement_Diver"),
            "description": new GameText("Complete_{_Shimmerfin_Achievements,_not_that_you_can_yet!"),
            "x1": new GameText("Blank420q"),
            "x2": 10,
            "secondLine": new GameText("2|0|Filler_haha"),
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 6
        }),
        new TaskDescriptionBase(124, <TaskDescriptionModel>{
            "name": new GameText("Nope"),
            "description": new GameText("You_have_enough_daily_stuff_already._Go_do_the_other_world's_daily_task!"),
            "x1": new GameText("Blank420q"),
            "x2": 6,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 6
        }),
        new TaskDescriptionBase(125, <TaskDescriptionModel>{
            "name": new GameText("Nuh_uh"),
            "description": new GameText("Seriously,_you_don't_need_more_daily_stuff_to_do._I_wont_let_you."),
            "x1": new GameText("Blank420q"),
            "x2": 4,
            "secondLine": new GameText("0"),
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 6
        })    
]
}
