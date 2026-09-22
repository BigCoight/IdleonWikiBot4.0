import { GameText } from '../model/gameText';
import { OccurrenceModel } from '../model/occurrenceModel';

export class OccurrenceBase { constructor(public index: number, public data: OccurrenceModel) { } }



export const initOccurrenceRepo = () => {
    return [    
        new OccurrenceBase(0, <OccurrenceModel>{
            "name": new GameText("Bored_Tree"),
            "studyLevelRequirement": 1,
            "foundOnMap": 14,
            "foundX": 553,
            "foundY": 484,
            "filler": 1,
            "rollRequirement": 1,
            "description": new GameText("Found_in_World_1,_where_boredom_meets_bean")
        }),
        new OccurrenceBase(1, <OccurrenceModel>{
            "name": new GameText("Shopping_Oyseter"),
            "studyLevelRequirement": 3,
            "foundOnMap": 300,
            "foundX": 1462,
            "foundY": 795,
            "filler": 2,
            "rollRequirement": 30,
            "description": new GameText("Found_in_World_7_town,_inscribed_with_a_four_letter_word")
        }),
        new OccurrenceBase(2, <OccurrenceModel>{
            "name": new GameText("Bridge_Plank"),
            "studyLevelRequirement": 5,
            "foundOnMap": 51,
            "foundX": 658,
            "foundY": 342,
            "filler": 3,
            "rollRequirement": 50,
            "description": new GameText("Found_in_World_2,_the_only_wood_pieces_east_of_the_Town")
        }),
        new OccurrenceBase(3, <OccurrenceModel>{
            "name": new GameText("Carrot_Patch"),
            "studyLevelRequirement": 6,
            "foundOnMap": 24,
            "foundX": 1173,
            "foundY": 355,
            "filler": 4,
            "rollRequirement": 60,
            "description": new GameText("Found_in_World_1,_they_grow_long_and_orange_with_a_tuft_of_green")
        }),
        new OccurrenceBase(4, <OccurrenceModel>{
            "name": new GameText("Salty_Seawebs"),
            "studyLevelRequirement": 8,
            "foundOnMap": 301,
            "foundX": 993,
            "foundY": 708,
            "filler": 5,
            "rollRequirement": 70,
            "description": new GameText("Found_in_World_7,_spun_in_a_cave_by_a_spider_you'll_never_see")
        }),
        new OccurrenceBase(5, <OccurrenceModel>{
            "name": new GameText("Dogbone_Tombstone"),
            "studyLevelRequirement": 10,
            "foundOnMap": 27,
            "foundX": 551,
            "foundY": 337,
            "filler": 6,
            "rollRequirement": 75,
            "description": new GameText("Found_in_World_1,_the_final_resting_place_of_a_poor_villager")
        }),
        new OccurrenceBase(6, <OccurrenceModel>{
            "name": new GameText("Ominous_Signage"),
            "studyLevelRequirement": 11,
            "foundOnMap": 19,
            "foundX": 46,
            "foundY": 632,
            "filler": 8,
            "rollRequirement": 80,
            "description": new GameText("Found_in_World_1,_pointing_you_in_the_right_direction_to_find_Amarok")
        }),
        new OccurrenceBase(7, <OccurrenceModel>{
            "name": new GameText("Canyon_Pointerino"),
            "studyLevelRequirement": 13,
            "foundOnMap": 59,
            "foundX": 611,
            "foundY": 458,
            "filler": 5,
            "rollRequirement": 82,
            "description": new GameText("Found_in_World_2,_one_of_many_arrows_leading_you_to_a_secret_platform")
        }),
        new OccurrenceBase(8, <OccurrenceModel>{
            "name": new GameText("Corange_Coral"),
            "studyLevelRequirement": 15,
            "foundOnMap": 302,
            "foundX": 1325,
            "foundY": 406,
            "filler": 5,
            "rollRequirement": 85,
            "description": new GameText("Found_in_World_7,_growing_among_the_doodlefish")
        }),
        new OccurrenceBase(9, <OccurrenceModel>{
            "name": new GameText("Oasis_Erosion"),
            "studyLevelRequirement": 17,
            "foundOnMap": 73,
            "foundX": 585,
            "foundY": 415,
            "filler": 5,
            "rollRequirement": 90,
            "description": new GameText("Found_in_World_2,_these_waters_are_home_of_the_much_beloved_Poppy")
        }),
        new OccurrenceBase(10, <OccurrenceModel>{
            "name": new GameText("Barnacle_Brothers"),
            "studyLevelRequirement": 20,
            "foundOnMap": 304,
            "foundX": 298,
            "foundY": 581,
            "filler": 5,
            "rollRequirement": 92,
            "description": new GameText("Found_in_World_7,_covered_in_a_sludge_of_either_snail_or_slug_origin")
        }),
        new OccurrenceBase(11, <OccurrenceModel>{
            "name": new GameText("Green_Shallowrock"),
            "studyLevelRequirement": 22,
            "foundOnMap": 303,
            "foundX": 278,
            "foundY": 661,
            "filler": 5,
            "rollRequirement": 93,
            "description": new GameText("Found_in_World_7,_growing_among_the_seaweed_and_stubble_of_the_shallow_waters")
        }),
        new OccurrenceBase(12, <OccurrenceModel>{
            "name": new GameText("Broken_Spacerocks"),
            "studyLevelRequirement": 24,
            "foundOnMap": 154,
            "foundX": 450,
            "foundY": 199,
            "filler": 5,
            "rollRequirement": 93,
            "description": new GameText("Found_in_World_4,_the_only_broken_platform_among_many_walkable_ones")
        }),
        new OccurrenceBase(13, <OccurrenceModel>{
            "name": new GameText("Meenie_Cactus"),
            "studyLevelRequirement": 27,
            "foundOnMap": 69,
            "foundX": 102,
            "foundY": 335,
            "filler": 5,
            "rollRequirement": 94,
            "description": new GameText("Found_in_World_2,_next_to_the_tomb_of_the_late_great_King")
        }),
        new OccurrenceBase(14, <OccurrenceModel>{
            "name": new GameText("Coraltree_Branch"),
            "studyLevelRequirement": 30,
            "foundOnMap": 305,
            "foundX": 155,
            "foundY": 345,
            "filler": 5,
            "rollRequirement": 95,
            "description": new GameText("Found_in_World_7,_growing_unbelieveably_larger_than_any_other_coral")
        }),
        new OccurrenceBase(15, <OccurrenceModel>{
            "name": new GameText("Useless_Anchor"),
            "studyLevelRequirement": 31,
            "foundOnMap": 61,
            "foundX": 590,
            "foundY": 169,
            "filler": 5,
            "rollRequirement": 95,
            "description": new GameText("Found_in_World_2,_sitting_atop_the_board_while_yearning_to_be_below_the_waves")
        }),
        new OccurrenceBase(16, <OccurrenceModel>{
            "name": new GameText("Oboe_Coral_Trio"),
            "studyLevelRequirement": 34,
            "foundOnMap": 308,
            "foundX": 1117,
            "foundY": 744,
            "filler": 5,
            "rollRequirement": 96,
            "description": new GameText("Found_in_World_7,_half_way_up_your_climb_to_Pinpoint_Summit")
        }),
        new OccurrenceBase(17, <OccurrenceModel>{
            "name": new GameText("Spadespire"),
            "studyLevelRequirement": 37,
            "foundOnMap": 70,
            "foundX": 670,
            "foundY": 563,
            "filler": 5,
            "rollRequirement": 96,
            "description": new GameText("Found_in_World_2,_at_the_enterance_of_Snakenhotep's_Crypt")
        }),
        new OccurrenceBase(18, <OccurrenceModel>{
            "name": new GameText("Seaswept_Ruins"),
            "studyLevelRequirement": 40,
            "foundOnMap": 307,
            "foundX": 316,
            "foundY": 173,
            "filler": 5,
            "rollRequirement": 97,
            "description": new GameText("Found_in_World_7,_sitting_crumbled_and_defeated_under_the_watchful_gaze_of_Billroy")
        }),
        new OccurrenceBase(19, <OccurrenceModel>{
            "name": new GameText("Tetrino_Stones"),
            "studyLevelRequirement": 42,
            "foundOnMap": 65,
            "foundX": 1061,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 97,
            "description": new GameText("Found_in_World_2,_gaming_scholars_still_debate_these_which_sit_atop_the_pyramid")
        }),
        new OccurrenceBase(20, <OccurrenceModel>{
            "name": new GameText("Stalagtite"),
            "studyLevelRequirement": 45,
            "foundOnMap": 118,
            "foundX": 696,
            "foundY": 159,
            "filler": 5,
            "rollRequirement": 97,
            "description": new GameText("Found_in_World_3,_tucked_away_in_an_igloo_where_nobody_goes_no_more")
        }),
        new OccurrenceBase(21, <OccurrenceModel>{
            "name": new GameText("OG_Secret_Rock"),
            "studyLevelRequirement": 48,
            "foundOnMap": 64,
            "foundX": 222,
            "foundY": 577,
            "filler": 5,
            "rollRequirement": 98,
            "description": new GameText("Found_in_World_2,_it's_the_only_rock_that_just_feels_out_of_place")
        }),
        new OccurrenceBase(22, <OccurrenceModel>{
            "name": new GameText("Happy_Piggy"),
            "studyLevelRequirement": 50,
            "foundOnMap": 157,
            "foundX": 476,
            "foundY": 249,
            "filler": 5,
            "rollRequirement": 98,
            "description": new GameText("Found_in_World_4,_where_the_party_never_ends")
        }),
        new OccurrenceBase(23, <OccurrenceModel>{
            "name": new GameText("Treeception"),
            "studyLevelRequirement": 52,
            "foundOnMap": 18,
            "foundX": 327,
            "foundY": 508,
            "filler": 5,
            "rollRequirement": 99,
            "description": new GameText("Found_in_World_1,_you'll_find_this_tree_within,_well,_another_tree")
        }),
        new OccurrenceBase(24, <OccurrenceModel>{
            "name": new GameText("Keymaster"),
            "studyLevelRequirement": 55,
            "foundOnMap": 12,
            "foundX": 729,
            "foundY": 797,
            "filler": 5,
            "rollRequirement": 100,
            "description": new GameText("Found_in_World_1,_they're_the_long_forgotten_character_of_a_long_forgotten_game")
        }),
        new OccurrenceBase(25, <OccurrenceModel>{
            "name": new GameText("Space_Drip"),
            "studyLevelRequirement": 57,
            "foundOnMap": 159,
            "foundX": 1297,
            "foundY": 267,
            "filler": 5,
            "rollRequirement": 100,
            "description": new GameText("Found_in_World_4,_flowing_from_one_region_into_another")
        }),
        new OccurrenceBase(26, <OccurrenceModel>{
            "name": new GameText("Coralcave_Coral"),
            "studyLevelRequirement": 60,
            "foundOnMap": 311,
            "foundX": 1278,
            "foundY": 447,
            "filler": 5,
            "rollRequirement": 100,
            "description": new GameText("Found_in_World_7,_at_the_outskirts_of_a_crustacean_kingdom")
        }),
        new OccurrenceBase(27, <OccurrenceModel>{
            "name": new GameText("Unblinking_Eye"),
            "studyLevelRequirement": 63,
            "foundOnMap": 163,
            "foundX": 453,
            "foundY": 410,
            "filler": 5,
            "rollRequirement": 100,
            "description": new GameText("Found_in_World_4,_with_a_gaze_that's_unbreakable_and_unmistakable")
        }),
        new OccurrenceBase(28, <OccurrenceModel>{
            "name": new GameText("Monster_Decoy"),
            "studyLevelRequirement": 66,
            "foundOnMap": 315,
            "foundX": 604,
            "foundY": 365,
            "filler": 5,
            "rollRequirement": 101,
            "description": new GameText("Found_in_World_7,_it_looks_like_a_monster_but_aint_no_monster_of_mine")
        }),
        new OccurrenceBase(29, <OccurrenceModel>{
            "name": new GameText("Standard_Stump"),
            "studyLevelRequirement": 70,
            "foundOnMap": 16,
            "foundX": 271,
            "foundY": 366,
            "filler": 5,
            "rollRequirement": 101,
            "description": new GameText("Found_in_World_1,_surrounded_by_sludge_and_slime")
        }),
        new OccurrenceBase(30, <OccurrenceModel>{
            "name": new GameText("Big_Ol_Reef"),
            "studyLevelRequirement": 72,
            "foundOnMap": 309,
            "foundX": 320,
            "foundY": 892,
            "filler": 5,
            "rollRequirement": 101,
            "description": new GameText("Found_in_World_7,_sitting_off_to_the_left_on_your_final_steps_to_the_Summit")
        }),
        new OccurrenceBase(31, <OccurrenceModel>{
            "name": new GameText("Oasis_Palm"),
            "studyLevelRequirement": 74,
            "foundOnMap": 53,
            "foundX": 500,
            "foundY": 222,
            "filler": 5,
            "rollRequirement": 101,
            "description": new GameText("Found_in_World_2,_the_oasis_sitting_just_beyond_it's_palmy_leaves")
        }),
        new OccurrenceBase(32, <OccurrenceModel>{
            "name": new GameText("Stalagmite"),
            "studyLevelRequirement": 76,
            "foundOnMap": 110,
            "foundX": 749,
            "foundY": 570,
            "filler": 5,
            "rollRequirement": 102,
            "description": new GameText("Found_in_World_3,_clear_as_glass_and_cold_as_ice")
        }),
        new OccurrenceBase(33, <OccurrenceModel>{
            "name": new GameText("Rope_Lamp"),
            "studyLevelRequirement": 78,
            "foundOnMap": 62,
            "foundX": 233,
            "foundY": 256,
            "filler": 5,
            "rollRequirement": 102,
            "description": new GameText("Found_in_World_2,_lighting_the_way_and_holding_the_path_further_into_the_desert")
        }),
        new OccurrenceBase(34, <OccurrenceModel>{
            "name": new GameText("Unremarkable_Rock"),
            "studyLevelRequirement": 80,
            "foundOnMap": 312,
            "foundX": 500,
            "foundY": 783,
            "filler": 5,
            "rollRequirement": 102,
            "description": new GameText("Found_in_World_7,_surrounded_by_what_was_once_the_most_fearsome_foe_in_the_ocean")
        }),
        new OccurrenceBase(35, <OccurrenceModel>{
            "name": new GameText("Standard_Mine"),
            "studyLevelRequirement": 82,
            "foundOnMap": 316,
            "foundX": 439,
            "foundY": 481,
            "filler": 5,
            "rollRequirement": 103,
            "description": new GameText("Found_in_World_7,_just_one_floating_disaster_waiting_to_happen")
        }),
        new OccurrenceBase(36, <OccurrenceModel>{
            "name": new GameText("Ancient_Chainrope"),
            "studyLevelRequirement": 84,
            "foundOnMap": 11,
            "foundX": 544,
            "foundY": 543,
            "filler": 5,
            "rollRequirement": 103,
            "description": new GameText("Found_in_World_1,_it_leads_down_to_a_path_that_never_existed")
        }),
        new OccurrenceBase(37, <OccurrenceModel>{
            "name": new GameText("Birchtree_Bitty"),
            "studyLevelRequirement": 87,
            "foundOnMap": 17,
            "foundX": 496,
            "foundY": 260,
            "filler": 5,
            "rollRequirement": 104,
            "description": new GameText("Found_in_World_1,_where_houses_walk")
        }),
        new OccurrenceBase(38, <OccurrenceModel>{
            "name": new GameText("Unreachable_Grate"),
            "studyLevelRequirement": 90,
            "foundOnMap": 15,
            "foundX": 843,
            "foundY": 966,
            "filler": 5,
            "rollRequirement": 104,
            "description": new GameText("Found_in_World_1,_just_a_few_dirty_bars_that'll_never_be_broken")
        }),
        new OccurrenceBase(39, <OccurrenceModel>{
            "name": new GameText("Genuine_Deadwood"),
            "studyLevelRequirement": 92,
            "foundOnMap": 26,
            "foundX": 223,
            "foundY": 341,
            "filler": 5,
            "rollRequirement": 104,
            "description": new GameText("Found_in_World_1,_it_twists_and_turns_looking_for_even_a_slimmer_of_sunlight")
        }),
        new OccurrenceBase(40, <OccurrenceModel>{
            "name": new GameText("Rifty_Crystals"),
            "studyLevelRequirement": 94,
            "foundOnMap": 166,
            "foundX": 643,
            "foundY": 378,
            "filler": 5,
            "rollRequirement": 105,
            "description": new GameText("Found_in_World_4,_just_waiting_to_change_colour_once_again")
        }),
        new OccurrenceBase(41, <OccurrenceModel>{
            "name": new GameText("Pirate_Flag"),
            "studyLevelRequirement": 97,
            "foundOnMap": 316,
            "foundX": 1744,
            "foundY": 287,
            "filler": 5,
            "rollRequirement": 105,
            "description": new GameText("Found_in_World_7,_a_sign_to_many_that_their_sailing_days_are_about_to_end")
        }),
        new OccurrenceBase(42, <OccurrenceModel>{
            "name": new GameText("Happy_Tree"),
            "studyLevelRequirement": 100,
            "foundOnMap": 1,
            "foundX": 763,
            "foundY": 274,
            "filler": 5,
            "rollRequirement": 105,
            "description": new GameText("Found_in_World_1,_where_the_adventure_began_all_those_years_ago")
        }),
        new OccurrenceBase(43, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 317,
            "foundX": 328,
            "foundY": 693,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("Found_in_World_7,_")
        }),
        new OccurrenceBase(44, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(45, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(46, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(47, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(48, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(49, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(50, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(51, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(52, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(53, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(54, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(55, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(56, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(57, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 111,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(58, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 113,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(59, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 114,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(60, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 116,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(61, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 118,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(62, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 120,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(63, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 123,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(64, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 126,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(65, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 128,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(66, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 130,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(67, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 131,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(68, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 133,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(69, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 134,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(70, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 136,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(71, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 138,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(72, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 140,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(73, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 141,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(74, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 143,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(75, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 146,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(76, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 148,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(77, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 150,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(78, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 170,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        }),
        new OccurrenceBase(79, <OccurrenceModel>{
            "name": new GameText("Name"),
            "studyLevelRequirement": 200,
            "foundOnMap": 1,
            "foundX": 300,
            "foundY": 200,
            "filler": 5,
            "rollRequirement": 0,
            "description": new GameText("desc")
        })    
]
}
