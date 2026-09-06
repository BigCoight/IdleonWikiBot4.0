import { GameText } from '../model/gameText';
import { OccurrenceModel } from '../model/occurrenceModel';

export class OccurrenceBase { constructor(public index: number, public data: OccurrenceModel) { } }



export const initOccurrenceRepo = () => {
    return [    
        new OccurrenceBase(0, <OccurrenceModel>{
            "name": new GameText("Bored_Tree"),
            "x1": 1,
            "x2": 14,
            "x3": 553,
            "x4": 484,
            "x5": 1,
            "x6": 1,
            "description": new GameText("Found_in_World_1,_where_boredom_meets_bean")
        }),
        new OccurrenceBase(1, <OccurrenceModel>{
            "name": new GameText("Shopping_Oyseter"),
            "x1": 3,
            "x2": 300,
            "x3": 1462,
            "x4": 795,
            "x5": 2,
            "x6": 30,
            "description": new GameText("Found_in_World_7_town,_inscribed_with_a_four_letter_word")
        }),
        new OccurrenceBase(2, <OccurrenceModel>{
            "name": new GameText("Bridge_Plank"),
            "x1": 5,
            "x2": 51,
            "x3": 658,
            "x4": 342,
            "x5": 3,
            "x6": 50,
            "description": new GameText("Found_in_World_2,_the_only_wood_pieces_east_of_the_Town")
        }),
        new OccurrenceBase(3, <OccurrenceModel>{
            "name": new GameText("Carrot_Patch"),
            "x1": 6,
            "x2": 24,
            "x3": 1173,
            "x4": 355,
            "x5": 4,
            "x6": 60,
            "description": new GameText("Found_in_World_1,_they_grow_long_and_orange_with_a_tuft_of_green")
        }),
        new OccurrenceBase(4, <OccurrenceModel>{
            "name": new GameText("Salty_Seawebs"),
            "x1": 8,
            "x2": 301,
            "x3": 993,
            "x4": 708,
            "x5": 5,
            "x6": 70,
            "description": new GameText("Found_in_World_7,_spun_in_a_cave_by_a_spider_you'll_never_see")
        }),
        new OccurrenceBase(5, <OccurrenceModel>{
            "name": new GameText("Dogbone_Tombstone"),
            "x1": 10,
            "x2": 27,
            "x3": 551,
            "x4": 337,
            "x5": 6,
            "x6": 75,
            "description": new GameText("Found_in_World_1,_the_final_resting_place_of_a_poor_villager")
        }),
        new OccurrenceBase(6, <OccurrenceModel>{
            "name": new GameText("Ominous_Signage"),
            "x1": 11,
            "x2": 19,
            "x3": 46,
            "x4": 632,
            "x5": 8,
            "x6": 80,
            "description": new GameText("Found_in_World_1,_pointing_you_in_the_right_direction_to_find_Amarok")
        }),
        new OccurrenceBase(7, <OccurrenceModel>{
            "name": new GameText("Canyon_Pointerino"),
            "x1": 13,
            "x2": 59,
            "x3": 611,
            "x4": 458,
            "x5": 5,
            "x6": 82,
            "description": new GameText("Found_in_World_2,_one_of_many_arrows_leading_you_to_a_secret_platform")
        }),
        new OccurrenceBase(8, <OccurrenceModel>{
            "name": new GameText("Corange_Coral"),
            "x1": 15,
            "x2": 302,
            "x3": 1325,
            "x4": 406,
            "x5": 5,
            "x6": 85,
            "description": new GameText("Found_in_World_7,_growing_among_the_doodlefish")
        }),
        new OccurrenceBase(9, <OccurrenceModel>{
            "name": new GameText("Oasis_Erosion"),
            "x1": 17,
            "x2": 73,
            "x3": 585,
            "x4": 415,
            "x5": 5,
            "x6": 90,
            "description": new GameText("Found_in_World_2,_these_waters_are_home_of_the_much_beloved_Poppy")
        }),
        new OccurrenceBase(10, <OccurrenceModel>{
            "name": new GameText("Barnacle_Brothers"),
            "x1": 20,
            "x2": 304,
            "x3": 298,
            "x4": 581,
            "x5": 5,
            "x6": 92,
            "description": new GameText("Found_in_World_7,_covered_in_a_sludge_of_either_snail_or_slug_origin")
        }),
        new OccurrenceBase(11, <OccurrenceModel>{
            "name": new GameText("Green_Shallowrock"),
            "x1": 22,
            "x2": 303,
            "x3": 278,
            "x4": 661,
            "x5": 5,
            "x6": 93,
            "description": new GameText("Found_in_World_7,_growing_among_the_seaweed_and_stubble_of_the_shallow_waters")
        }),
        new OccurrenceBase(12, <OccurrenceModel>{
            "name": new GameText("Broken_Spacerocks"),
            "x1": 24,
            "x2": 154,
            "x3": 450,
            "x4": 199,
            "x5": 5,
            "x6": 93,
            "description": new GameText("Found_in_World_4,_the_only_broken_platform_among_many_walkable_ones")
        }),
        new OccurrenceBase(13, <OccurrenceModel>{
            "name": new GameText("Meenie_Cactus"),
            "x1": 27,
            "x2": 69,
            "x3": 102,
            "x4": 335,
            "x5": 5,
            "x6": 94,
            "description": new GameText("Found_in_World_2,_next_to_the_tomb_of_the_late_great_King")
        }),
        new OccurrenceBase(14, <OccurrenceModel>{
            "name": new GameText("Coraltree_Branch"),
            "x1": 30,
            "x2": 305,
            "x3": 155,
            "x4": 345,
            "x5": 5,
            "x6": 95,
            "description": new GameText("Found_in_World_7,_growing_unbelieveably_larger_than_any_other_coral")
        }),
        new OccurrenceBase(15, <OccurrenceModel>{
            "name": new GameText("Useless_Anchor"),
            "x1": 31,
            "x2": 61,
            "x3": 590,
            "x4": 169,
            "x5": 5,
            "x6": 95,
            "description": new GameText("Found_in_World_2,_sitting_atop_the_board_while_yearning_to_be_below_the_waves")
        }),
        new OccurrenceBase(16, <OccurrenceModel>{
            "name": new GameText("Oboe_Coral_Trio"),
            "x1": 34,
            "x2": 308,
            "x3": 1117,
            "x4": 744,
            "x5": 5,
            "x6": 96,
            "description": new GameText("Found_in_World_7,_half_way_up_your_climb_to_Pinpoint_Summit")
        }),
        new OccurrenceBase(17, <OccurrenceModel>{
            "name": new GameText("Spadespire"),
            "x1": 37,
            "x2": 70,
            "x3": 670,
            "x4": 563,
            "x5": 5,
            "x6": 96,
            "description": new GameText("Found_in_World_2,_at_the_enterance_of_Snakenhotep's_Crypt")
        }),
        new OccurrenceBase(18, <OccurrenceModel>{
            "name": new GameText("Seaswept_Ruins"),
            "x1": 40,
            "x2": 307,
            "x3": 316,
            "x4": 173,
            "x5": 5,
            "x6": 97,
            "description": new GameText("Found_in_World_7,_sitting_crumbled_and_defeated_under_the_watchful_gaze_of_Billroy")
        }),
        new OccurrenceBase(19, <OccurrenceModel>{
            "name": new GameText("Tetrino_Stones"),
            "x1": 42,
            "x2": 65,
            "x3": 1061,
            "x4": 200,
            "x5": 5,
            "x6": 97,
            "description": new GameText("Found_in_World_2,_gaming_scholars_still_debate_these_which_sit_atop_the_pyramid")
        }),
        new OccurrenceBase(20, <OccurrenceModel>{
            "name": new GameText("Stalagtite"),
            "x1": 45,
            "x2": 118,
            "x3": 696,
            "x4": 159,
            "x5": 5,
            "x6": 97,
            "description": new GameText("Found_in_World_3,_tucked_away_in_an_igloo_where_nobody_goes_no_more")
        }),
        new OccurrenceBase(21, <OccurrenceModel>{
            "name": new GameText("OG_Secret_Rock"),
            "x1": 48,
            "x2": 64,
            "x3": 222,
            "x4": 577,
            "x5": 5,
            "x6": 98,
            "description": new GameText("Found_in_World_2,_it's_the_only_rock_that_just_feels_out_of_place")
        }),
        new OccurrenceBase(22, <OccurrenceModel>{
            "name": new GameText("Happy_Piggy"),
            "x1": 50,
            "x2": 157,
            "x3": 476,
            "x4": 249,
            "x5": 5,
            "x6": 98,
            "description": new GameText("Found_in_World_4,_where_the_party_never_ends")
        }),
        new OccurrenceBase(23, <OccurrenceModel>{
            "name": new GameText("Treeception"),
            "x1": 52,
            "x2": 18,
            "x3": 327,
            "x4": 508,
            "x5": 5,
            "x6": 99,
            "description": new GameText("Found_in_World_1,_you'll_find_this_tree_within,_well,_another_tree")
        }),
        new OccurrenceBase(24, <OccurrenceModel>{
            "name": new GameText("Keymaster"),
            "x1": 55,
            "x2": 12,
            "x3": 729,
            "x4": 797,
            "x5": 5,
            "x6": 100,
            "description": new GameText("Found_in_World_1,_they're_the_long_forgotten_character_of_a_long_forgotten_game")
        }),
        new OccurrenceBase(25, <OccurrenceModel>{
            "name": new GameText("Space_Drip"),
            "x1": 57,
            "x2": 159,
            "x3": 1297,
            "x4": 267,
            "x5": 5,
            "x6": 100,
            "description": new GameText("Found_in_World_4,_flowing_from_one_region_into_another")
        }),
        new OccurrenceBase(26, <OccurrenceModel>{
            "name": new GameText("Coralcave_Coral"),
            "x1": 60,
            "x2": 311,
            "x3": 1278,
            "x4": 447,
            "x5": 5,
            "x6": 100,
            "description": new GameText("Found_in_World_7,_at_the_outskirts_of_a_crustacean_kingdom")
        }),
        new OccurrenceBase(27, <OccurrenceModel>{
            "name": new GameText("Unblinking_Eye"),
            "x1": 63,
            "x2": 163,
            "x3": 453,
            "x4": 410,
            "x5": 5,
            "x6": 100,
            "description": new GameText("Found_in_World_4,_with_a_gaze_that's_unbreakable_and_unmistakable")
        }),
        new OccurrenceBase(28, <OccurrenceModel>{
            "name": new GameText("Monster_Decoy"),
            "x1": 66,
            "x2": 315,
            "x3": 604,
            "x4": 365,
            "x5": 5,
            "x6": 101,
            "description": new GameText("Found_in_World_7,_it_looks_like_a_monster_but_aint_no_monster_of_mine")
        }),
        new OccurrenceBase(29, <OccurrenceModel>{
            "name": new GameText("Standard_Stump"),
            "x1": 70,
            "x2": 16,
            "x3": 271,
            "x4": 366,
            "x5": 5,
            "x6": 101,
            "description": new GameText("Found_in_World_1,_surrounded_by_sludge_and_slime")
        }),
        new OccurrenceBase(30, <OccurrenceModel>{
            "name": new GameText("Big_Ol_Reef"),
            "x1": 72,
            "x2": 309,
            "x3": 320,
            "x4": 892,
            "x5": 5,
            "x6": 101,
            "description": new GameText("Found_in_World_7,_sitting_off_to_the_left_on_your_final_steps_to_the_Summit")
        }),
        new OccurrenceBase(31, <OccurrenceModel>{
            "name": new GameText("Oasis_Palm"),
            "x1": 74,
            "x2": 53,
            "x3": 500,
            "x4": 222,
            "x5": 5,
            "x6": 101,
            "description": new GameText("Found_in_World_2,_the_oasis_sitting_just_beyond_it's_palmy_leaves")
        }),
        new OccurrenceBase(32, <OccurrenceModel>{
            "name": new GameText("Stalagmite"),
            "x1": 76,
            "x2": 110,
            "x3": 749,
            "x4": 570,
            "x5": 5,
            "x6": 102,
            "description": new GameText("Found_in_World_3,_clear_as_glass_and_cold_as_ice")
        }),
        new OccurrenceBase(33, <OccurrenceModel>{
            "name": new GameText("Rope_Lamp"),
            "x1": 78,
            "x2": 62,
            "x3": 233,
            "x4": 256,
            "x5": 5,
            "x6": 102,
            "description": new GameText("Found_in_World_2,_lighting_the_way_and_holding_the_path_further_into_the_desert")
        }),
        new OccurrenceBase(34, <OccurrenceModel>{
            "name": new GameText("Unremarkable_Rock"),
            "x1": 80,
            "x2": 312,
            "x3": 500,
            "x4": 783,
            "x5": 5,
            "x6": 102,
            "description": new GameText("Found_in_World_7,_surrounded_by_what_was_once_the_most_fearsome_foe_in_the_ocean")
        }),
        new OccurrenceBase(35, <OccurrenceModel>{
            "name": new GameText("Standard_Mine"),
            "x1": 82,
            "x2": 316,
            "x3": 439,
            "x4": 481,
            "x5": 5,
            "x6": 103,
            "description": new GameText("Found_in_World_7,_just_one_floating_disaster_waiting_to_happen")
        }),
        new OccurrenceBase(36, <OccurrenceModel>{
            "name": new GameText("Ancient_Chainrope"),
            "x1": 84,
            "x2": 11,
            "x3": 544,
            "x4": 543,
            "x5": 5,
            "x6": 103,
            "description": new GameText("Found_in_World_1,_it_leads_down_to_a_path_that_never_existed")
        }),
        new OccurrenceBase(37, <OccurrenceModel>{
            "name": new GameText("Birchtree_Bitty"),
            "x1": 87,
            "x2": 17,
            "x3": 496,
            "x4": 260,
            "x5": 5,
            "x6": 104,
            "description": new GameText("Found_in_World_1,_where_houses_walk")
        }),
        new OccurrenceBase(38, <OccurrenceModel>{
            "name": new GameText("Unreachable_Grate"),
            "x1": 90,
            "x2": 15,
            "x3": 843,
            "x4": 966,
            "x5": 5,
            "x6": 104,
            "description": new GameText("Found_in_World_1,_just_a_few_dirty_bars_that'll_never_be_broken")
        }),
        new OccurrenceBase(39, <OccurrenceModel>{
            "name": new GameText("Genuine_Deadwood"),
            "x1": 92,
            "x2": 26,
            "x3": 223,
            "x4": 341,
            "x5": 5,
            "x6": 104,
            "description": new GameText("Found_in_World_1,_it_twists_and_turns_looking_for_even_a_slimmer_of_sunlight")
        }),
        new OccurrenceBase(40, <OccurrenceModel>{
            "name": new GameText("Rifty_Crystals"),
            "x1": 94,
            "x2": 166,
            "x3": 643,
            "x4": 378,
            "x5": 5,
            "x6": 105,
            "description": new GameText("Found_in_World_4,_just_waiting_to_change_colour_once_again")
        }),
        new OccurrenceBase(41, <OccurrenceModel>{
            "name": new GameText("Pirate_Flag"),
            "x1": 97,
            "x2": 316,
            "x3": 1744,
            "x4": 287,
            "x5": 5,
            "x6": 105,
            "description": new GameText("Found_in_World_7,_a_sign_to_many_that_their_sailing_days_are_about_to_end")
        }),
        new OccurrenceBase(42, <OccurrenceModel>{
            "name": new GameText("Happy_Tree"),
            "x1": 100,
            "x2": 1,
            "x3": 763,
            "x4": 274,
            "x5": 5,
            "x6": 105,
            "description": new GameText("Found_in_World_1,_where_the_adventure_began_all_those_years_ago")
        }),
        new OccurrenceBase(43, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 317,
            "x3": 328,
            "x4": 693,
            "x5": 5,
            "x6": 0,
            "description": new GameText("Found_in_World_7,_")
        }),
        new OccurrenceBase(44, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(45, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(46, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(47, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(48, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(49, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(50, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(51, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(52, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(53, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(54, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(55, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(56, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(57, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 111,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(58, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 113,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(59, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 114,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(60, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 116,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(61, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 118,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(62, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 120,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(63, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 123,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(64, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 126,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(65, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 128,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(66, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 130,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(67, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 131,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(68, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 133,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(69, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 134,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(70, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 136,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(71, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 138,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(72, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 140,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(73, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 141,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(74, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 143,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(75, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 146,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(76, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 148,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(77, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 150,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(78, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 170,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(79, <OccurrenceModel>{
            "name": new GameText("Name"),
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": new GameText("desc")
        })    
]
}
