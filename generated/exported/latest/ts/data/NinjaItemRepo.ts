import { NinjaItemModel } from '../model/ninjaItemModel';

export class NinjaItemBase { constructor(public index: number, public data: NinjaItemModel) { } }



export const initNinjaItemRepo = () => {
    return [    
        new NinjaItemBase(0, <NinjaItemModel>{
            "internalName": "NjItem0",
            "kind": 0,
            "x1": "0",
            "name": "Straw Hat",
            "x2": "A_basic_hat_made_of_straw_held_together_by_string!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(1, <NinjaItemModel>{
            "internalName": "NjItem1",
            "kind": 0,
            "x1": "1",
            "name": "Wig Bandana",
            "x2": "Really_makes_you_FEEL_like_you_have_cool_ninja_hair!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(2, <NinjaItemModel>{
            "internalName": "NjItem2",
            "kind": 0,
            "x1": "2",
            "name": "Funky Hat",
            "x2": "Woah_what_the_heck_is_this?_What_does_this_have_to_do_with_ninjas?",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(3, <NinjaItemModel>{
            "internalName": "NjItem3",
            "kind": 0,
            "x1": "3",
            "name": "Reinforced Headband",
            "x2": "The_metal_plate_protects_against_downward_strikes_from_opponents!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(4, <NinjaItemModel>{
            "internalName": "NjItem4",
            "kind": 0,
            "x1": "4",
            "name": "Shogun Helmet",
            "x2": "Symbolizes_the_leader_of_feudalism_itself!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(5, <NinjaItemModel>{
            "internalName": "NjItem5",
            "kind": 0,
            "x1": "5",
            "name": "Gilded Headband",
            "x2": "It's_like_the_other_headband,_but_recoloured_to_save_time...",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(6, <NinjaItemModel>{
            "internalName": "NjItem6",
            "kind": 0,
            "x1": "6",
            "name": "Bamboo Hat",
            "x2": "Shaved_bamboo_held_together_by_a_collective_desire_to_be_a_hat!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(7, <NinjaItemModel>{
            "internalName": "NjItem7",
            "kind": 0,
            "x1": "7",
            "name": "Festive Beast Mask",
            "x2": "Calm_down_it's_not_real,_everyone_knows_masks_aren't_real!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(8, <NinjaItemModel>{
            "internalName": "NjItem8",
            "kind": 0,
            "x1": "8",
            "name": "Heiress Headdress",
            "x2": "It's_blue,_it's_ugly,_and_it_doesn't_deserve_a_full_descri",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(9, <NinjaItemModel>{
            "internalName": "NjItem9",
            "kind": 0,
            "x1": "9",
            "name": "Spirited Mane",
            "x2": "Elicits_a_sense_of_awe_in_all_who_gaze_upon_it.",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(10, <NinjaItemModel>{
            "internalName": "NjItem10",
            "kind": 0,
            "x1": "10",
            "name": "Fiery Mane",
            "x2": "Elicits_a_sense_of_awe_in_all_who_gaze_upon_it,_but_like,_red.",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(11, <NinjaItemModel>{
            "internalName": "NjItem11",
            "kind": 0,
            "x1": "11",
            "name": "Guardian Mane",
            "x2": "Really_makes_you_FEEL_like_you_have_endgame_monster_hair!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(12, <NinjaItemModel>{
            "internalName": "NjItem12",
            "kind": 0,
            "x1": "12",
            "name": "Fanned Blossomage",
            "x2": "Bowing_to_someone_with_this_on_will_really_blow_them_away!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(13, <NinjaItemModel>{
            "internalName": "NjItem13",
            "kind": 0,
            "x1": "13",
            "name": "Dainty Brim",
            "x2": "Fancy_a_spot_of_tea_daaahling?_Be_a_dear_and_pass_the_crumpets!",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(14, <NinjaItemModel>{
            "internalName": "NjItem14",
            "kind": 0,
            "x1": "14",
            "name": "Charcoal Hat",
            "x2": "A_basic_hat_made_of_straw,_with_some_charcoal_tossed_in.",
            "x3": "filler",
            "x4": undefined
        }),
        new NinjaItemBase(15, <NinjaItemModel>{
            "internalName": "Blank",
            "kind": 0,
            "x1": "0",
            "name": "Nothing",
            "x2": "0",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(16, <NinjaItemModel>{
            "internalName": "NjWep0",
            "kind": 1,
            "x1": "1",
            "name": "Wood Nunchaku",
            "x2": "10",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(17, <NinjaItemModel>{
            "internalName": "NjWep5",
            "kind": 1,
            "x1": "1",
            "name": "Bamboo Nunchaku",
            "x2": "23",
            "x3": "1",
            "x4": undefined
        }),
        new NinjaItemBase(18, <NinjaItemModel>{
            "internalName": "NjWep6",
            "kind": 1,
            "x1": "1",
            "name": "Charcoal Nunchaku",
            "x2": "45",
            "x3": "2",
            "x4": undefined
        }),
        new NinjaItemBase(19, <NinjaItemModel>{
            "internalName": "NjWep7",
            "kind": 1,
            "x1": "1",
            "name": "Ignited Nunchaku",
            "x2": "80",
            "x3": "3",
            "x4": undefined
        }),
        new NinjaItemBase(20, <NinjaItemModel>{
            "internalName": "NjWep8",
            "kind": 1,
            "x1": "1",
            "name": "Spiral Nunchaku",
            "x2": "110",
            "x3": "4",
            "x4": undefined
        }),
        new NinjaItemBase(21, <NinjaItemModel>{
            "internalName": "NjWep1",
            "kind": 1,
            "x1": "2",
            "name": "Basic Kunai",
            "x2": "5",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(22, <NinjaItemModel>{
            "internalName": "NjWep2",
            "kind": 1,
            "x1": "2",
            "name": "Jagged Kunai",
            "x2": "9",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(23, <NinjaItemModel>{
            "internalName": "NjWep3",
            "kind": 1,
            "x1": "2",
            "name": "Serrated Kunai",
            "x2": "16",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(24, <NinjaItemModel>{
            "internalName": "NjWep4",
            "kind": 1,
            "x1": "2",
            "name": "Damascus Kunai",
            "x2": "28",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(25, <NinjaItemModel>{
            "internalName": "NjGl0",
            "kind": 1,
            "x1": "0",
            "name": "Leather Gloves",
            "x2": "5",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(26, <NinjaItemModel>{
            "internalName": "NjGl1",
            "kind": 1,
            "x1": "0",
            "name": "Chainmail Gloves",
            "x2": "7",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(27, <NinjaItemModel>{
            "internalName": "NjGl2",
            "kind": 1,
            "x1": "0",
            "name": "Thundergloves",
            "x2": "10",
            "x3": "0",
            "x4": undefined
        }),
        new NinjaItemBase(28, <NinjaItemModel>{
            "internalName": "NjTr0",
            "kind": 2,
            "x1": "0",
            "name": "Ninja Log",
            "x2": "8",
            "x3": "If_detected,_+{%_chance_to_not_be_knocked_out",
            "x4": "13"
        }),
        new NinjaItemBase(29, <NinjaItemModel>{
            "internalName": "NjTr1",
            "kind": 2,
            "x1": "1",
            "name": "Taunting Mark",
            "x2": "10",
            "x3": "If_another_ninja_on_this_floor_is_detected,_you_are_instead_(if_youre_not_already_KO'd)_Also,_-{%_KO_time",
            "x4": "40"
        }),
        new NinjaItemBase(30, <NinjaItemModel>{
            "internalName": "NjTr2",
            "kind": 2,
            "x1": "2",
            "name": "Yellow Belt",
            "x2": "5",
            "x3": "Performs_actions_+{%_faster._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_doubled",
            "x4": "30"
        }),
        new NinjaItemBase(31, <NinjaItemModel>{
            "internalName": "NjTr3",
            "kind": 2,
            "x1": "3",
            "name": "Strange Comb",
            "x2": "5",
            "x3": "Gives_all_EXP_earned_to_ninja_with_highest_Sneak_LV._Also,_+{%_Sneaking_EXP",
            "x4": "50"
        }),
        new NinjaItemBase(32, <NinjaItemModel>{
            "internalName": "NjTr4",
            "kind": 2,
            "x1": "4",
            "name": "Silk Veil",
            "x2": "20",
            "x3": "Gives_you_}x_Total_Stealth",
            "x4": "1000"
        }),
        new NinjaItemBase(33, <NinjaItemModel>{
            "internalName": "NjTr5",
            "kind": 2,
            "x1": "5",
            "name": "Meteorite",
            "x2": "15",
            "x3": "Boosts_Item_Find_Chance_by_+{%,_but_you_gain_no_Sneaking_Exp",
            "x4": "50"
        }),
        new NinjaItemBase(34, <NinjaItemModel>{
            "internalName": "NjTr6",
            "kind": 2,
            "x1": "6",
            "name": "Shiny Smoke",
            "x2": "20",
            "x3": "Find_+{%_more_Jade_coins._If_you_have_0%_Detection_Rate,_this_bonus_is_doubled",
            "x4": "200"
        }),
        new NinjaItemBase(35, <NinjaItemModel>{
            "internalName": "NjTr7",
            "kind": 2,
            "x1": "7",
            "name": "Scroll of Power",
            "x2": "30",
            "x3": "+{%_Sneaking_EXP,_Jade_Coins,_and_Total_Stealth._Can_only_be_equipped_by_one_ninja_at_a_time",
            "x4": "300"
        }),
        new NinjaItemBase(36, <NinjaItemModel>{
            "internalName": "NjTr8",
            "kind": 2,
            "x1": "8",
            "name": "Smoke Bomb",
            "x2": "15",
            "x3": "All_other_Ninjas_on_same_floor_get_+{%_Stealth",
            "x4": "400"
        }),
        new NinjaItemBase(37, <NinjaItemModel>{
            "internalName": "NjTr9",
            "kind": 2,
            "x1": "9",
            "name": "Gold Coin",
            "x2": "5",
            "x3": "If_in_Inventory,_all_ninjas_find_}x_Jade_Coins._Doesn't_stack_with_other_Gold_Coins",
            "x4": "100"
        }),
        new NinjaItemBase(38, <NinjaItemModel>{
            "internalName": "NjTr10",
            "kind": 2,
            "x1": "10",
            "name": "Gold Eye",
            "x2": "3",
            "x3": "If_in_Inventory,_all_ninjas_get_+{%_Sneaking_EXP._Doesn't_stack_with_other_Gold_Eyes",
            "x4": "200"
        }),
        new NinjaItemBase(39, <NinjaItemModel>{
            "internalName": "NjTr11",
            "kind": 2,
            "x1": "11",
            "name": "Gold Coupon",
            "x2": "3",
            "x3": "If_in_Inventory,_all_Ninja_Knowledge_is_{%_cheaper._Doesn't_stack_with_other_Gold_Coupons",
            "x4": "60"
        }),
        new NinjaItemBase(40, <NinjaItemModel>{
            "internalName": "NjTr12",
            "kind": 2,
            "x1": "12",
            "name": "Gold Scroll",
            "x2": "3",
            "x3": "If_in_Inventory,_most_charms_give_}x_higher_bonus_than_displayed._Doesn't_stack_with_other_Gold_Scrolls",
            "x4": "125"
        }),
        new NinjaItemBase(41, <NinjaItemModel>{
            "internalName": "NjTr13",
            "kind": 2,
            "x1": "13",
            "name": "Blue Belt",
            "x2": "10",
            "x3": "Gives_+{%_Sneaking_EXP._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled",
            "x4": "200"
        }),
        new NinjaItemBase(42, <NinjaItemModel>{
            "internalName": "NjTr14",
            "kind": 2,
            "x1": "14",
            "name": "Green Belt",
            "x2": "10",
            "x3": "Find_+{%_more_Jade_Coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled.",
            "x4": "200"
        }),
        new NinjaItemBase(43, <NinjaItemModel>{
            "internalName": "NjTr15",
            "kind": 2,
            "x1": "15",
            "name": "Goodie Bag",
            "x2": "25",
            "x3": "Find_+{%_more_Jade_Coins.",
            "x4": "250"
        }),
        new NinjaItemBase(44, <NinjaItemModel>{
            "internalName": "NjTr16",
            "kind": 2,
            "x1": "16",
            "name": "Lotus Flower",
            "x2": "25",
            "x3": "All_other_Ninjas_on_same_floor_get_+{%_Stealth",
            "x4": "700"
        }),
        new NinjaItemBase(45, <NinjaItemModel>{
            "internalName": "NjTr17",
            "kind": 2,
            "x1": "17",
            "name": "Rosaries",
            "x2": "35",
            "x3": "Gives_you_}x_Total_Stealth",
            "x4": "1700"
        }),
        new NinjaItemBase(46, <NinjaItemModel>{
            "internalName": "NjTr18",
            "kind": 2,
            "x1": "18",
            "name": "Gold Dagger",
            "x2": "5",
            "x3": "If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Damage._Doesn't_stack_with_other_Gold_Daggers",
            "x4": "200"
        }),
        new NinjaItemBase(47, <NinjaItemModel>{
            "internalName": "NjTr19",
            "kind": 2,
            "x1": "19",
            "name": "Black Belt",
            "x2": "20",
            "x3": "+{%_Sneaking_EXP_and_Jade_coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled.",
            "x4": "400"
        }),
        new NinjaItemBase(48, <NinjaItemModel>{
            "internalName": "NjTr20",
            "kind": 2,
            "x1": "20",
            "name": "Gold Beads",
            "x2": "25",
            "x3": "If_in_Inventory,_all_ninjas_get_+{%_Total_Stealth._Doesn't_stack_with_other_Gold_Beads",
            "x4": "500"
        }),
        new NinjaItemBase(49, <NinjaItemModel>{
            "internalName": "NjTr21",
            "kind": 2,
            "x1": "21",
            "name": "Gold Star",
            "x2": "2",
            "x3": "If_in_Inventory,_charms_found_have_a_+{_higher_Max_LV._Doesn't_stack_with_other_Gold_Stars",
            "x4": "25"
        }),
        new NinjaItemBase(50, <NinjaItemModel>{
            "internalName": "NjTr22",
            "kind": 2,
            "x1": "22",
            "name": "Gold Sai",
            "x2": "4",
            "x3": "If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Dmg_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Sais",
            "x4": "25"
        }),
        new NinjaItemBase(51, <NinjaItemModel>{
            "internalName": "NjTr23",
            "kind": 2,
            "x1": "23",
            "name": "Gold Envelope",
            "x2": "5",
            "x3": "If_in_Inventory,_all_ninjas_find_+{%_Jade_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Envelope",
            "x4": "50"
        }),
        new NinjaItemBase(52, <NinjaItemModel>{
            "internalName": "NjTr24",
            "kind": 2,
            "x1": "24",
            "name": "Gold Q Mark",
            "x2": "3",
            "x3": "If_in_Inventory,_all_ninjas_perform_actions_+{%_faster._Doesn't_stack_with_other_Gold_Q_Marks",
            "x4": "30"
        }),
        new NinjaItemBase(53, <NinjaItemModel>{
            "internalName": "NjGem0",
            "kind": 4,
            "x1": "130",
            "name": "Aquamarine",
            "x2": "40",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "10000"
        }),
        new NinjaItemBase(54, <NinjaItemModel>{
            "internalName": "NjGem1",
            "kind": 4,
            "x1": "70",
            "name": "Malachite",
            "x2": "15",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "5000"
        }),
        new NinjaItemBase(55, <NinjaItemModel>{
            "internalName": "NjGem2",
            "kind": 4,
            "x1": "285",
            "name": "Garnet",
            "x2": "12",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "2500"
        }),
        new NinjaItemBase(56, <NinjaItemModel>{
            "internalName": "NjGem3",
            "kind": 4,
            "x1": "0",
            "name": "Starite",
            "x2": "5",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "200"
        }),
        new NinjaItemBase(57, <NinjaItemModel>{
            "internalName": "NjGem4",
            "kind": 4,
            "x1": "-35",
            "name": "Topaz",
            "x2": "10",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "1000"
        }),
        new NinjaItemBase(58, <NinjaItemModel>{
            "internalName": "NjGem5",
            "kind": 4,
            "x1": "230",
            "name": "Moissanite",
            "x2": "3",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "300"
        }),
        new NinjaItemBase(59, <NinjaItemModel>{
            "internalName": "NjGem6",
            "kind": 4,
            "x1": "70",
            "name": "Emerald",
            "x2": "1",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "2500"
        }),
        new NinjaItemBase(60, <NinjaItemModel>{
            "internalName": "NjGem7",
            "kind": 4,
            "x1": "290",
            "name": "Firefrost",
            "x2": "1",
            "x3": "Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge.",
            "x4": "30"
        }),
        new NinjaItemBase(61, <NinjaItemModel>{
            "internalName": "NjSym0",
            "kind": 5,
            "x1": "4",
            "name": "Lesser Symbol",
            "x2": "1",
            "x3": "Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!",
            "x4": "1"
        }),
        new NinjaItemBase(62, <NinjaItemModel>{
            "internalName": "NjSym1",
            "kind": 5,
            "x1": "4",
            "name": "Modest Symbol",
            "x2": "5",
            "x3": "Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!",
            "x4": "1"
        }),
        new NinjaItemBase(63, <NinjaItemModel>{
            "internalName": "NjSym2",
            "kind": 5,
            "x1": "4",
            "name": "Grand Symbol",
            "x2": "20",
            "x3": "Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!",
            "x4": "1"
        }),
        new NinjaItemBase(64, <NinjaItemModel>{
            "internalName": "NjTrP0",
            "kind": 3,
            "x1": "0",
            "name": "Sparkle Log",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Total_DMG"
        }),
        new NinjaItemBase(65, <NinjaItemModel>{
            "internalName": "NjTrP1",
            "kind": 3,
            "x1": "1",
            "name": "Fruit Rolle",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_AGI"
        }),
        new NinjaItemBase(66, <NinjaItemModel>{
            "internalName": "NjTrP2",
            "kind": 3,
            "x1": "2",
            "name": "Glowing Veil",
            "x2": "40",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Artifact_Find_Chance"
        }),
        new NinjaItemBase(67, <NinjaItemModel>{
            "internalName": "NjTrP3",
            "kind": 3,
            "x1": "3",
            "name": "Cotton Candy",
            "x2": "15",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Drop_Rate"
        }),
        new NinjaItemBase(68, <NinjaItemModel>{
            "internalName": "NjTrP4",
            "kind": 3,
            "x1": "4",
            "name": "Sugar Bomb",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_STR"
        }),
        new NinjaItemBase(69, <NinjaItemModel>{
            "internalName": "NjTrP5",
            "kind": 3,
            "x1": "5",
            "name": "Gumm Eye",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_LUK"
        }),
        new NinjaItemBase(70, <NinjaItemModel>{
            "internalName": "NjTrP6",
            "kind": 3,
            "x1": "6",
            "name": "Bubblegum Law",
            "x2": "25",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Kill_per_Kill"
        }),
        new NinjaItemBase(71, <NinjaItemModel>{
            "internalName": "NjTrP7",
            "kind": 3,
            "x1": "7",
            "name": "Sour Wowzer",
            "x2": "50",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_Sneaking_EXP_gain"
        }),
        new NinjaItemBase(72, <NinjaItemModel>{
            "internalName": "NjTrP8",
            "kind": 3,
            "x1": "8",
            "name": "Crystal Comb",
            "x2": "30",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Bigger_Summoning_Winner_Bonuses"
        }),
        new NinjaItemBase(73, <NinjaItemModel>{
            "internalName": "NjTrP9",
            "kind": 3,
            "x1": "9",
            "name": "Rock Candy",
            "x2": "50",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_Farming_EXP_gain"
        }),
        new NinjaItemBase(74, <NinjaItemModel>{
            "internalName": "NjTrP10",
            "kind": 3,
            "x1": "10",
            "name": "Lollipop Law",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_WIS"
        }),
        new NinjaItemBase(75, <NinjaItemModel>{
            "internalName": "NjTrP11",
            "kind": 3,
            "x1": "11",
            "name": "Taffy Disc",
            "x2": "50",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Higher_Overgrowth_Chance"
        }),
        new NinjaItemBase(76, <NinjaItemModel>{
            "internalName": "NjTrP12",
            "kind": 3,
            "x1": "12",
            "name": "Stick of Chew",
            "x2": "30",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_All_Essence_Generation"
        }),
        new NinjaItemBase(77, <NinjaItemModel>{
            "internalName": "NjTrP13",
            "kind": 3,
            "x1": "13",
            "name": "Treat Sack",
            "x2": "40",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Jade_Coin_gain"
        }),
        new NinjaItemBase(78, <NinjaItemModel>{
            "internalName": "NjTrP14",
            "kind": 3,
            "x1": "14",
            "name": "Gumm Stick",
            "x2": "50",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_Golden_Food_bonus"
        }),
        new NinjaItemBase(79, <NinjaItemModel>{
            "internalName": "NjTrP15",
            "kind": 3,
            "x1": "15",
            "name": "Lolly Flower",
            "x2": "25",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_Printer_Output"
        }),
        new NinjaItemBase(80, <NinjaItemModel>{
            "internalName": "NjTrP16",
            "kind": 3,
            "x1": "16",
            "name": "Gumball Necklace",
            "x2": "40",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Money_from_Monsters"
        }),
        new NinjaItemBase(81, <NinjaItemModel>{
            "internalName": "NjTrP17",
            "kind": 3,
            "x1": "17",
            "name": "Liqorice Rolle",
            "x2": "25",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Bigger_Bonuses_of_Non_Misc_Stamps"
        }),
        new NinjaItemBase(82, <NinjaItemModel>{
            "internalName": "NjTrP18",
            "kind": 3,
            "x1": "18",
            "name": "Glimmerchain",
            "x2": "30",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Extra_Deathbringer_Bones"
        }),
        new NinjaItemBase(83, <NinjaItemModel>{
            "internalName": "NjTrP19",
            "kind": 3,
            "x1": "19",
            "name": "Twinkle Taffy",
            "x2": "30",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Extra_Windwalker_Dust"
        }),
        new NinjaItemBase(84, <NinjaItemModel>{
            "internalName": "NjTrP20",
            "kind": 3,
            "x1": "20",
            "name": "Jellypick",
            "x2": "20",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "+{%_Stamp_Doubler_Bonus"
        }),
        new NinjaItemBase(85, <NinjaItemModel>{
            "internalName": "NjTrP21",
            "kind": 3,
            "x1": "21",
            "name": "Candy Cache",
            "x2": "40",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Villager_EXP"
        }),
        new NinjaItemBase(86, <NinjaItemModel>{
            "internalName": "NjTrP22",
            "kind": 3,
            "x1": "22",
            "name": "Mystery Fizz",
            "x2": "30",
            "x3": "Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus.",
            "x4": "}x_Extra_Arcane_Cultist_Tachyons"
        })    
]
}
