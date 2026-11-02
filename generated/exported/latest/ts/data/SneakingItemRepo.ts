import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { SneakingCharmModel } from '../model/sneakingCharmModel';
import { SneakingGemstoneModel } from '../model/sneakingGemstoneModel';
import { SneakingHandItemModel } from '../model/sneakingHandItemModel';
import { SneakingHatModel } from '../model/sneakingHatModel';
import { SneakingItemModel } from '../model/sneakingItemModel';
import { SneakingPristineCharmModel } from '../model/sneakingPristineCharmModel';
import { SneakingSymbolModel } from '../model/sneakingSymbolModel';

export class SneakingItemBase { constructor(public index: number, public data: AnySneakingItemModel) { } }



export const initSneakingItemRepo = () => {
    return [    
        new SneakingItemBase(0, <SneakingHatModel>{
            "internalName": "NjItem0",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Straw_Hat"),
            "picture": 0,
            "description": new GameText("A_basic_hat_made_of_straw_held_together_by_string!")
        }),
        new SneakingItemBase(1, <SneakingHatModel>{
            "internalName": "NjItem1",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Wig_Bandana"),
            "picture": 1,
            "description": new GameText("Really_makes_you_FEEL_like_you_have_cool_ninja_hair!")
        }),
        new SneakingItemBase(2, <SneakingHatModel>{
            "internalName": "NjItem2",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Funky_Hat"),
            "picture": 2,
            "description": new GameText("Woah_what_the_heck_is_this?_What_does_this_have_to_do_with_ninjas?")
        }),
        new SneakingItemBase(3, <SneakingHatModel>{
            "internalName": "NjItem3",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Reinforced_Headband"),
            "picture": 3,
            "description": new GameText("The_metal_plate_protects_against_downward_strikes_from_opponents!")
        }),
        new SneakingItemBase(4, <SneakingHatModel>{
            "internalName": "NjItem4",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Shogun_Helmet"),
            "picture": 4,
            "description": new GameText("Symbolizes_the_leader_of_feudalism_itself!")
        }),
        new SneakingItemBase(5, <SneakingHatModel>{
            "internalName": "NjItem5",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Gilded_Headband"),
            "picture": 5,
            "description": new GameText("It's_like_the_other_headband,_but_recoloured_to_save_time...")
        }),
        new SneakingItemBase(6, <SneakingHatModel>{
            "internalName": "NjItem6",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Bamboo_Hat"),
            "picture": 6,
            "description": new GameText("Shaved_bamboo_held_together_by_a_collective_desire_to_be_a_hat!")
        }),
        new SneakingItemBase(7, <SneakingHatModel>{
            "internalName": "NjItem7",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Festive_Beast_Mask"),
            "picture": 7,
            "description": new GameText("Calm_down_it's_not_real,_everyone_knows_masks_aren't_real!")
        }),
        new SneakingItemBase(8, <SneakingHatModel>{
            "internalName": "NjItem8",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Heiress_Headdress"),
            "picture": 8,
            "description": new GameText("It's_blue,_it's_ugly,_and_it_doesn't_deserve_a_full_descri")
        }),
        new SneakingItemBase(9, <SneakingHatModel>{
            "internalName": "NjItem9",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Spirited_Mane"),
            "picture": 9,
            "description": new GameText("Elicits_a_sense_of_awe_in_all_who_gaze_upon_it.")
        }),
        new SneakingItemBase(10, <SneakingHatModel>{
            "internalName": "NjItem10",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Fiery_Mane"),
            "picture": 10,
            "description": new GameText("Elicits_a_sense_of_awe_in_all_who_gaze_upon_it,_but_like,_red.")
        }),
        new SneakingItemBase(11, <SneakingHatModel>{
            "internalName": "NjItem11",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Guardian_Mane"),
            "picture": 11,
            "description": new GameText("Really_makes_you_FEEL_like_you_have_endgame_monster_hair!")
        }),
        new SneakingItemBase(12, <SneakingHatModel>{
            "internalName": "NjItem12",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Fanned_Blossomage"),
            "picture": 12,
            "description": new GameText("Bowing_to_someone_with_this_on_will_really_blow_them_away!")
        }),
        new SneakingItemBase(13, <SneakingHatModel>{
            "internalName": "NjItem13",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Dainty_Brim"),
            "picture": 13,
            "description": new GameText("Fancy_a_spot_of_tea_daaahling?_Be_a_dear_and_pass_the_crumpets!")
        }),
        new SneakingItemBase(14, <SneakingHatModel>{
            "internalName": "NjItem14",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Charcoal_Hat"),
            "picture": 14,
            "description": new GameText("A_basic_hat_made_of_straw,_with_some_charcoal_tossed_in.")
        }),
        new SneakingItemBase(15, <SneakingHatModel>{
            "internalName": "Blank",
            "kind": NinjaItemKindEnum.Hat,
            "name": new GameText("Nothing"),
            "picture": 0,
            "description": new GameText("0")
        }),
        new SneakingItemBase(16, <SneakingHandItemModel>{
            "internalName": "NjWep0",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Wood_Nunchaku"),
            "handKind": 1,
            "baseValue": 10,
            "equippedValue": "0"
        }),
        new SneakingItemBase(17, <SneakingHandItemModel>{
            "internalName": "NjWep5",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Bamboo_Nunchaku"),
            "handKind": 1,
            "baseValue": 23,
            "equippedValue": "1"
        }),
        new SneakingItemBase(18, <SneakingHandItemModel>{
            "internalName": "NjWep6",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Charcoal_Nunchaku"),
            "handKind": 1,
            "baseValue": 45,
            "equippedValue": "2"
        }),
        new SneakingItemBase(19, <SneakingHandItemModel>{
            "internalName": "NjWep7",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Ignited_Nunchaku"),
            "handKind": 1,
            "baseValue": 80,
            "equippedValue": "3"
        }),
        new SneakingItemBase(20, <SneakingHandItemModel>{
            "internalName": "NjWep8",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Spiral_Nunchaku"),
            "handKind": 1,
            "baseValue": 110,
            "equippedValue": "4"
        }),
        new SneakingItemBase(21, <SneakingHandItemModel>{
            "internalName": "NjWep1",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Basic_Kunai"),
            "handKind": 2,
            "baseValue": 5,
            "equippedValue": "0"
        }),
        new SneakingItemBase(22, <SneakingHandItemModel>{
            "internalName": "NjWep2",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Jagged_Kunai"),
            "handKind": 2,
            "baseValue": 9,
            "equippedValue": "0"
        }),
        new SneakingItemBase(23, <SneakingHandItemModel>{
            "internalName": "NjWep3",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Serrated_Kunai"),
            "handKind": 2,
            "baseValue": 16,
            "equippedValue": "0"
        }),
        new SneakingItemBase(24, <SneakingHandItemModel>{
            "internalName": "NjWep4",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Damascus_Kunai"),
            "handKind": 2,
            "baseValue": 28,
            "equippedValue": "0"
        }),
        new SneakingItemBase(25, <SneakingHandItemModel>{
            "internalName": "NjGl0",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Leather_Gloves"),
            "handKind": 0,
            "baseValue": 5,
            "equippedValue": "0"
        }),
        new SneakingItemBase(26, <SneakingHandItemModel>{
            "internalName": "NjGl1",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Chainmail_Gloves"),
            "handKind": 0,
            "baseValue": 7,
            "equippedValue": "0"
        }),
        new SneakingItemBase(27, <SneakingHandItemModel>{
            "internalName": "NjGl2",
            "kind": NinjaItemKindEnum.Hand,
            "name": new GameText("Thundergloves"),
            "handKind": 0,
            "baseValue": 10,
            "equippedValue": "0"
        }),
        new SneakingItemBase(28, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 13,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr0",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Ninja_Log"),
            "charmNumber": "0",
            "baseValue": 8,
            "bonus": new GameText("If_detected,_+{%_chance_to_not_be_knocked_out"),
            "growth": 13
        }),
        new SneakingItemBase(29, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr1",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Taunting_Mark"),
            "charmNumber": "1",
            "baseValue": 10,
            "bonus": new GameText("If_another_ninja_on_this_floor_is_detected,_you_are_instead_(if_youre_not_already_KO'd)_Also,_-{%_KO_time"),
            "growth": 40
        }),
        new SneakingItemBase(30, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr2",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Yellow_Belt"),
            "charmNumber": "2",
            "baseValue": 5,
            "bonus": new GameText("Performs_actions_+{%_faster._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_doubled"),
            "growth": 30
        }),
        new SneakingItemBase(31, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr3",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Strange_Comb"),
            "charmNumber": "3",
            "baseValue": 5,
            "bonus": new GameText("Gives_all_EXP_earned_to_ninja_with_highest_Sneak_LV._Also,_+{%_Sneaking_EXP"),
            "growth": 50
        }),
        new SneakingItemBase(32, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr4",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Silk_Veil"),
            "charmNumber": "4",
            "baseValue": 20,
            "bonus": new GameText("Gives_you_}x_Total_Stealth"),
            "growth": 1000
        }),
        new SneakingItemBase(33, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr5",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Meteorite"),
            "charmNumber": "5",
            "baseValue": 15,
            "bonus": new GameText("Boosts_Item_Find_Chance_by_+{%,_but_you_gain_no_Sneaking_Exp"),
            "growth": 50
        }),
        new SneakingItemBase(34, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr6",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Shiny_Smoke"),
            "charmNumber": "6",
            "baseValue": 20,
            "bonus": new GameText("Find_+{%_more_Jade_coins._If_you_have_0%_Detection_Rate,_this_bonus_is_doubled"),
            "growth": 200
        }),
        new SneakingItemBase(35, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr7",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Scroll_of_Power"),
            "charmNumber": "7",
            "baseValue": 30,
            "bonus": new GameText("+{%_Sneaking_EXP,_Jade_Coins,_and_Total_Stealth._Can_only_be_equipped_by_one_ninja_at_a_time"),
            "growth": 300
        }),
        new SneakingItemBase(36, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 400,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr8",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Smoke_Bomb"),
            "charmNumber": "8",
            "baseValue": 15,
            "bonus": new GameText("All_other_Ninjas_on_same_floor_get_+{%_Stealth"),
            "growth": 400
        }),
        new SneakingItemBase(37, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr9",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Coin"),
            "charmNumber": "9",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_find_}x_Jade_Coins._Doesn't_stack_with_other_Gold_Coins"),
            "growth": 100
        }),
        new SneakingItemBase(38, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr10",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Eye"),
            "charmNumber": "10",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Sneaking_EXP._Doesn't_stack_with_other_Gold_Eyes"),
            "growth": 200
        }),
        new SneakingItemBase(39, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr11",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Coupon"),
            "charmNumber": "11",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_Ninja_Knowledge_is_{%_cheaper._Doesn't_stack_with_other_Gold_Coupons"),
            "growth": 60
        }),
        new SneakingItemBase(40, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 125,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr12",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Scroll"),
            "charmNumber": "12",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_most_charms_give_}x_higher_bonus_than_displayed._Doesn't_stack_with_other_Gold_Scrolls"),
            "growth": 125
        }),
        new SneakingItemBase(41, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr13",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Blue_Belt"),
            "charmNumber": "13",
            "baseValue": 10,
            "bonus": new GameText("Gives_+{%_Sneaking_EXP._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled"),
            "growth": 200
        }),
        new SneakingItemBase(42, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr14",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Green_Belt"),
            "charmNumber": "14",
            "baseValue": 10,
            "bonus": new GameText("Find_+{%_more_Jade_Coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled."),
            "growth": 200
        }),
        new SneakingItemBase(43, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr15",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Goodie_Bag"),
            "charmNumber": "15",
            "baseValue": 25,
            "bonus": new GameText("Find_+{%_more_Jade_Coins."),
            "growth": 250
        }),
        new SneakingItemBase(44, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 700,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr16",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Lotus_Flower"),
            "charmNumber": "16",
            "baseValue": 25,
            "bonus": new GameText("All_other_Ninjas_on_same_floor_get_+{%_Stealth"),
            "growth": 700
        }),
        new SneakingItemBase(45, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 1700,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr17",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Rosaries"),
            "charmNumber": "17",
            "baseValue": 35,
            "bonus": new GameText("Gives_you_}x_Total_Stealth"),
            "growth": 1700
        }),
        new SneakingItemBase(46, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr18",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Dagger"),
            "charmNumber": "18",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Damage._Doesn't_stack_with_other_Gold_Daggers"),
            "growth": 200
        }),
        new SneakingItemBase(47, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 400,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr19",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Black_Belt"),
            "charmNumber": "19",
            "baseValue": 20,
            "bonus": new GameText("+{%_Sneaking_EXP_and_Jade_coins._If_there_are_no_other_ninjas_on_floor,_this_bonus_is_tripled."),
            "growth": 400
        }),
        new SneakingItemBase(48, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr20",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Beads"),
            "charmNumber": "20",
            "baseValue": 25,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Total_Stealth._Doesn't_stack_with_other_Gold_Beads"),
            "growth": 500
        }),
        new SneakingItemBase(49, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr21",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Star"),
            "charmNumber": "21",
            "baseValue": 2,
            "bonus": new GameText("If_in_Inventory,_charms_found_have_a_+{_higher_Max_LV._Doesn't_stack_with_other_Gold_Stars"),
            "growth": 25
        }),
        new SneakingItemBase(50, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr22",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Sai"),
            "charmNumber": "22",
            "baseValue": 4,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_get_+{%_Nunchaku_Dmg_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Sais"),
            "growth": 25
        }),
        new SneakingItemBase(51, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr23",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Envelope"),
            "charmNumber": "23",
            "baseValue": 5,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_find_+{%_Jade_Per_10_Sneak_LV._Doesn't_stack_with_other_Gold_Envelope"),
            "growth": 50
        }),
        new SneakingItemBase(52, <SneakingCharmModel>{
            "bonusCurve": {
                "kind": "charm",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "internalName": "NjTr24",
            "kind": NinjaItemKindEnum.Charm,
            "name": new GameText("Gold_Q_Mark"),
            "charmNumber": "24",
            "baseValue": 3,
            "bonus": new GameText("If_in_Inventory,_all_ninjas_perform_actions_+{%_faster._Doesn't_stack_with_other_Gold_Q_Marks"),
            "growth": 30
        }),
        new SneakingItemBase(53, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 40,
                "every": 0,
                "x1": 10000,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem0",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Aquamarine"),
            "particleHue": "130",
            "baseValue": 40,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 10000,
            "bonus": new GameText("{}%_Stealth_@_for_all_Ninjas")
        }),
        new SneakingItemBase(54, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 15,
                "every": 0,
                "x1": 5000,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem1",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Malachite"),
            "particleHue": "70",
            "baseValue": 15,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 5000,
            "bonus": new GameText("{}%_Jade_@_Gain")
        }),
        new SneakingItemBase(55, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 12,
                "every": 0,
                "x1": 2500,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem2",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Garnet"),
            "particleHue": "285",
            "baseValue": 12,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 2500,
            "bonus": new GameText("{}%_Damage_@_to_Doors")
        }),
        new SneakingItemBase(56, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 5,
                "every": 0,
                "x1": 200,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem3",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Starite"),
            "particleHue": "0",
            "baseValue": 5,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 200,
            "bonus": new GameText("+}%_Gold_@_Charm_Bonus")
        }),
        new SneakingItemBase(57, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 10,
                "every": 0,
                "x1": 1000,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem4",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Topaz"),
            "particleHue": "-35",
            "baseValue": 10,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 1000,
            "bonus": new GameText("{}%_Sneak_@_EXP_Gain")
        }),
        new SneakingItemBase(58, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 3,
                "every": 0,
                "x1": 300,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem5",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Moissanite"),
            "particleHue": "230",
            "baseValue": 3,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 300,
            "bonus": new GameText("{}%_Bonuses_@_from_Gemstones")
        }),
        new SneakingItemBase(59, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 1,
                "every": 0,
                "x1": 2500,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem6",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Emerald"),
            "particleHue": "70",
            "baseValue": 1,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 2500,
            "bonus": new GameText("$%_Cheaper_@_Upgrades")
        }),
        new SneakingItemBase(60, <SneakingGemstoneModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 1,
                "every": 0,
                "x1": 30,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "internalName": "NjGem7",
            "kind": NinjaItemKindEnum.Gemstone,
            "name": new GameText("Firefrost"),
            "particleHue": "290",
            "baseValue": 1,
            "description": new GameText("Hold_down_to_add_this_Gemstone_to_your_collection._View_collection_and_bonuses_in_Ninja_Knowledge."),
            "scale": 30,
            "bonus": new GameText("{}_Higher_@_Charm_LVs")
        }),
        new SneakingItemBase(61, <SneakingSymbolModel>{
            "internalName": "NjSym0",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Lesser_Symbol"),
            "particleHue": "4",
            "chanceMultiplier": "1",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "unreadColumn5": "1"
        }),
        new SneakingItemBase(62, <SneakingSymbolModel>{
            "internalName": "NjSym1",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Modest_Symbol"),
            "particleHue": "4",
            "chanceMultiplier": "5",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "unreadColumn5": "1"
        }),
        new SneakingItemBase(63, <SneakingSymbolModel>{
            "internalName": "NjSym2",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Grand_Symbol"),
            "particleHue": "4",
            "chanceMultiplier": "20",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "unreadColumn5": "1"
        }),
        new SneakingItemBase(64, <SneakingSymbolModel>{
            "internalName": "NjSym3",
            "kind": NinjaItemKindEnum.Symbol,
            "name": new GameText("Supra_Symbol"),
            "particleHue": "4",
            "chanceMultiplier": "50",
            "description": new GameText("Hold_down_for_a_{_chance_to_boost_this_slot_to_Lv_}._Charms_here_will_then_give_a_$x_higher_bonus!"),
            "unreadColumn5": "1"
        }),
        new SneakingItemBase(65, <SneakingPristineCharmModel>{
            "internalName": "NjTrP0",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sparkle_Log"),
            "charmNumber": "0",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Total_DMG")
        }),
        new SneakingItemBase(66, <SneakingPristineCharmModel>{
            "internalName": "NjTrP1",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Fruit_Rolle"),
            "charmNumber": "1",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_AGI")
        }),
        new SneakingItemBase(67, <SneakingPristineCharmModel>{
            "internalName": "NjTrP2",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Glowing_Veil"),
            "charmNumber": "2",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Artifact_Find_Chance")
        }),
        new SneakingItemBase(68, <SneakingPristineCharmModel>{
            "internalName": "NjTrP3",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Cotton_Candy"),
            "charmNumber": "3",
            "bonusValue": 15,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Drop_Rate")
        }),
        new SneakingItemBase(69, <SneakingPristineCharmModel>{
            "internalName": "NjTrP4",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sugar_Bomb"),
            "charmNumber": "4",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_STR")
        }),
        new SneakingItemBase(70, <SneakingPristineCharmModel>{
            "internalName": "NjTrP5",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumm_Eye"),
            "charmNumber": "5",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_LUK")
        }),
        new SneakingItemBase(71, <SneakingPristineCharmModel>{
            "internalName": "NjTrP6",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Bubblegum_Law"),
            "charmNumber": "6",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Kill_per_Kill")
        }),
        new SneakingItemBase(72, <SneakingPristineCharmModel>{
            "internalName": "NjTrP7",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Sour_Wowzer"),
            "charmNumber": "7",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Sneaking_EXP_gain")
        }),
        new SneakingItemBase(73, <SneakingPristineCharmModel>{
            "internalName": "NjTrP8",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Crystal_Comb"),
            "charmNumber": "8",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Bigger_Summoning_Winner_Bonuses")
        }),
        new SneakingItemBase(74, <SneakingPristineCharmModel>{
            "internalName": "NjTrP9",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Rock_Candy"),
            "charmNumber": "9",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Farming_EXP_gain")
        }),
        new SneakingItemBase(75, <SneakingPristineCharmModel>{
            "internalName": "NjTrP10",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Lollipop_Law"),
            "charmNumber": "10",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_WIS")
        }),
        new SneakingItemBase(76, <SneakingPristineCharmModel>{
            "internalName": "NjTrP11",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Taffy_Disc"),
            "charmNumber": "11",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Higher_Overgrowth_Chance")
        }),
        new SneakingItemBase(77, <SneakingPristineCharmModel>{
            "internalName": "NjTrP12",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Stick_of_Chew"),
            "charmNumber": "12",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_All_Essence_Generation")
        }),
        new SneakingItemBase(78, <SneakingPristineCharmModel>{
            "internalName": "NjTrP13",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Treat_Sack"),
            "charmNumber": "13",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Jade_Coin_gain")
        }),
        new SneakingItemBase(79, <SneakingPristineCharmModel>{
            "internalName": "NjTrP14",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumm_Stick"),
            "charmNumber": "14",
            "bonusValue": 50,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Golden_Food_bonus")
        }),
        new SneakingItemBase(80, <SneakingPristineCharmModel>{
            "internalName": "NjTrP15",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Lolly_Flower"),
            "charmNumber": "15",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Printer_Output")
        }),
        new SneakingItemBase(81, <SneakingPristineCharmModel>{
            "internalName": "NjTrP16",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Gumball_Necklace"),
            "charmNumber": "16",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Money_from_Monsters")
        }),
        new SneakingItemBase(82, <SneakingPristineCharmModel>{
            "internalName": "NjTrP17",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Liqorice_Rolle"),
            "charmNumber": "17",
            "bonusValue": 25,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Bigger_Bonuses_of_Non_Misc_Stamps")
        }),
        new SneakingItemBase(83, <SneakingPristineCharmModel>{
            "internalName": "NjTrP18",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Glimmerchain"),
            "charmNumber": "18",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Deathbringer_Bones")
        }),
        new SneakingItemBase(84, <SneakingPristineCharmModel>{
            "internalName": "NjTrP19",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Twinkle_Taffy"),
            "charmNumber": "19",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Windwalker_Dust")
        }),
        new SneakingItemBase(85, <SneakingPristineCharmModel>{
            "internalName": "NjTrP20",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Jellypick"),
            "charmNumber": "20",
            "bonusValue": 20,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("+{%_Stamp_Doubler_Bonus")
        }),
        new SneakingItemBase(86, <SneakingPristineCharmModel>{
            "internalName": "NjTrP21",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Candy_Cache"),
            "charmNumber": "21",
            "bonusValue": 40,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Villager_EXP")
        }),
        new SneakingItemBase(87, <SneakingPristineCharmModel>{
            "internalName": "NjTrP22",
            "kind": NinjaItemKindEnum.PristineCharm,
            "name": new GameText("Mystery_Fizz"),
            "charmNumber": "22",
            "bonusValue": 30,
            "description": new GameText("Hold_down_to_add_this_Pristine_Charm_to_your_collection_in_the_Lobby._Click_it_there_to_see_its_bonus."),
            "bonus": new GameText("}x_Extra_Arcane_Cultist_Tachyons")
        })    
]
}
