import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from '../model/gameText';
import { NinjaCharmModel } from '../model/ninjaCharmModel';
import { NinjaGemstoneModel } from '../model/ninjaGemstoneModel';
import { NinjaHandItemModel } from '../model/ninjaHandItemModel';
import { NinjaHatModel } from '../model/ninjaHatModel';
import { NinjaItemModel } from '../model/ninjaItemModel';
import { NinjaPristineCharmModel } from '../model/ninjaPristineCharmModel';
import { NinjaSymbolModel } from '../model/ninjaSymbolModel';

export class NinjaItemBase { constructor(public index: number, public data: AnyNinjaItemModel) { } }



export const initNinjaItemRepo = () => {
    return [    
        new NinjaItemBase(0, <NinjaHatModel>{
            "internalName": "NjItem0",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Straw_Hat"),
            "picture": 0,
            "description": new GameText("A_basic_hat_made_of_straw_held_together_by_string!")
        }),
        new NinjaItemBase(1, <NinjaHatModel>{
            "internalName": "NjItem1",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Wig_Bandana"),
            "picture": 1,
            "description": new GameText("Really_makes_you_FEEL_like_you_have_cool_ninja_hair!")
        }),
        new NinjaItemBase(2, <NinjaHatModel>{
            "internalName": "NjItem2",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Funky_Hat"),
            "picture": 2,
            "description": new GameText("Woah_what_the_heck_is_this?_What_does_this_have_to_do_with_ninjas?")
        }),
        new NinjaItemBase(3, <NinjaHatModel>{
            "internalName": "NjItem3",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Reinforced_Headband"),
            "picture": 3,
            "description": new GameText("The_metal_plate_protects_against_downward_strikes_from_opponents!")
        }),
        new NinjaItemBase(4, <NinjaHatModel>{
            "internalName": "NjItem4",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Shogun_Helmet"),
            "picture": 4,
            "description": new GameText("Symbolizes_the_leader_of_feudalism_itself!")
        }),
        new NinjaItemBase(5, <NinjaHatModel>{
            "internalName": "NjItem5",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Gilded_Headband"),
            "picture": 5,
            "description": new GameText("It's_like_the_other_headband,_but_recoloured_to_save_time...")
        }),
        new NinjaItemBase(6, <NinjaHatModel>{
            "internalName": "NjItem6",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Bamboo_Hat"),
            "picture": 6,
            "description": new GameText("Shaved_bamboo_held_together_by_a_collective_desire_to_be_a_hat!")
        }),
        new NinjaItemBase(7, <NinjaHatModel>{
            "internalName": "NjItem7",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Festive_Beast_Mask"),
            "picture": 7,
            "description": new GameText("Calm_down_it's_not_real,_everyone_knows_masks_aren't_real!")
        }),
        new NinjaItemBase(8, <NinjaHatModel>{
            "internalName": "NjItem8",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Heiress_Headdress"),
            "picture": 8,
            "description": new GameText("It's_blue,_it's_ugly,_and_it_doesn't_deserve_a_full_descri")
        }),
        new NinjaItemBase(9, <NinjaHatModel>{
            "internalName": "NjItem9",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Spirited_Mane"),
            "picture": 9,
            "description": new GameText("Elicits_a_sense_of_awe_in_all_who_gaze_upon_it.")
        }),
        new NinjaItemBase(10, <NinjaHatModel>{
            "internalName": "NjItem10",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Fiery_Mane"),
            "picture": 10,
            "description": new GameText("Elicits_a_sense_of_awe_in_all_who_gaze_upon_it,_but_like,_red.")
        }),
        new NinjaItemBase(11, <NinjaHatModel>{
            "internalName": "NjItem11",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Guardian_Mane"),
            "picture": 11,
            "description": new GameText("Really_makes_you_FEEL_like_you_have_endgame_monster_hair!")
        }),
        new NinjaItemBase(12, <NinjaHatModel>{
            "internalName": "NjItem12",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Fanned_Blossomage"),
            "picture": 12,
            "description": new GameText("Bowing_to_someone_with_this_on_will_really_blow_them_away!")
        }),
        new NinjaItemBase(13, <NinjaHatModel>{
            "internalName": "NjItem13",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Dainty_Brim"),
            "picture": 13,
            "description": new GameText("Fancy_a_spot_of_tea_daaahling?_Be_a_dear_and_pass_the_crumpets!")
        }),
        new NinjaItemBase(14, <NinjaHatModel>{
            "internalName": "NjItem14",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Charcoal_Hat"),
            "picture": 14,
            "description": new GameText("A_basic_hat_made_of_straw,_with_some_charcoal_tossed_in.")
        }),
        new NinjaItemBase(15, <NinjaHatModel>{
            "internalName": "Blank",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Nothing"),
            "picture": 0,
            "description": new GameText("0")
        }),
        new NinjaItemBase(16, <NinjaHandItemModel>{
            "internalName": "NjWep0",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Wood_Nunchaku"),
            "handKind": 1,
            "baseValue": 10,
            "x1": "0"
        }),
        new NinjaItemBase(17, <NinjaHandItemModel>{
            "internalName": "NjWep5",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Bamboo_Nunchaku"),
            "handKind": 1,
            "baseValue": 23,
            "x1": "1"
        }),
        new NinjaItemBase(18, <NinjaHandItemModel>{
            "internalName": "NjWep6",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Charcoal_Nunchaku"),
            "handKind": 1,
            "baseValue": 45,
            "x1": "2"
        }),
        new NinjaItemBase(19, <NinjaHandItemModel>{
            "internalName": "NjWep7",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Ignited_Nunchaku"),
            "handKind": 1,
            "baseValue": 80,
            "x1": "3"
        }),
        new NinjaItemBase(20, <NinjaHandItemModel>{
            "internalName": "NjWep8",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Spiral_Nunchaku"),
            "handKind": 1,
            "baseValue": 110,
            "x1": "4"
        }),
        new NinjaItemBase(21, <NinjaHandItemModel>{
            "internalName": "NjWep1",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Basic_Kunai"),
            "handKind": 2,
            "baseValue": 5,
            "x1": "0"
        }),
        new NinjaItemBase(22, <NinjaHandItemModel>{
            "internalName": "NjWep2",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Jagged_Kunai"),
            "handKind": 2,
            "baseValue": 9,
            "x1": "0"
        }),
        new NinjaItemBase(23, <NinjaHandItemModel>{
            "internalName": "NjWep3",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Serrated_Kunai"),
            "handKind": 2,
            "baseValue": 16,
            "x1": "0"
        }),
        new NinjaItemBase(24, <NinjaHandItemModel>{
            "internalName": "NjWep4",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Damascus_Kunai"),
            "handKind": 2,
            "baseValue": 28,
            "x1": "0"
        }),
        new NinjaItemBase(25, <NinjaHandItemModel>{
            "internalName": "NjGl0",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Leather_Gloves"),
            "handKind": 0,
            "baseValue": 5,
            "x1": "0"
        }),
        new NinjaItemBase(26, <NinjaHandItemModel>{
            "internalName": "NjGl1",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Chainmail_Gloves"),
            "handKind": 0,
            "baseValue": 7,
            "x1": "0"
        }),
        new NinjaItemBase(27, <NinjaHandItemModel>{
            "internalName": "NjGl2",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Thundergloves"),
            "handKind": 0,
            "baseValue": 10,
            "x1": "0"
        }),
        new NinjaItemBase(28, <NinjaCharmModel>{
            "internalName": "NjTr0",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Ninja_Log"),
            "x1": "0",
            "baseValue": 8,
            "bonus": new GameText("If_detected,_+{%_chance_to_not_be_knocked_out"),
            "growth": 13
        }),
        new NinjaItemBase(29, <NinjaCharmModel>{
            "internalName": "NjTr1",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Taunting_Mark"),
            "x1": "1",
            "baseValue": 10,
            "bonus": new GameText("If_another_ninja_on_this_floor_is_detected,_you_are_instead_(if_youre_not_already_KO'd)_Also,_-{%_KO_time"),
            "growth": 40
        }),
        new NinjaItemBase(30, <NinjaCharmModel>{
            "internalName": "NjTr2",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Yellow_Belt"),
            "x1": "2",
            "baseValue": 5,
            "bonus": new GameText("Performs_actions_+{%_faster._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_doubled"),
            "growth": 30
        }),
        new NinjaItemBase(31, <NinjaCharmModel>{
            "internalName": "NjTr3",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Strange_Comb"),
            "x1": "3",
            "baseValue": 5,
            "bonus": new GameText("Gives_all_EXP_earned_to_ninja_with_highest_Sneak_LV._Also,_+{%_Sneaking_EXP"),
            "growth": 50
        }),
        new NinjaItemBase(32, <NinjaCharmModel>{
            "internalName": "NjTr4",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Silk_Veil"),
            "x1": "4",
            "baseValue": 20,
            "bonus": new GameText("Gives_you_}x_Total_Stealth"),
            "growth": 1000
        }),
        new NinjaItemBase(33, <NinjaCharmModel>{
            "internalName": "NjTr5",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Meteorite"),
            "x1": "5",
            "baseValue": 15,
            "bonus": new GameText("Boosts_Item_Find_Chance_by_+{%,_but_you_gain_no_Sneaking_Exp"),
            "growth": 50
        }),
        new NinjaItemBase(34, <NinjaCharmModel>{
            "internalName": "NjTr6",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Shiny_Smoke"),
            "x1": "6",
            "baseValue": 20,
            "bonus": new GameText("Find_+{%_more_Jade_coins._If_you_have_0%_Detection_Rate,_this_bonus_is_doubled"),
            "growth": 200
        }),
        new NinjaItemBase(35, <NinjaCharmModel>{
            "internalName": "NjTr7",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Scroll_of_Power"),
            "x1": "7",
            "baseValue": 30,
            "bonus": new GameText("+{%_Sneaking_EXP,_Jade_Coins,_and_Total_Stealth._Can_only_be_equipped_by_one_ninja_at_a_time"),
            "growth": 300
        }),
        new NinjaItemBase(36, <NinjaCharmModel>{
            "internalName": "NjTr8",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Smoke_Bomb"),
            "x1": "8",
            "baseValue": 15,
            "bonus": new GameText("All_other_Ninjas_on_same_floor_get_+{%_Stealth"),
            "growth": 400
        }),
        new NinjaItemBase(37, <NinjaCharmModel>{
            "internalName": "NjTr9",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Coin"),
            "x1": "9",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_find_}x_Jade_Coins._Doesn't_stack_with_other_Gold_Coins"),
            "growth": 100
        }),
        new NinjaItemBase(38, <NinjaCharmModel>{
            "internalName": "NjTr10",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Eye"),
            "x1": "10",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Sneaking_EXP._Doesn't_stack_with_other_Gold_Eyes"),
            "growth": 200
        }),
        new NinjaItemBase(39, <NinjaCharmModel>{
            "internalName": "NjTr11",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Coupon"),
            "x1": "11",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_Ninja_Knowledge_is_{%_cheaper._Doesn't_stack_with_other_Gold_Coupons"),
            "growth": 60
        }),
        new NinjaItemBase(40, <NinjaCharmModel>{
            "internalName": "NjTr12",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Scroll"),
            "x1": "12",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_most_charms_give_}x_higher_bonus_than_displayed._Doesn't_stack_with_other_Gold_Scrolls"),
            "growth": 125
        }),
        new NinjaItemBase(41, <NinjaCharmModel>{
            "internalName": "NjTr13",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Blue_Belt"),
            "x1": "13",
            "baseValue": 10,
            "bonus": new GameText("Gives_+{%_Sneaking_EXP._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled"),
            "growth": 200
        }),
        new NinjaItemBase(42, <NinjaCharmModel>{
            "internalName": "NjTr14",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Green_Belt"),
            "x1": "14",
            "baseValue": 10,
            "bonus": new GameText("Find_+{%_more_Jade_Coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled."),
            "growth": 200
        }),
        new NinjaItemBase(43, <NinjaCharmModel>{
            "internalName": "NjTr15",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Goodie_Bag"),
            "x1": "15",
            "baseValue": 25,
            "bonus": new GameText("Find_+{%_more_Jade_Coins."),
            "growth": 250
        }),
        new NinjaItemBase(44, <NinjaCharmModel>{
            "internalName": "NjTr16",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Lotus_Flower"),
            "x1": "16",
            "baseValue": 25,
            "bonus": new GameText("All_other_Ninjas_on_same_floor_get_+{%_Stealth"),
            "growth": 700
        }),
        new NinjaItemBase(45, <NinjaCharmModel>{
            "internalName": "NjTr17",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Rosaries"),
            "x1": "17",
            "baseValue": 35,
            "bonus": new GameText("Gives_you_}x_Total_Stealth"),
            "growth": 1700
        }),
        new NinjaItemBase(46, <NinjaCharmModel>{
            "internalName": "NjTr18",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Dagger"),
            "x1": "18",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Damage._Doesn't_stack_with_other_Gold_Daggers"),
            "growth": 200
        }),
        new NinjaItemBase(47, <NinjaCharmModel>{
            "internalName": "NjTr19",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Black_Belt"),
            "x1": "19",
            "baseValue": 20,
            "bonus": new GameText("+{%_Sneaking_EXP_and_Jade_coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled."),
            "growth": 400
        }),
        new NinjaItemBase(48, <NinjaCharmModel>{
            "internalName": "NjTr20",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Beads"),
            "x1": "20",
            "baseValue": 25,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Total_Stealth._Doesn't_stack_with_other_Gold_Beads"),
            "growth": 500
        }),
        new NinjaItemBase(49, <NinjaCharmModel>{
            "internalName": "NjTr21",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Star"),
            "x1": "21",
            "baseValue": 2,
            "bonus": new GameText("If_in_Inventory,_charms_found_have_a_+{_higher_Max_LV._Doesn't_stack_with_other_Gold_Stars"),
            "growth": 25
        }),
        new NinjaItemBase(50, <NinjaCharmModel>{
            "internalName": "NjTr22",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Sai"),
            "x1": "22",
            "baseValue": 4,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Dmg_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Sais"),
            "growth": 25
        }),
        new NinjaItemBase(51, <NinjaCharmModel>{
            "internalName": "NjTr23",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Envelope"),
            "x1": "23",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_find_+{%_Jade_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Envelope"),
            "growth": 50
        }),
        new NinjaItemBase(52, <NinjaCharmModel>{
            "internalName": "NjTr24",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Q_Mark"),
            "x1": "24",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_perform_actions_+{%_faster._Doesn't_stack_with_other_Gold_Q_Marks"),
            "growth": 30
        }),
        new NinjaItemBase(53, <NinjaGemstoneModel>{
            "internalName": "NjGem0",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Aquamarine"),
            "x1": "130",
            "baseValue": 40,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 10000
        }),
        new NinjaItemBase(54, <NinjaGemstoneModel>{
            "internalName": "NjGem1",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Malachite"),
            "x1": "70",
            "baseValue": 15,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 5000
        }),
        new NinjaItemBase(55, <NinjaGemstoneModel>{
            "internalName": "NjGem2",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Garnet"),
            "x1": "285",
            "baseValue": 12,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 2500
        }),
        new NinjaItemBase(56, <NinjaGemstoneModel>{
            "internalName": "NjGem3",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Starite"),
            "x1": "0",
            "baseValue": 5,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 200
        }),
        new NinjaItemBase(57, <NinjaGemstoneModel>{
            "internalName": "NjGem4",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Topaz"),
            "x1": "-35",
            "baseValue": 10,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 1000
        }),
        new NinjaItemBase(58, <NinjaGemstoneModel>{
            "internalName": "NjGem5",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Moissanite"),
            "x1": "230",
            "baseValue": 3,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 300
        }),
        new NinjaItemBase(59, <NinjaGemstoneModel>{
            "internalName": "NjGem6",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Emerald"),
            "x1": "70",
            "baseValue": 1,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 2500
        }),
        new NinjaItemBase(60, <NinjaGemstoneModel>{
            "internalName": "NjGem7",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Firefrost"),
            "x1": "290",
            "baseValue": 1,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 30
        }),
        new NinjaItemBase(61, <NinjaSymbolModel>{
            "internalName": "NjSym0",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Lesser_Symbol"),
            "x1": "4",
            "x2": "1",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "x3": "1"
        }),
        new NinjaItemBase(62, <NinjaSymbolModel>{
            "internalName": "NjSym1",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Modest_Symbol"),
            "x1": "4",
            "x2": "5",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "x3": "1"
        }),
        new NinjaItemBase(63, <NinjaSymbolModel>{
            "internalName": "NjSym2",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Grand_Symbol"),
            "x1": "4",
            "x2": "20",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "x3": "1"
        }),
        new NinjaItemBase(64, <NinjaPristineCharmModel>{
            "internalName": "NjTrP0",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sparkle_Log"),
            "x1": "0",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Total_DMG")
        }),
        new NinjaItemBase(65, <NinjaPristineCharmModel>{
            "internalName": "NjTrP1",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Fruit_Rolle"),
            "x1": "1",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_AGI")
        }),
        new NinjaItemBase(66, <NinjaPristineCharmModel>{
            "internalName": "NjTrP2",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Glowing_Veil"),
            "x1": "2",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Artifact_Find_Chance")
        }),
        new NinjaItemBase(67, <NinjaPristineCharmModel>{
            "internalName": "NjTrP3",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Cotton_Candy"),
            "x1": "3",
            "bonusValue": 15,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Drop_Rate")
        }),
        new NinjaItemBase(68, <NinjaPristineCharmModel>{
            "internalName": "NjTrP4",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sugar_Bomb"),
            "x1": "4",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_STR")
        }),
        new NinjaItemBase(69, <NinjaPristineCharmModel>{
            "internalName": "NjTrP5",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumm_Eye"),
            "x1": "5",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_LUK")
        }),
        new NinjaItemBase(70, <NinjaPristineCharmModel>{
            "internalName": "NjTrP6",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Bubblegum_Law"),
            "x1": "6",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Kill_per_Kill")
        }),
        new NinjaItemBase(71, <NinjaPristineCharmModel>{
            "internalName": "NjTrP7",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sour_Wowzer"),
            "x1": "7",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Sneaking_EXP_gain")
        }),
        new NinjaItemBase(72, <NinjaPristineCharmModel>{
            "internalName": "NjTrP8",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Crystal_Comb"),
            "x1": "8",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Bigger_Summoning_Winner_Bonuses")
        }),
        new NinjaItemBase(73, <NinjaPristineCharmModel>{
            "internalName": "NjTrP9",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Rock_Candy"),
            "x1": "9",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Farming_EXP_gain")
        }),
        new NinjaItemBase(74, <NinjaPristineCharmModel>{
            "internalName": "NjTrP10",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Lollipop_Law"),
            "x1": "10",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_WIS")
        }),
        new NinjaItemBase(75, <NinjaPristineCharmModel>{
            "internalName": "NjTrP11",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Taffy_Disc"),
            "x1": "11",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Higher_Overgrowth_Chance")
        }),
        new NinjaItemBase(76, <NinjaPristineCharmModel>{
            "internalName": "NjTrP12",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Stick_of_Chew"),
            "x1": "12",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_All_Essence_Generation")
        }),
        new NinjaItemBase(77, <NinjaPristineCharmModel>{
            "internalName": "NjTrP13",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Treat_Sack"),
            "x1": "13",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Jade_Coin_gain")
        }),
        new NinjaItemBase(78, <NinjaPristineCharmModel>{
            "internalName": "NjTrP14",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumm_Stick"),
            "x1": "14",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Golden_Food_bonus")
        }),
        new NinjaItemBase(79, <NinjaPristineCharmModel>{
            "internalName": "NjTrP15",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Lolly_Flower"),
            "x1": "15",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Printer_Output")
        }),
        new NinjaItemBase(80, <NinjaPristineCharmModel>{
            "internalName": "NjTrP16",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumball_Necklace"),
            "x1": "16",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Money_from_Monsters")
        }),
        new NinjaItemBase(81, <NinjaPristineCharmModel>{
            "internalName": "NjTrP17",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Liqorice_Rolle"),
            "x1": "17",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Bigger_Bonuses_of_Non_Misc_Stamps")
        }),
        new NinjaItemBase(82, <NinjaPristineCharmModel>{
            "internalName": "NjTrP18",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Glimmerchain"),
            "x1": "18",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Deathbringer_Bones")
        }),
        new NinjaItemBase(83, <NinjaPristineCharmModel>{
            "internalName": "NjTrP19",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Twinkle_Taffy"),
            "x1": "19",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Windwalker_Dust")
        }),
        new NinjaItemBase(84, <NinjaPristineCharmModel>{
            "internalName": "NjTrP20",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Jellypick"),
            "x1": "20",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Stamp_Doubler_Bonus")
        }),
        new NinjaItemBase(85, <NinjaPristineCharmModel>{
            "internalName": "NjTrP21",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Candy_Cache"),
            "x1": "21",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Villager_EXP")
        }),
        new NinjaItemBase(86, <NinjaPristineCharmModel>{
            "internalName": "NjTrP22",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Mystery_Fizz"),
            "x1": "22",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Arcane_Cultist_Tachyons")
        })    
]
}
