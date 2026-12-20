import { GameText } from '../model/gameText';
import { LimitedSpecialsOfferModel } from '../model/limitedSpecialsOfferModel';
import { LimitedSpecialsPeriodModel } from '../model/limitedSpecialsPeriodModel';

export class LimitedSpecialsPeriodBase { constructor(public index: number, public data: LimitedSpecialsPeriodModel) { } }



export const initLimitedSpecialsHistoryRepo = () => {
    return [    
        new LimitedSpecialsPeriodBase(0, <LimitedSpecialsPeriodModel>{
            "first": "0.1.60",
            "last": "0.1.61",
            "started": "2022-07-11",
            "ended": "2022-09-15",
            "builds": [
                "0.1.60",
                "0.1.61"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM_WING_EQUIP"),
                    "description": new GameText("Gives_you_one_of_the_following:_Angel_Wings_(+11%_AFK_gains),_Easter_Eggs_(+10%_Total_Dmg),_Amarok_Backstabber_(+10%_Def),_Efaunt_Tusks_(+10%_Efficiency),_Chizoar_Shards_(+8%_Total_Dmg),_or_Troll_Scales_(+6%_All_Stat)"),
                    "cost": 950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain20",
                    "name": new GameText("STAR_BLOBULTYE_KEYCHAIN"),
                    "description": new GameText("Gives_you_a_top_tier_Star_Blobulyte_Keychain_with_+11%_Total_Damage_bonus._Keychains_are_equipped_on_the_2nd_equipment_page!"),
                    "cost": 850,
                    "costIncrement": 250,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_CANDY"),
                    "description": new GameText("Gives_1_Cosmic_Time_Candy,_which_can_give_up_to_500_HOURS_of_AFK_time!_On_average,_it_will_give_24_hrs."),
                    "cost": 300,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(1, <LimitedSpecialsPeriodModel>{
            "first": "0.1.61a",
            "last": "0.1.71a",
            "started": "2022-09-15",
            "ended": "2023-01-10",
            "builds": [
                "0.1.61a",
                "0.1.61b",
                "0.1.70",
                "0.1.70a",
                "0.1.70b",
                "0.1.71",
                "0.1.71a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP19",
                    "name": new GameText("RANDOM_BOSS_OBOL"),
                    "description": new GameText("Gives_you_one_of_the_following_obols:_Amarok_Obol_(+4%_Defence),_Efaunt_Obol_(+5%_Boss_Damage),_Slush_Obol_(+3%_Skill_Effic),_Chizoar_Obol_(+4%_Total_Damage),_or_Troll_Obol_(+3%_All_Stats)"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_LIQUID_CAULDRON"),
                    "description": new GameText("Turns_your_1st_liquid_cauldron_into_a_dragonic_cauldron,_giving_it_2x_Liquid_Capacity._(Note:_The_cauldron_will_only_change_visually_if_you_have_the_bleach_one._The_2x_cap_will_apply_regardless)"),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("IDLE_SKILLING_KEYCHAIN"),
                    "description": new GameText("Gives_you_a_random_Idle_Skilling_keychain_with_up_to_+12%_AFK_Gain!_Keychains_are_equipped_on_the_2nd_equipment_page!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(2, <LimitedSpecialsPeriodModel>{
            "first": "0.1.72",
            "last": "0.1.73",
            "started": "2023-01-10",
            "ended": "2023-01-30",
            "builds": [
                "0.1.72",
                "0.1.73"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings33",
                    "name": new GameText("WORLD_2_KILLER_RING"),
                    "description": new GameText("Helps_you_reach_world_3_faster!_When_Equipped,_gives_+30%_Kills_so_you_can_open_portals_way_faster,_but_ONLY_IN_WORLD_2."),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILLER_RING"),
                    "description": new GameText("Helps_you_reach_world_4_faster!_When_Equipped,_gives_+30%_Kills_for_things_like_opening_portals_and_Deathnote,_but_ONLY_IN_WORLD_3."),
                    "cost": 700,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILLER_RING"),
                    "description": new GameText("Helps_you_reach_world_5_faster!_When_Equipped,_gives_+30%_Kills_for_things_like_opening_portals_and_Deathnote,_but_ONLY_IN_WORLD_4."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT_MOON_EXP_PENDANT"),
                    "description": new GameText("Gives_+35%_EXP_gain_when_killing_monsters!_Level_up_more,_get_more_talent_points..._go_harder,_get_better,_go_faster,_get_stronger!_Also_gives_+5%_monster_respawn_cuz_why_not_lol"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_CANDY"),
                    "description": new GameText("Gives_1_Cosmic_Time_Candy,_which_can_give_up_to_500_HOURS_of_AFK_time!_On_average,_it_will_give_24_hrs."),
                    "cost": 300,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(3, <LimitedSpecialsPeriodModel>{
            "first": "0.1.74",
            "last": "0.1.74",
            "started": "2023-01-30",
            "ended": "2023-02-10",
            "builds": [
                "0.1.74"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ObolHyper0",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM_CAPE_EQUIP"),
                    "description": new GameText("Gives_you_a_random_cape_in_the_game!_Can_be_any_of_the_following:_Angel_Wings_(+11%_afk_gains),_Eggs_(+10%_dmg),_Amarok_(+10%_Def),_Efaunt_(+10%_Eff),_Chizoar_(+8%_dmg),_Troll_(+6%_all_stat),_Molten_(+30%_drop_chance)"),
                    "cost": 950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY"),
                    "description": new GameText("Thy_most_coveted_of_all_candies!_Gives_72_hours_of_AFK_gains_instantly,_guaranteed!_"),
                    "cost": 580,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(4, <LimitedSpecialsPeriodModel>{
            "first": "0.1.75",
            "last": "0.1.75b",
            "started": "2023-02-10",
            "ended": "2023-02-23",
            "builds": [
                "0.1.75",
                "0.1.75a",
                "0.1.75b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ObolHyper0",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Timecandy5",
                    "name": new GameText("FREEBIE_CANDY"),
                    "description": new GameText("Hey_kid,_how_bout_we_get_you_a_nice_lil_time_candy_for_the_road_eh?_It's_on_the_house..._plus_a_small_freebie_fee_of_course."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest40",
                    "name": new GameText("VALENSLIME_BOXES"),
                    "description": new GameText("100_Choco_Boxes_to_open!_Average_rewards_are_60_HOURS_of_Time_Candy,_over_100_gems,_and_a_20%_chance_at_a_Rose_Cape!_YOU_CAN_ONLY_GET_3_ROSE_CAPES,_so_maybe_don't_buy_after_you_get_all_3!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 100
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE_CAPTAIN_CAP"),
                    "description": new GameText("Avast_mateys,_this_here_premium_hat_has_got_a_+10%_DROP_RATE_bonus,_so_it_be_extra_pricey,_yarrgh!"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats80",
                    "name": new GameText("CORGI_TOPPER_HAT"),
                    "description": new GameText("It's_SO_CUTE_OMG!!!_The_little_fella_is_a_premium_hat_that_sits_atop_your_head!"),
                    "cost": 400,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats33",
                    "name": new GameText("PAPER_BAG_HAT"),
                    "description": new GameText("Shame._Guilt._Sadness._Premium_Hat._Pain._Degredation."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(5, <LimitedSpecialsPeriodModel>{
            "first": "0.1.76",
            "last": "0.1.76a",
            "started": "2023-02-23",
            "ended": "2023-03-03",
            "builds": [
                "0.1.76",
                "0.1.76a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP26",
                    "name": new GameText("ANCIENT_ARTIFACT"),
                    "description": new GameText("Upgrades_a_random_artifact_you_own_to_its_ANCIENT_form!_You_can_now_buy_these_in_the_World_5_Gemshop_section,_but_I'll_offer_you_one_here_at_a_sweet_15%_Discount!"),
                    "cost": 670,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Pearl6",
                    "name": new GameText("PAIR_OF_PEARLS"),
                    "description": new GameText("You_found_a_pair_of_what_now?_Where'd_you_find_those,_I_don't_remember_stocking_them..._well,_does_it_have_a_price_tag?_No?_Eh_lets_just_call_it_1_gem..._but_the_2nd_one_is_gonna_cost_ya_extra!"),
                    "cost": 1,
                    "costIncrement": 1,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_LIQUID_CAULDRON"),
                    "description": new GameText("Turns_your_1st_Liquid_Cauldron_into_a_Dragonic_Cauldron,_or_2nd_Liquid_Cauldron_if_you_bought_this_before._Dragonic_Cauldrons_give_2x_Liquid_Capacity,_a_bonus_which_stacks_with_the_1.5x_from_Bleach_Liquid_Cauldrons."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Quest40",
                    "name": new GameText("VALENSLIME_BOXES"),
                    "description": new GameText("100_Choco_Boxes_to_open!_Average_rewards_are_60_HOURS_of_Time_Candy_over_100_gems,_and_a_20%_Chance_at_a_Rose_Cape!_YOU_CAN_ONLY_GET_3_ROSE_CAPES,_so_maybe_don't_buy_after_you_get_all_3_capes!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 100
                },
                {
                    "slot": 5,
                    "item": "GemP19",
                    "name": new GameText("RANDOM_BOSS_OBOL"),
                    "description": new GameText("Gives_you_one_of_the_Following_Obols:_Amarok_Obol_(+4%_DEF),_Efaunt_Obol_(+5%_Boss_Damage),_Slush_Obol_(+3%_Skill_Efficiency),_Chizoar_Obol_(+4%_Total_Damage),_or_Troll_Obol_(+3%_ALL_STAT)"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 844,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(6, <LimitedSpecialsPeriodModel>{
            "first": "0.1.77",
            "last": "0.1.78c",
            "started": "2023-03-03",
            "ended": "2023-03-31",
            "builds": [
                "0.1.77",
                "0.1.78",
                "0.1.78a",
                "0.1.78b",
                "0.1.78c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL_SORCERER_HAT"),
                    "description": new GameText("You_can't_be_a_real_sorcerer_without_a_big_wizard_hat!_Comes_with_a_+5%_All_Stats_bonus,_so_your_STR_AGI_WIS_LUK_will_be_in_good_hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP_RATE_KEYCHAIN"),
                    "description": new GameText("This_keychain_comes_with_+25%_Drop_Rate_bonus!_Currently,_the_best_possible_Drop_Rate_keychain_is_16%,_so_this_is_the_best_Drop_Rate_Keychain_in_the_game_yo!"),
                    "cost": 725,
                    "costIncrement": 200,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "CardPack5",
                    "name": new GameText("GALAXY_CARD_PACK"),
                    "description": new GameText("A_freebie_card_pack!_Please_check_the_CARDS_section_in_the_Gemshop,_it's_in_the_bottom_left_corner,_to_see_what_these_card_packs_have_in_'em!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN_CARD_PACK"),
                    "description": new GameText("World_5_card_packs_at_a_nearly_50%_off_sale!_Please_check_the_CARDS_section_in_the_Gemshop,_it's_in_the_bottom_left_corner,_to_see_what_these_card_packs_have_in_'em!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK_RING"),
                    "description": new GameText("_"),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(7, <LimitedSpecialsPeriodModel>{
            "first": "0.1.79",
            "last": "0.1.80a",
            "started": "2023-03-31",
            "ended": "2023-04-28",
            "builds": [
                "0.1.79",
                "0.1.79a",
                "0.1.80",
                "0.1.80a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Pearl6",
                    "name": new GameText("DIVINITY_PEARL"),
                    "description": new GameText("Gives_you_5_Divinity_Pearls,_which_give_40%_EXP_for_the_skill_that's_shown_in_the_corner_of_the_screen!"),
                    "cost": 200,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 5
                },
                {
                    "slot": 2,
                    "item": "Pearl5",
                    "name": new GameText("HOLY_PEARL"),
                    "description": new GameText("Gives_5_Holy_Pearls,_which_give_Class_EXP._The_amount_you_gain_is_based_on_your_Class_LV!_For_example,_Lv._100_would_give_37%_exp,_and_Lv._200_would_give_15%_Exp"),
                    "cost": 150,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 5
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 463,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest72",
                    "name": new GameText("BOTTLED_WIND"),
                    "description": new GameText("The_bottles_of_wind_will_guide_you_to_the_places_you_need_to_be,_but_will_never_quite_get_to.."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP16",
                    "name": new GameText("DUNGEON_DICE"),
                    "description": new GameText("Gives_you_5_rolls_of_the_Dungeon_Loot_Dice._Credits,_Flurbos,_and_Keychains_are_all_rewards!"),
                    "cost": 212,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 5
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats34",
                    "name": new GameText("PURPLE_PARASITE"),
                    "description": new GameText("This_little_fella's_name_is_Lamar,_and_it_wants_to_give_you_a_big_ol'_kiss_right_on_the_entirety_of_your_head!"),
                    "cost": 345,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(8, <LimitedSpecialsPeriodModel>{
            "first": "0.1.81",
            "last": "0.1.85a",
            "started": "2023-04-28",
            "ended": "2023-06-30",
            "builds": [
                "0.1.81",
                "0.1.81a",
                "0.1.81b",
                "0.1.81c",
                "0.1.81d",
                "0.1.81e",
                "0.1.81f",
                "0.1.82",
                "0.1.82a",
                "0.1.82b",
                "0.1.82c",
                "0.1.83",
                "0.1.85",
                "0.1.85a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT_MOON_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_+35%_Class_EXP_bonus,_+5%_Mob_Respawn_bonus,_+3_Weapon_Power,_and_+10_all_stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "ExpBalloon3",
                    "name": new GameText("LARGE_EXP_BALLOON"),
                    "description": new GameText("Gives_you_a_bundle_of_10_large_EXP_Balloon._These_give_you_some_experience_points,_kinda_neat."),
                    "cost": 610,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 10
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ17",
                    "name": new GameText("4_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_3_star_card_to_upgrade_it_to_4_stars!_You_can_use_it_on_any_3_star_card_you_have,_and_hey,_its_freakin_free,_so_I_will_be_offended_if_you_don't_buy_it!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY_TALKS_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(9, <LimitedSpecialsPeriodModel>{
            "first": "0.1.86",
            "last": "0.1.87a",
            "started": "2023-06-30",
            "ended": "2023-08-06",
            "builds": [
                "0.1.86",
                "0.1.87",
                "0.1.87a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 885,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain22",
                    "name": new GameText("MOB_RESPAWN_KEYCHAIN"),
                    "description": new GameText("This_keychain_comes_with_+20%_Mob_Respawn_bonus!_Currently,_the_best_possible_Mob_Respawn_keychain_is_12%,_so_this_is_the_best_Mob_Respawn_Keychain_in_the_game!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 445,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Ht",
                    "name": new GameText("HAT_PREMIUMIFIER"),
                    "description": new GameText("Holy_heck,_a_gemshop_freebie!_Turns_any_normal_hat_into_a_premium_hat!_This_is_the_same_item_buyable_in_the_Cosmetics_section,_but_I'm_putting_it_here_also_since_it_works_great_with_the_Premium_Hat_Swapper_Stone!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 375,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN_CARD_PACK"),
                    "description": new GameText("World_5_card_packs_at_50%_off_sale!_Please_check_the_CARDS_section_in_the_Gemshop,_it's_in_the_bottom_left_corner,_to_see_what_these_card_packs_have_in_'em!"),
                    "cost": 345,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE_CAPTAIN_CAP"),
                    "description": new GameText("Arr_matey,_this_thar_Premium_Hat_gives_+10%_Drop_Rate,_so_ye_can_get_back_to_plunderin'_across_the_7_seas..._er,_5_worlds!"),
                    "cost": 480,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(10, <LimitedSpecialsPeriodModel>{
            "first": "0.1.88",
            "last": "0.1.89",
            "started": "2023-08-06",
            "ended": "2023-09-16",
            "builds": [
                "0.1.88",
                "0.1.88a",
                "0.1.88b",
                "0.1.89"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Island1",
                    "name": new GameText("ISLAND_BOTTLES"),
                    "description": new GameText("Instantly_gain_10_bottles_for_buying_new_Island_Expeditions_at_the_Deepwater_Docks._These_will_be_directly_added_to_your_total."),
                    "cost": 310,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILL_RING"),
                    "description": new GameText("All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP12",
                    "name": new GameText("DISCOUNT_BALLS"),
                    "description": new GameText("100_regular_Arcade_balls,_but_at_a_33%_Discounted_Price!_Great_for_getting_more_gold_balls_to_buy_upgrades_with!"),
                    "cost": 185,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL_SORCERER_HAT"),
                    "description": new GameText("You_can't_be_a_real_sorcerer_without_a_big_wizard_hat!_Comes_with_a_+5%_All_Stats_bonus,_so_your_STR_AGI_WIS_LUK_will_be_in_good_hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT_MOON_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_+35%_Class_EXP_bonus,_+5%_Mob_Respawn_bonus,_+3_Weapon_Power,_and_+10_all_stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat5",
                    "name": new GameText("BUBBLE_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 375,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Pearl5",
                    "name": new GameText("HOLY_PEARL"),
                    "description": new GameText("Bro_someone_just_like,_dropped_these_off_here._I_have_NO_idea_where_they've_been,_if_you_want_them_just_take_them._Well,_gimme_a_gem_at_the_very_least_and_they're_yours!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("20%_OFF,_usually_costs_480!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(11, <LimitedSpecialsPeriodModel>{
            "first": "0.1.90",
            "last": "0.1.91",
            "started": "2023-09-16",
            "ended": "2023-10-21",
            "builds": [
                "0.1.90",
                "0.1.90a",
                "0.1.90b",
                "0.1.91"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Trophie",
                    "name": new GameText("BATTLE_TROPHIES"),
                    "description": new GameText("Gives_25_trophies_to_spend_in_the_Weekly_Battle_shop_on_new_UI!_Find_the_weekly_battle_in_World_2_town,_top_right."),
                    "cost": 650,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats49",
                    "name": new GameText("THE_CLASSIC"),
                    "description": new GameText("Oh_this?_Why,_this_is_only_the_PEAK_fashion_statement_in_all_of_IdleOn!_Influenced_by_trends_of_the_late_2000s,_its_back_and_hotter_than_ever!"),
                    "cost": 420,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("10%_OFF,_usually_costs_480!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 430,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "ExpBalloon3",
                    "name": new GameText("LARGE_EXP_BALLOON"),
                    "description": new GameText("The_classic_red_balloon_has_evaded_thousands_of_monkey_darts_just_to_get_here!_Just_like_they_are_free_of_their_monkey_torment,_they_are_all_free_in_cost!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("25%_OFF,_usually_costs_395!_A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 295,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM_CAPE_EQUIP"),
                    "description": new GameText("Gives_you_a_random_cape_equipment,_chosen_from_the_ENTIRE_pool_of_capes_in_the_game!_There_are_currently_13_capes,_check_the_wiki_if_you_want_exact_stats_on_all_of_them."),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 700,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(12, <LimitedSpecialsPeriodModel>{
            "first": "0.1.91a",
            "last": "0.1.91a",
            "started": "2023-10-21",
            "ended": "2024-02-16",
            "builds": [
                "0.1.91a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest79",
                    "name": new GameText("FALLOWEEN_TREATS"),
                    "description": new GameText("Gives_a_bundle_of_50_treats_to_open!_There_are_3_Falloween_masks_to_collect,_as_well_as_the_Falloween_Nametag_once_you_open_500_in_total!"),
                    "cost": 200,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(or_2nd_or_3rd_if_you_already_own_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemP13",
                    "name": new GameText("ARCADE_BALLZ"),
                    "description": new GameText("20%_OFF,_usually_costs_1250!_Gives_500_arcade_balls,_directly_into_your_arcade_to_be_dropped!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 480,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats89",
                    "name": new GameText("BORZOI_TOPPER"),
                    "description": new GameText("He_really_went_and_did_it_for_you,_what_a_good_boy!_He_sits_atop_your_head,_acting_as_a_nice_premium_hat."),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Trophie",
                    "name": new GameText("BATTLE_TROPHIES"),
                    "description": new GameText("15%_OFF!_Gives_25_trophies_to_spend_in_the_Weekly_Battle_shop_on_new_UI!_Find_the_weekly_battle_in_World_2_town,_top_right."),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Quest77",
                    "name": new GameText("GOLD_POCKETWATCH"),
                    "description": new GameText("Gives_you_a_pocketwatch_that_fast_forwards_a_day,_restocking_shops_and_triggering_various_daily_rewards_and_systems._One_use_only,_of_course."),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest76",
                    "name": new GameText("SILVER_POCKETWATCH"),
                    "description": new GameText("This_pocketwatch_on_the_other_hand_alters_your_daily_reset_time_forward_or_backward_by_15_mins,_your_choice._Silver_is_kinda_lame,_so_have_some_on_the_house!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(13, <LimitedSpecialsPeriodModel>{
            "first": "0.2.00",
            "last": "0.2.01a",
            "started": "2024-02-16",
            "ended": "2024-03-01",
            "builds": [
                "0.2.00",
                "0.2.01",
                "0.2.01a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!_30%_Faster_to_be_exact!"),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 840,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILL_RING"),
                    "description": new GameText("All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_4_faster!_30%_Faster_to_be_exact!"),
                    "cost": 720,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings33",
                    "name": new GameText("WORLD_2_KILL_RING"),
                    "description": new GameText("All_kills_in_World_2_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_3_faster!_30%_Faster_to_be_exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT_MOON_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_+42%_Class_EXP_bonus,_+5%_Mob_Respawn_bonus,_+3_Weapon_Power,_and_+10_all_stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs._@_20%_DISCOUNTED_PRICE"),
                    "cost": 319,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(14, <LimitedSpecialsPeriodModel>{
            "first": "0.2.02",
            "last": "0.2.03",
            "started": "2024-03-01",
            "ended": "2024-03-15",
            "builds": [
                "0.2.02",
                "0.2.03"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM_CAPE"),
                    "description": new GameText("Gives_you_a_random_cape,_it_could_be_any_one_of_them_currently_in_IdleOn!_There_are_14_possibilities,_including_the_ones_from_special_bundles!"),
                    "cost": 1400,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING_NAMETAG"),
                    "description": new GameText("Instead_of_telling_the_world_that_you_dropped_2500_gems_with_the_chat_ring,_show_them_with_this_nametag_instead!_Comes_with_a_40%_Drop_Rate_bonus."),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY_TALKS_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest77",
                    "name": new GameText("GOLD_POCKETWATCH"),
                    "description": new GameText("Gives_you_a_pocketwatch_that_fast_forwards_a_day,_restocking_shops_and_triggering_various_daily_rewards_and_systems._One_use_only,_of_course."),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY_MAYBE"),
                    "description": new GameText("READ_THIS_BEFORE_YOU_BUY._This_purchase_has_a_50%_chance_for_the_coveted_72_hr_candy,_and_a_50%_chance_to_just_be_a_lame_12_hour_candy._Ok_you_can_stop_reading_now."),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 16,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("10%_OFF_NORMAL_PRICE!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded!"),
                    "cost": 437,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP11",
                    "name": new GameText("FREE_BALLS"),
                    "description": new GameText("Excuse_me_sir,_but_would_you_be_interested_in_some_of_my_balls?_You_are??_Great!_I_have_some_here_just_for_you,_free_of_charge!_1_gem_fee_though."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP13",
                    "name": new GameText("BIGGY_ARCADE_BALLS"),
                    "description": new GameText("23%_OFF_NORMAL_PRICE!_500_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!"),
                    "cost": 962,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(15, <LimitedSpecialsPeriodModel>{
            "first": "0.2.04",
            "last": "0.2.07",
            "started": "2024-03-15",
            "ended": "2024-05-10",
            "builds": [
                "0.2.04",
                "0.2.04a",
                "0.2.04b",
                "0.2.04c",
                "0.2.04d",
                "0.2.04e",
                "0.2.05",
                "0.2.05a",
                "0.2.06",
                "0.2.07"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats80",
                    "name": new GameText("CORGI_HAT"),
                    "description": new GameText("_"),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!_30%_Faster_to_be_exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILL_RING"),
                    "description": new GameText("All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_4_faster!_30%_Faster_to_be_exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!_A_time_candy_that_gives_a_random_amount_of_time!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 18,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ17",
                    "name": new GameText("4_STAR_CARDIFIER"),
                    "description": new GameText("99.99999%_OFF_NORMAL_PRICE!_Use_this_on_a_3_star_card_to_upgrade_it_to_4_stars_instantly!_No_randomness_involved!_You'll_see_where_to_use_these_by_clicking_a_card_in_game."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(16, <LimitedSpecialsPeriodModel>{
            "first": "0.2.08",
            "last": "0.2.09a",
            "started": "2024-05-10",
            "ended": "2024-06-08",
            "builds": [
                "0.2.08",
                "0.2.09",
                "0.2.09a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(or_2nd_or_3rd_if_you_already_own_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation."),
                    "cost": 940,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM_CAPE"),
                    "description": new GameText("Gives_you_a_random_cape,_it_could_be_any_one_of_them_currently_in_IdleOn!_There_are_14_possibilities,_including_the_ones_from_special_bundles!_10%_OFF_NORMAL_PRICE!"),
                    "cost": 1260,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs._Click_on_them_in_game_to_see_specific_odds_and_possibilities!"),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 710,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("FREEBIE_ALERT!_Gives_you_a_random_Circle_Hyper_Obol!_The_possibilities_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(17, <LimitedSpecialsPeriodModel>{
            "first": "0.2.1",
            "last": "0.2.1",
            "started": "2024-06-08",
            "ended": "2024-06-20",
            "builds": [
                "0.2.1"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP36",
                    "name": new GameText("1_HOUR_OF_FEATHERS"),
                    "description": new GameText("Instantly_generate_1_hour_of_feathers_in_Orion's_Feather_Enterprise,_a_new_gameplay_feature_in_World_1!_WARNING:_Don't_buy_this_until_you_start_generating_feathers,_of_course!"),
                    "cost": 242,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER_NAMETAG"),
                    "description": new GameText("A_special_Nametag_equipment_you_can_put_on_any_character!_Comes_with_a_1.20x_Damage_bonus!_Sure,_it_won't_get_you_to_world_6_by_itself,_but_damage_number_WILL_go_up!"),
                    "cost": 1450,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("FREE!_OH_YEA!!!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILL_RING"),
                    "description": new GameText("All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("20%_OFF!_A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 27,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING_NAMETAG"),
                    "description": new GameText("A_very_special_Nametag_equipment_you_can_put_on_any_character!_Comes_with_+40%_Drop_Rate,_and_is_the_ULTIMATE_DRIP."),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentKeychain20",
                    "name": new GameText("DAMAGE_NAMETAG"),
                    "description": new GameText("This_keychain_comes_with_+25%_Total_Damage_bonus!_Damage_numbers_TO_THE_MOON!_AND_STARS..._SINCE_HE'S_HOLDING_A_STAR!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(18, <LimitedSpecialsPeriodModel>{
            "first": "0.2.1a",
            "last": "0.2.12a",
            "started": "2024-06-20",
            "ended": "2024-08-10",
            "builds": [
                "0.2.1a",
                "0.2.11",
                "0.2.12",
                "0.2.12a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP36",
                    "name": new GameText("1_HOUR_OF_FEATHERS"),
                    "description": new GameText("Instantly_generate_1_hour_of_fish_at_Poppy's_Fisheroo_Pool,_a_new_gameplay_feature_in_World_2!_WARNING:_Don't_buy_this_until_you_start_catching_fish,_or_you'll_get_1_hour_of_nothing!"),
                    "cost": 272,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "CardPack7",
                    "name": new GameText("MEGAFEATHER_NAMETAG"),
                    "description": new GameText("30%_OFF_NORMAL_PRICE!_Gives_you_1_World_6_cardpack._You_can_see_the_drop_table_in_the_Cards_section_of_the_gemshop."),
                    "cost": 495,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL_SORCERER_HAT"),
                    "description": new GameText("You_can't_be_a_real_sorcerer_without_a_big_wizard_hat!_Comes_with_a_+5%_All_Stats_bonus,_so_your_STR_AGI_WIS_LUK_will_be_in_good_hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest77",
                    "name": new GameText("GOLD_POCKETWATCH"),
                    "description": new GameText("Gives_you_a_pocketwatch_that_fast_forwards_a_day,_restocking_shops_and_triggering_various_daily_rewards_and_systems._This_wont_impact_Orion_the_Owl_or_Poppy_the_Kangaroo_Mouse,_nice_try."),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("99.9%_OFF!_FREEBIE!_A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(19, <LimitedSpecialsPeriodModel>{
            "first": "0.2.12b",
            "last": "0.2.12b",
            "started": "2024-08-10",
            "ended": "2024-11-07",
            "builds": [
                "0.2.12b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest88",
                    "name": new GameText("GOLDEN_OYSTER"),
                    "description": new GameText("Gives_you_1_Golden_Oyster,_which_has_a_65%_chance_to_give_1_to_7_Event_Points,_25%_chance_for_time_candy_or_balloons,_and_10%_chance_for_an_equipment_item!"),
                    "cost": 225,
                    "costIncrement": 0,
                    "maxPurchases": 42,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest49",
                    "name": new GameText("75_SUMMER_COOLERS"),
                    "description": new GameText("Gives_you_75_Summer_Coolers_to_open!"),
                    "cost": 510,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 75
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("10%_OFF_NORMAL_PRICE!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!_Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "CardPack4",
                    "name": new GameText("DUNGEON_CARD_PACK"),
                    "description": new GameText("FREEBIE_CARD_PACK!_Gives_you_a_Dungeon_card_pack_to_open,_for_dungeon_cards!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemP37",
                    "name": new GameText("2_HOURS_OF_FEATHERS"),
                    "description": new GameText("Instantly_generate_2_hours_of_feathers_at_Orion's_Feather_Enterprise,_a_new_gameplay_feature_in_World_1!_WARNING:_Don't_buy_this_until_you_start_catching_generating_feathers,_or_you'll_get_nothing!"),
                    "cost": 170,
                    "costIncrement": 0,
                    "maxPurchases": 24,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP36",
                    "name": new GameText("2_HOURS_OF_FISH"),
                    "description": new GameText("Instantly_generate_2_hours_of_fish_at_Poppy's_Fisheroo_Pool,_a_new_gameplay_feature_in_World_2!_WARNING:_Don't_buy_this_until_you_start_catching_fish_with_Poppy,_or_you'll_get_nothing!"),
                    "cost": 185,
                    "costIncrement": 0,
                    "maxPurchases": 24,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(20, <LimitedSpecialsPeriodModel>{
            "first": "0.2.20",
            "last": "0.2.20b",
            "started": "2024-11-07",
            "ended": "2024-11-14",
            "builds": [
                "0.2.20",
                "0.2.20a",
                "0.2.20b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("BLINDING_LANTERN"),
                    "description": new GameText("I_heard_about_the_recent_disaster_near_that_hole_over_in_World_5,_those_poor_villagers!_Please,_take_these_lanterns_and_go_help_them,_they're_on_the_house_of_course!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Pearl6",
                    "name": new GameText("DIVINITY_PEARL"),
                    "description": new GameText("Gives_you_5_Divinity_Pearls,_which_give_40%_EXP_for_the_skill_that's_shown_in_the_corner_of_the_screen!_ONLY_WORKS_FOR_SKILLS_UNDER_LV_50!"),
                    "cost": 245,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 5
                },
                {
                    "slot": 6,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY_MAYBE"),
                    "description": new GameText("READ_THIS_BEFORE_YOU_BUY._This_purchase_has_a_20%_chance_for_the_coveted_72_hr_candy,_and_a_80%_chance_to_just_be_a_lame_12_hour_candy._Ok_you_can_stop_reading_now."),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!__20%_OFF_NORMAL_PRICE!"),
                    "cost": 696,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(21, <LimitedSpecialsPeriodModel>{
            "first": "0.2.21",
            "last": "0.2.22b",
            "started": "2024-11-14",
            "ended": "2024-11-28",
            "builds": [
                "0.2.21",
                "0.2.22",
                "0.2.22a",
                "0.2.22b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX_PINGY"),
                    "description": new GameText("Adds_a_lil'_Equinox_Pingy_critter_to_roam_around_in_the_Equinox_Valley!_Each_one_of_them_gives_you_+10%_Equinox_Bar_Fill_Rate,_permanently!"),
                    "cost": 355,
                    "costIncrement": 25,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(or_2nd_or_3rd_or_4th_if_you_already_own_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!_All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!_30%_Faster_to_be_exact!"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("10%_OFF_NORMAL_PRICE!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLER_NAMETAG"),
                    "description": new GameText("This_nametag_comes_with_a_+40%_Drop_Rate_bonus,_and_+5_All_Stat!_Oh,_and_+20_Defence..._but_it's_made_of_solid_gold,_so_it_ain't_cheap!"),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("FREE_CHAINZ"),
                    "description": new GameText("It's_exactly_like_the_purchase_next_to_it,_but_FREE!_So_go_read_that_one_if_you_want_to_know_what_this_is!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("IDLE_KEYCHAINS"),
                    "description": new GameText("Gives_you_a_keychain_made_from_keys_smuggled_from_the_Steam_game_Idle_Skilling!_They_give_anywhere_from_+8%_to_+16%_AFK_Gains,_and_come_in_3_different_styles!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours_of_AFK_time,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(22, <LimitedSpecialsPeriodModel>{
            "first": "0.2.23",
            "last": "0.2.25",
            "started": "2024-11-28",
            "ended": "2025-01-19",
            "builds": [
                "0.2.23",
                "0.2.23a",
                "0.2.24",
                "0.2.24a",
                "0.2.25"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL_SORCERER_HAT"),
                    "description": new GameText("You_can't_be_a_real_sorcerer_without_a_big_wizard_hat!_Comes_with_a_+5%_All_Stats_bonus,_so_your_STR_AGI_WIS_LUK_will_be_in_good_hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT_MOON_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_+35%_Class_EXP_bonus,_+5%_Mob_Respawn_bonus,_+3_Weapon_Power,_and_+10_all_stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("40%_OFF_SALE!_Gives_you_a_Lantern_usable_item,_use_it_to_instantly_get_2_hours_of_ALL_Cavern_progress!_And_yes,_this_includes_and_2_hours_of_Villager_EXP_gain!"),
                    "cost": 147,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE_CAPTAIN_HAT"),
                    "description": new GameText("Arr,_ye_can't_consider_yerself_a_REAL_pirate_without_wearin'_a_hat_like_this!_Comes_with_a_+10%_Drop_rate_bonus!"),
                    "cost": 650,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN_CARD_PACK"),
                    "description": new GameText("World_5_card_packs_at_99.9%_OFF_SALE!_Go_check_the_CARDS_section_in_the_Gemshop,_it's_in_the_bottom_left_corner,_to_see_what_these_card_packs_have_in_'em!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP_RATE_KEYCHAIN"),
                    "description": new GameText("This_keychain_comes_with_+25%_Drop_Rate_bonus!_Currently,_the_best_possible_Drop_Rate_keychain_is_16%,_so_this_is_the_best_Drop_Rate_Keychain_in_the_game_yo!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("20%_OFF_SALE!_A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems!_@_These_candies_give_up_to_500_hours_of_AFK_time,_but_on_average_give_24_hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 14,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(23, <LimitedSpecialsPeriodModel>{
            "first": "0.2.26",
            "last": "0.2.28a",
            "started": "2025-01-19",
            "ended": "2025-02-15",
            "builds": [
                "0.2.26",
                "0.2.26a",
                "0.2.26b",
                "0.2.26c",
                "0.2.26d",
                "0.2.26e",
                "0.2.26f",
                "0.2.27",
                "0.2.27a",
                "0.2.28",
                "0.2.28a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER_HOOD"),
                    "description": new GameText("The_hood_of_the_reaper_himself!_Comes_with_a_1.25x_Extra_Bones_multiplier,_which_will_help_upgrade_the_GRIMOIRE_while_playing_on_your_Deathbringer!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("30%_OFF_SALE!!!_This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!"),
                    "cost": 609,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!_30%_Faster_to_be_exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "RibbonBig4",
                    "name": new GameText("LOW_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_4,_30%_chance_for_Tier_5,_20%_for_Tier_6,_7%_for_Tier_7,_and_3%_for_Tier_8!"),
                    "cost": 330,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "RibbonBig9",
                    "name": new GameText("HIGH_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_7,_30%_chance_for_Tier_8,_20%_for_Tier_9,_7%_for_Tier_10,_and_3%_for_Tier_11!"),
                    "cost": 460,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_chance_for_Tier_11,_20%_for_Tier_12,_7%_for_Tier_13,_and_3%_for_Tier_15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(24, <LimitedSpecialsPeriodModel>{
            "first": "0.2.29",
            "last": "0.2.30",
            "started": "2025-02-15",
            "ended": "2025-03-12",
            "builds": [
                "0.2.29",
                "0.2.29a",
                "0.2.30"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD_BLING_PENDANT"),
                    "description": new GameText("Whoever_wears_this_pendant_will_get_3.00X_more_money_from_monsters!_Max_out_that_Upgrade_Vault_in..._well,_not_no_time,_but_in_slightly_less_time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape9",
                    "name": new GameText("GIANT_VIOLET_CAPE"),
                    "description": new GameText("Put_this_cape_on,_and_you'll_get_10%_ALL_STAT,_4_Weapon_Power,_and_10_Defence!_Purple_flower_best_flower!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape10",
                    "name": new GameText("GIANT_STARFLOWER_CAPE"),
                    "description": new GameText("Put_this_cape_on,_and_you'll_get_+13%_AFK_GAINS,_6_Weapon_Power,_and_10_Defence!_Don't_listen_to_that_purple_noob_flower,_STARFLOWER_BEST_FLOWER!"),
                    "cost": 1450,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY_MAYBE"),
                    "description": new GameText("READ_THIS_BEFORE_YOU_BUY._This_purchase_has_a_15%_chance_for_the_coveted_72_hr_candy,_and_a_85%_chance_to_just_be_a_lame_1_hour_candy._Ok_you_can_stop_reading_now."),
                    "cost": 135,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight"),
                    "cost": 999,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_chance_for_Tier_11,_20%_for_Tier_12,_7%_for_Tier_13,_and_3%_for_Tier_15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Wait,_how_can_this_5_star_cardifier_be_here,_when_THAT_5_star_cardifier_is_over_THERE..?_WAIT,_WHY_DOES_THIS_ONLY_COST_1_GEM??_What_has_my_shop_become,_how_could_I_let_this_happen..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(25, <LimitedSpecialsPeriodModel>{
            "first": "0.2.31",
            "last": "0.2.32",
            "started": "2025-03-12",
            "ended": "2025-03-21",
            "builds": [
                "0.2.31",
                "0.2.31a",
                "0.2.32"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("FREE_LANTERNS!!_GET_THEM_NOW_BEFORE_THEYRE_GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(26, <LimitedSpecialsPeriodModel>{
            "first": "0.2.34",
            "last": "0.2.34d",
            "started": "2025-03-21",
            "ended": "2025-04-22",
            "builds": [
                "0.2.34",
                "0.2.34a",
                "0.2.34b",
                "0.2.34c",
                "0.2.34d"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP38",
                    "name": new GameText("RUPIE_SLUG"),
                    "description": new GameText("Each_one_gives_you_a_1.50x_multiplier_to_all_Rupies_found_in_Cavern_10_of_the_Hole!_If_you_HAVENT_reached_this,_they_give_a_1.50x_EXP_Multi_for_your_Explorer_Villager!"),
                    "cost": 420,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX_PENGUINS"),
                    "description": new GameText("They_waddle_around_the_Equinox_Valley_in_World_3,_each_one_giving_a_+10%_total_bonus_to_Equinox_Bar_Fill_Rate!"),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("30%_OFF_NORMAL_PRICE!!!_This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(or_2nd_or_3rd_or_4th_if_you_already_own_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation_FOREVER!."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_You'll_see_where_to_use_them_by_clicking_on_any_diamond_4_star_cards_you_own_in_Codex."),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("99.8%_OFF_NORMAL_PRICE!!!_Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!!_These_unique_Time_Candies_give_up_to_500_HOURS_of_AFK_time!_Click_the_item_in_game_to_see_the_chances..."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(27, <LimitedSpecialsPeriodModel>{
            "first": "0.2.35",
            "last": "0.2.36c",
            "started": "2025-04-22",
            "ended": "2025-05-29",
            "builds": [
                "0.2.35",
                "0.2.35a",
                "0.2.35b",
                "0.2.35c",
                "0.2.36",
                "0.2.36a",
                "0.2.36b",
                "0.2.36c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER_HOOD"),
                    "description": new GameText("Comes_with_a_1.25x_Extra_Dust_multiplier,_which_will_help_upgrade_The_Compass_while_playing_on_your_Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest96",
                    "name": new GameText("AETHERMOONS"),
                    "description": new GameText("Gives_you_an_Aethermoon,_which_gives_2_hours_of_Windwalker_Dust_when_used!_These_restock_every_day."),
                    "cost": 160,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP39",
                    "name": new GameText("EXALTED_STAMPS"),
                    "description": new GameText("Lets_you_turn_a_stamp_of_your_choice_into_an_Exalted_Stamp!_These_gives_2.00x_their_bonus,_or_even_up_to_3.00x_and_beyond_using_your_Windwalker's_Compass!"),
                    "cost": 535,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!_30%_Faster_to_be_exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!_30%_Faster_to_be_exact!"),
                    "cost": 844,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_chance_for_Tier_11,_20%_for_Tier_12,_7%_for_Tier_13,_and_3%_for_Tier_15!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("25%_OFF_NORMAL_PRICE!!_These_unique_Time_Candies_give_up_to_500_HOURS_of_AFK_time!_Click_the_item_in_game_to_see_the_chances..."),
                    "cost": 295,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest96",
                    "name": new GameText("FREEBIE"),
                    "description": new GameText("Did_you_really_think_I_wouldn't_have_a_freebie_here_for_you?_Remember,_the_new_Windwalker_class_comes_from_the_Beastmaster_class,_so_go_to_Masterius_in_world_6_on_your_Beastmaster!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(28, <LimitedSpecialsPeriodModel>{
            "first": "0.2.37",
            "last": "0.2.37a",
            "started": "2025-05-29",
            "ended": "2025-06-07",
            "builds": [
                "0.2.37",
                "0.2.37a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP45",
                    "name": new GameText("LIFETIME_TICKETS"),
                    "description": new GameText("Permanently_gives_you_+1_daily_entry_to_fight_The_Emperor_boss_in_World_6!_Also,_increases_the_max_number_of_attempts_you_can_store_by_+6"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD_6_KILLS_RING"),
                    "description": new GameText("All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster!_Not_that_W7_that's_out_yet_or_anything..."),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP46",
                    "name": new GameText("SINGLE_ENTRY"),
                    "description": new GameText("Gives_you_1_entry_to_fight_The_emperor_boss_in_World_6!"),
                    "cost": 90,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemP13",
                    "name": new GameText("BIGGY_ARCADE_BALLS"),
                    "description": new GameText("500_arcade_balls._These_are_20%_OFF_normal_price,_go_see_for_yourself_in_the_Goods_and_Services_section!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemP12",
                    "name": new GameText("FREE_BALLS"),
                    "description": new GameText("100_arcade_balls,_for_basically_nothing!_Free_balls_one_might_say!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY_MAYBE"),
                    "description": new GameText("READ_THIS_BEFORE_YOU_BUY._This_purchase_has_a_10%_chance_for_the_coveted_72_hr_candy,_and_a_90%_chance_to_just_be_a_lame_4_hour_candy._Ok_you_can_stop_reading_now."),
                    "cost": 50,
                    "costIncrement": 0,
                    "maxPurchases": 100,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("50%_OFF!!!_Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_class_type,_like_swapping_from_Blood_Berserker_to_Divine_Knight."),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(29, <LimitedSpecialsPeriodModel>{
            "first": "0.2.38",
            "last": "0.2.38b",
            "started": "2025-06-07",
            "ended": "2025-06-23",
            "builds": [
                "0.2.38",
                "0.2.38a",
                "0.2.38b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ClassSwapC",
                    "name": new GameText("COMPLETE_CLASS_REDO"),
                    "description": new GameText("Sets_you_back_to_being_a_Level_1_Beginner._Nothing_else_resets._You_can_then_redo_the_Class_quests_and_become_whatever_you_like._You_aren't_gonna_see_this_again_for_a_while."),
                    "cost": 999,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP38",
                    "name": new GameText("RUPIE_SLUG"),
                    "description": new GameText("Each_one_gives_you_a_1.50x_multiplier_to_all_Rupies_found_in_Cavern_10_of_the_Hole!_If_you_HAVENT_reached_this,_they_give_a_1.50x_EXP_Multi_for_your_Explorer_Villager!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("30%_OFF_NORMAL_PRICE!_A_time_candy_that_gives_a_random_amount_of_time!_@_These_candies_give_up_to_500_hours_of_AFK_time,_but_24hr_on_avg,_click_on_them_in_game_to_see_full_odds."),
                    "cost": 276,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD_BLING_PENDANT"),
                    "description": new GameText("This_pendant_gives_the_wearer_3.00X_more_money_from_monsters!_Max_out_that_Upgrade_Vault_super_fast,_like_WOW_that_was_fast_type_speed!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(or_2nd_or_3rd_if_you_already_own_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentStatues30",
                    "name": new GameText("INSTA_ONYX_STATUE"),
                    "description": new GameText("Gives_you_20000_of_a_random_statue_that_you_haven't_gotten_to_Onyx_yet._Buy_these_1_at_a_time,_and_DROP_them_at_the_Statue_Man's_feet,_no_NOT_deposit,_before_buying_this_again!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 20000
                },
                {
                    "slot": 7,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("60%_OFF_NORMAL_PRICE!_Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 190,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "CardPack7",
                    "name": new GameText("SPIRIT_CARD_PACK"),
                    "description": new GameText("50%_OFF_NORMAL_PRICE!_This_is_indeed_the_Card_Pack_you_buy_from_the_CARDS_gemshop_section,_so_go_there_for_details."),
                    "cost": 360,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(30, <LimitedSpecialsPeriodModel>{
            "first": "0.2.40",
            "last": "0.2.40a",
            "started": "2025-06-23",
            "ended": "2025-07-06",
            "builds": [
                "0.2.40",
                "0.2.40a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST_CROWN"),
                    "description": new GameText("Comes_with_a_+25%_Extra_Tachyon_multiplier,_which_will_help_upgrade_the_Tesseract_while_playing_on_your_Arcane_Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest101",
                    "name": new GameText("ARCANE_ROCK"),
                    "description": new GameText("Use_this_on_your_Arcane_Cultist_to_instantly_get_1hr_of_Tachyons._This_item_will_restock_every_day."),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("15%_OFF_NORMAL_PRICE!_Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_for_T11,_20%_for_T12,_7%_for_T13,_3%_for_T15!"),
                    "cost": 495,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("40%_OFF_NORMAL_PRICE!_A_mythical_candy_that_gives_a_random_amount_of_time!_@_These_candies_can_give_up_to_500_HOURS_of_AFK_time,_with_an_avg_of_24hr."),
                    "cost": 237,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE_CLASS_SWAP"),
                    "description": new GameText("Gives_1_Elite_Class_Swap_token._Use_this_to_swap_between_elite_classes_of_a_certain_category,_like_Blood_Berserker_to_Divine_Knight._Does_NOT_let_you_swap_master_class."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(31, <LimitedSpecialsPeriodModel>{
            "first": "0.2.41",
            "last": "0.2.41",
            "started": "2025-07-06",
            "ended": "2025-11-06",
            "builds": [
                "0.2.41"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP47",
                    "name": new GameText("COSMIC_BALLS"),
                    "description": new GameText("Gives_you_5_Cosmic_Balls,_which_is_exactly_enough_to_DOUBLE_any_of_any_Maxed_Out_bonuses_you_have_in_the_Arcade's_Gold_Ball_Shop!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD_BLING_PENDANT"),
                    "description": new GameText("Whoever_wears_this_pendant_will_get_3.00X_more_money_from_monsters!_Max_out_that_Upgrade_Vault_in..._well,_not_no_time,_but_in_slightly_less_time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER_HOOD"),
                    "description": new GameText("The_hood_of_the_reaper_himself!_Comes_with_a_1.25x_Extra_Bones_multiplier,_which_will_help_upgrade_the_GRIMOIRE_while_playing_on_your_Deathbringer!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER_HOOD"),
                    "description": new GameText("Comes_with_a_1.25x_Extra_Dust_multiplier,_which_will_help_upgrade_The_Compass_while_playing_on_your_Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("FREE!!_FREEEE!!!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_AND_ITS_FREE!!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY_TALKS_CHAT_RING"),
                    "description": new GameText("_"),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC_CAULDRON"),
                    "description": new GameText("Turns_the_1st_liquid_cauldron_DRAGONIC_(2nd,_3rd,_or_4th_if_you_already_own_previous_dragonic_cauldrons)._These_give_2x_Liquid_Capacity,_and_1.3x_liquid_generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("FREEEE!!!_Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_for_Tier_11,_20%_for_T12,_7%_for_T13,_and_3%_for_Tier_15!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(32, <LimitedSpecialsPeriodModel>{
            "first": "1.00",
            "last": "1.01a",
            "started": "2025-11-06",
            "ended": "2025-11-23",
            "builds": [
                "1.00",
                "1.00a",
                "1.00b",
                "1.00c",
                "1.00d",
                "1.00e",
                "1.00f",
                "1.01",
                "1.01a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest108",
                    "name": new GameText("STAMINA_BATTERY"),
                    "description": new GameText("Woah_it's_basically_free!_This_fully_refills_the_Spelunking_Stamina_for_all_your_characters_instantly!_To_any_new_players,_this_is_a_World_7_thing..._so_don't_expect_to_use_it_soon!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest108",
                    "name": new GameText("STAMINA_BATTERY"),
                    "description": new GameText("Woah_it's_not_free_this_time!_You_may_not_believe_me,_but_this_refills_the_Spelunking_Stamina_for_all_your_characters_instantly."),
                    "cost": 125,
                    "costIncrement": 0,
                    "maxPurchases": 15,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_look_cooler!_Also_comes_with_a_nifty_1.20x_Damage_Multi!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_totally_blinged_out!_Also_comes_with_a_decent_+40%_Drop_Rate_bonus!"),
                    "cost": 680,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Quest77",
                    "name": new GameText("HELPFUL_POCKETWATCH"),
                    "description": new GameText("It's_Free._You_know_why_this_is_here..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(33, <LimitedSpecialsPeriodModel>{
            "first": "1.02",
            "last": "1.02",
            "started": "2025-11-23",
            "ended": "2025-11-29",
            "builds": [
                "1.02"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant6",
                    "name": new GameText("BLUBBERY_ICECREAM"),
                    "description": new GameText("This_pendant_comes_with_a_+8%_AFK_Gains_Multiplier_bonus,_and_strangely_enough_even_has_1_upgrade_slot..."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("20%_OFF_NORMAL_PRICE!_A_time_candy_that_gives_a_super_random_amount_of_time!_@_In_fact,_these_candies_can_give_up_to_500_HOURS_of_AFK_time!!_But_on_average_give_24_hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 15,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentStatues30",
                    "name": new GameText("INSTA_ONYX_STATUE"),
                    "description": new GameText("Gives_you_20000_of_a_random_statue_that_you_haven't_gotten_to_Onyx_yet._Buy_these_1_at_a_time,_and_DROP_them_at_the_Statue_Man's_feet,_no_NOT_deposit,_before_buying_this_again!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 20000
                },
                {
                    "slot": 5,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("15%_OFF_NORMAL_PRICE!_Gives_a_random_ribbon_for_your_Ribbon_Shelf_in_World_4,_buy_this_once_to_unlock_it!_40%_chance_for_Tier_10,_30%_for_Tier_11,_20%_for_T12,_7%_for_T13,_3%_for_T15"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD_6_KILLS_RING"),
                    "description": new GameText("All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats35",
                    "name": new GameText("DEMON_HORNS"),
                    "description": new GameText("It_used_to_be_the_most_expensive_item_in_the_gemshop..._it_still_is,_but_it_used_to_be_as_well..._NOTE:This_item_has_no_special_stats,_it's_just_cool."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("FREEBIE!!!_Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(34, <LimitedSpecialsPeriodModel>{
            "first": "1.03",
            "last": "1.04c",
            "started": "2025-11-29",
            "ended": "2026-02-20",
            "builds": [
                "1.03",
                "1.03a",
                "1.03b",
                "1.03c",
                "1.04",
                "1.04a",
                "1.04b",
                "1.04c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats40",
                    "name": new GameText("PARDONED_TURKEY_HAT"),
                    "description": new GameText("Gobble_gobble_gobble!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats55",
                    "name": new GameText("STEAM_CAP"),
                    "description": new GameText("An_old_reward_from_2021's_Steam_Launch_of_IdleOn!_Comes_with_a_massive_+3%_additive_Class_EXP_bonus,_long_live_PC_gaming!"),
                    "cost": 199,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats75",
                    "name": new GameText("APPLE_LAUNCH_HAT"),
                    "description": new GameText("An_old_reward_from_2022's_iOS_Launch_of_IdleOn!_Comes_with_a_meager_+5%_additive_Class_EXP_bonus..._but_it's_not_nothin!"),
                    "cost": 199,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE_CAPTAIN_HAT"),
                    "description": new GameText("30%_OFF!_Argh,_ye_ain't_no_real_pirate_without_no_real_pirate_hat!_Comes_with_a_+10%_additive_Drop_Rate_bonus,_to_plunder_your_enemies_with!"),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL_SORCERER_HAT"),
                    "description": new GameText("30%_OFF!_You_can't_be_a_real_sorcerer_without_a_big_wizard_hat!_Comes_with_a_+5%_All_Stats_bonus,_so_your_STR_AGI_WIS_LUK_will_be_in_good_hands!"),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER_HOOD"),
                    "description": new GameText("The_hood_of_the_reaper_himself!_Comes_with_a_1.25x_Extra_Bones_multiplier,_which_will_help_upgrade_the_GRIMOIRE_on_your_Deathbringer"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER_HOOD"),
                    "description": new GameText("Comes_with_a_1.25x_Extra_Dust_multiplier,_which_will_help_upgrade_The_Compass_while_playing_on_your_Windwalker!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST_CROWN"),
                    "description": new GameText("Comes_with_a_+25%_Extra_Tachyon_multiplier,_which_will_help_upgrade_the_Tesseract_while_playing_on_your_Arcane_Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(35, <LimitedSpecialsPeriodModel>{
            "first": "1.05",
            "last": "1.05a",
            "started": "2026-02-20",
            "ended": "2026-02-26",
            "builds": [
                "1.05",
                "1.05a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH_PAPERS"),
                    "description": new GameText("FREEBIES_RIGHT_HERE!_Use_this_to_instantly_get_2_hours_of_Research_gains!_That's_EXP_and_Minehead_currency!_Dont_forget,_Toobus_Goobus_has_new_quests,_he'll_give_you_these_too!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Circle_Hyper_Obol!_The_four_equal_possibilites_are_+4%_DROP_RATE,_+2%_ALL_STAT,_+3%_DAMAGE,_and_+2%_MULTIKILL_PER_TIER!"),
                    "cost": 425,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD_6_KILLS_RING"),
                    "description": new GameText("All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster!"),
                    "cost": 710,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours_of_AFK_time,_but_on_average_give_24_hrs."),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH_PAPERS"),
                    "description": new GameText("Use_this_to_instantly_get_2_hours_of_Research_gains!_That's_EXP_and_Minehead_currency!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_totally_blinged_out!_Also_comes_with_a_decent_+40%_Drop_Rate_bonus!"),
                    "cost": 1500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(36, <LimitedSpecialsPeriodModel>{
            "first": "1.06",
            "last": "1.08",
            "started": "2026-02-26",
            "ended": "2026-03-17",
            "builds": [
                "1.06",
                "1.06a",
                "1.07",
                "1.08"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest40",
                    "name": new GameText("RESEARCH_PAPERS"),
                    "description": new GameText("50_FREE_CHOCO_BOXES!_That's_right,_this_single_purchase_gives_you_FIFTY_boxes!_Good_luck_getting_those_new_exclusive_hats!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape8",
                    "name": new GameText("GIANT_ROSE_CAPE"),
                    "description": new GameText("This_cape_equip_gives_you_+7%_AFK_Gains_when_equipped!_No,_this_wouldn't_affect_the_new_Research_skill."),
                    "cost": 800,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape9",
                    "name": new GameText("GIANT_VIOLET_CAPE"),
                    "description": new GameText("This_cape_equip_gives_you_+10%_All_Stats_when_equipped!"),
                    "cost": 800,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag10",
                    "name": new GameText("3RD_ANNI_NAMETAG"),
                    "description": new GameText("This_nametag_gives_+3%_AFK_Gains_and_+3%_Drop_Chance._No,_this_STILL_wouldn't_affect_the_new_Research_skill,_quit_askin'_ya_knob!"),
                    "cost": 1000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats46",
                    "name": new GameText("STRAWBERRY_HAT"),
                    "description": new GameText("+1_Hat_Rack_multi,_know_what_I_mean?"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats103",
                    "name": new GameText("DAINTY_BRIM_HAT"),
                    "description": new GameText("+1_Hat_Rack_multi,_know_what_I_mean?"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats115",
                    "name": new GameText("CELEBRATE_MANE_HAT"),
                    "description": new GameText("+1_Hat_Rack_multi,_know_what_I_mean?"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentNametag11",
                    "name": new GameText("NIGHTSHADE_NAMETAG"),
                    "description": new GameText("This_nametag_gives_+4%_AFK_Gains._Why_no,_this_doesn't_affect_research,_funny_you_should_ask!_Ahaha!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(37, <LimitedSpecialsPeriodModel>{
            "first": "1.09",
            "last": "1.09a",
            "started": "2026-03-17",
            "ended": "2026-03-29",
            "builds": [
                "1.09",
                "1.09a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest117",
                    "name": new GameText("EDIBLE_COINS"),
                    "description": new GameText("50_FREE_EDIBLE_COINS!_That's_right,_this_single_purchase_gives_you_FIFTY_coins!_Good_luck_getting_those_new_exclusive_hats!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_look_cooler!_Also_comes_with_a_nifty_1.20x_Damage_Multi!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag19",
                    "name": new GameText("AETHERMOON_NAMETAG"),
                    "description": new GameText("A_bundle_exclusive_nametag..._in_the_gemshop?_Well_THATS_gonna_be_expensive..._It_gives_+80%_AFK_Gains_btw."),
                    "cost": 4000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag5",
                    "name": new GameText("SPRING_FLOWERS_NAMETAG"),
                    "description": new GameText("A_nice_humble_nametag_that_gives_a_pitiful_+15%_Skill_EXP,_how_quaint!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(38, <LimitedSpecialsPeriodModel>{
            "first": "1.10",
            "last": "1.13",
            "started": "2026-03-29",
            "ended": "2026-04-24",
            "builds": [
                "1.10",
                "1.11",
                "1.11a",
                "1.12",
                "1.12a",
                "1.13"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Fuelio",
                    "name": new GameText("SUSHI_STATION_FUEL"),
                    "description": new GameText("FREEBIE!_Instantly_gives_1_hour_of_FUEL_for_your_Sushi_Station_in_World_7!_NOTE,_this_is_NOT_a_usable_item!!!_You_get_the_fuel_immediately!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Fuelio",
                    "name": new GameText("SUSHI_STATION_FUEL"),
                    "description": new GameText("Instantly_gives_1_hour_of_FUEL_for_your_Sushi_Station_in_World_7!_NOTE,_this_is_NOT_a_usable_item!!!_You_get_the_fuel_immediately!"),
                    "cost": 75,
                    "costIncrement": 0,
                    "maxPurchases": 75,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy6",
                    "name": new GameText("72_HOUR_CANDY_MAYBE"),
                    "description": new GameText("READ_BEFORE_YOU_BUY._25%_chance_for_a_72_hr_candy,_75%_chance_for_a_lame_12_hour_candy._So_no,_72hr_is_NOT_guaranteed._Ok_you_can_stop_reading."),
                    "cost": 170,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Bucksio",
                    "name": new GameText("SUSHI_STATION_BUCKS"),
                    "description": new GameText("FREEBIE!_Instantly_gives_1_hour's_worth_of_BUCKS_for_your_Sushi_Station_in_World_7!_NOTE,_this_is_NOT_a_usable_item!!!_You_get_the_bucks_immediately!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "Bucksio",
                    "name": new GameText("SUSHI_STATION_BUCKS"),
                    "description": new GameText("Instantly_gives_1_hour's_worth_of_BUCKS_for_your_Sushi_Station_in_World_7!_NOTE,_this_is_NOT_a_usable_item!!!_You_get_the_buck_immediately!"),
                    "cost": 90,
                    "costIncrement": 0,
                    "maxPurchases": 75,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(39, <LimitedSpecialsPeriodModel>{
            "first": "1.14",
            "last": "1.17b",
            "started": "2026-04-24",
            "ended": "2026-06-15",
            "builds": [
                "1.14",
                "1.14a",
                "1.15",
                "1.16",
                "1.17",
                "1.17a",
                "1.17b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("Gives_you_a_Lantern_usable_item,_use_it_to_instantly_get_2_hours_of_ALL_cavern_progress!!_____(Except_for_skilling_caverns,_like_Motherlode)"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("65%_off_normal_price_from_the_Oddities_section!_Remember,_you_can_only_use_12_of_these_per_day_while_new_caverns_are_released!"),
                    "cost": 56,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("These_are_freebies_too!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("These_aint."),
                    "cost": 95,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(40, <LimitedSpecialsPeriodModel>{
            "first": "1.18",
            "last": "1.18c",
            "started": "2026-06-15",
            "ended": "2026-06-21",
            "builds": [
                "1.18",
                "1.18a",
                "1.18b",
                "1.18c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemQ19",
                    "name": new GameText("6_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!_Use_these_in_Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("20%_OFF!_Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!"),
                    "cost": 400,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_totally_blinged_out!_Also_comes_with_a_decent_+40%_Drop_Rate_bonus!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2_HOUR_LANTERN"),
                    "description": new GameText("Ahh_fre_lanterns_yees_lanterns_here_they_are_right_here_they're_here!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER_HOOD"),
                    "description": new GameText("Comes_with_a_1.25x_Extra_Dust_multiplier,_which_will_help_upgrade_The_Compass_while_playing_on_your_Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_35%_chance_for_Tier_13,_30%_chance_for_Tier_14,_20%_for_Tier_15,_10%_for_Tier_16,_and_5%_for_Tier_17!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_40%_chance_for_Tier_10,_30%_chance_for_Tier_11,_20%_for_Tier_12,_7%_for_Tier_13,_and_3%_for_Tier_15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH_PAPERS"),
                    "description": new GameText("50%_OFF_NORMAL_PRICE!_Use_this_to_instantly_get_2_hours_of_Research_gains!_Research_EXP,_Minehead_currency,_and_Sushi_currency!"),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(41, <LimitedSpecialsPeriodModel>{
            "first": "1.19",
            "last": "1.19b",
            "started": "2026-06-21",
            "ended": "2026-08-25",
            "builds": [
                "1.19",
                "1.19a",
                "1.19b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "InvStorageZ",
                    "name": new GameText("STORAGE_CHEST"),
                    "description": new GameText("IMPORTANT:_This_is_from_a_previous_event,_don't_buy_this_if_you_already_got_it_years_ago!_This_gives_16_Storage_Chest_slots_when_used_for_the_first_time!"),
                    "cost": 2000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag8",
                    "name": new GameText("SUMMER_SHOVEL_NAMETAG"),
                    "description": new GameText("This_nifty_nametag_gives_15%_EXP_from_Mobs_and_+4%_ALL_STAT_bonuses._It's_humble_in_it's_greatness!"),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest49",
                    "name": new GameText("SUMMER_COOLER"),
                    "description": new GameText("FREEBIE!_This_will_help_you_get_that_new_Sun_Hat..._hopefully..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats35",
                    "name": new GameText("DEMON_HORNS"),
                    "description": new GameText("It_used_to_be_the_most_expensive_item_in_the_gemshop..._well,_it_still_is,_but_it_used_to_be_as_well._Don't_buy_this_for_stats_or_you_gon_be_big_angy."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ19",
                    "name": new GameText("6_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!_Use_these_in_Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST_CROWN"),
                    "description": new GameText("Comes_with_a_+25%_Extra_Tachyon_multiplier,_which_will_help_upgrade_the_Tesseract_while_playing_on_your_Arcane_Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM_PENDANT"),
                    "description": new GameText("This_necklace_equipment_comes_with_a_1.30X_Damage_Multi_bonus,_and_+20%_Mob_Respawn_bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(42, <LimitedSpecialsPeriodModel>{
            "first": "1.20",
            "last": "1.21",
            "started": "2026-08-25",
            "ended": "2026-09-18",
            "builds": [
                "1.20",
                "1.20a",
                "1.20b",
                "1.20c",
                "1.20d",
                "1.21"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats140",
                    "name": new GameText("LEGION_COMMANDER_HAT"),
                    "description": new GameText("Comes_with_a_small_+3%_Marble_Drop_Rate_bonus,_which_will_help_your_Royal_Guardian!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC_TIME_CANDY"),
                    "description": new GameText("A_time_candy_that_gives_a_random_amount_of_time_for_a_nonrandom_cost_of_gems?_How_inexplicable!_@_These_candies_give_up_to_500_hours_of_AFK_time,_but_on_average_give_24_hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD_6_KILLS_RING"),
                    "description": new GameText("All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND_TIER_RIBBON"),
                    "description": new GameText("Gives_you_a_random_ribbon_for_your_Ribbon_Shelf,_found_at_the_Meals_Menu_in_World_4!_35%_chance_for_Tier_13,_30%_chance_for_Tier_14,_20%_for_Tier_15,_10%_for_Tier_16,_and_5%_for_Tier_17!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("TWO_FREEBIES?!?!_Use_these_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemQ19",
                    "name": new GameText("6_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_It_works_like_5_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP39",
                    "name": new GameText("EXALTED_STAMPS"),
                    "description": new GameText("Lets_you_turn_a_stamp_of_your_choice_into_an_Exalted_Stamp!_These_gives_2.00x_their_bonus,_or_even_up_to_3.00x_and_beyond_using_your_Windwalker's_Compass!"),
                    "cost": 1100,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(43, <LimitedSpecialsPeriodModel>{
            "first": "1.22",
            "last": "1.22",
            "started": "2026-09-18",
            "ended": "2026-10-16",
            "builds": [
                "1.22"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemQ20",
                    "name": new GameText("INSTA_OPERATION"),
                    "description": new GameText("FREEBIE!_Instantly_gives_you_+1_operation_attempt_at_the_Jelly_Operator_minigame!_Free_surgery,_what_could_go_wrong?"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemQ20",
                    "name": new GameText("INSTA_OPERATION"),
                    "description": new GameText("Instantly_gives_you_+1_operation_attempt_at_the_Jelly_Operator_minigame!_This_one_is_priced_more_realistically_for_a_healthcare_themed_purchase."),
                    "cost": 200,
                    "costIncrement": 20,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD_BLING_PENDANT"),
                    "description": new GameText("Whoever_wears_this_pendant_will_get_3.00X_more_money_from_monsters!_Max_out_that_Upgrade_Vault_in..._well,_not_no_time,_but_in_slightly_less_time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST_CROWN"),
                    "description": new GameText("Comes_with_a_+25%_Extra_Tachyon_multiplier,_which_will_help_upgrade_the_Tesseract_while_playing_on_your_Arcane_Cultist!"),
                    "cost": 1250,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_4_star_card_to_upgrade_it_to_5_stars!_It_works_like_4_star_cardifiers_do,_you_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!!_Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP_RATE_KEYCHAIN"),
                    "description": new GameText("This_keychain_comes_with_+25%_Drop_Rate_bonus!_This_is_the_highest_Drop_Rate_keychain_possible!"),
                    "cost": 895,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX_PENGUINS"),
                    "description": new GameText("They_waddle_around_the_Equinox_Valley_in_World_3,_each_one_giving_a_+10%_total_bonus_to_Equinox_Bar_Fill_Rate!"),
                    "cost": 765,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE_HYPER_OBOL"),
                    "description": new GameText("Gives_you_a_random_Square_Hyper_Obol!_The_four_equal_possibilites_are_+10%_DROP_RATE,_+5%_ALL_STAT,_+12%_DAMAGE,_and_+6%_MULTIKILL_PER_TIER!"),
                    "cost": 625,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(44, <LimitedSpecialsPeriodModel>{
            "first": "1.23",
            "last": "1.23b",
            "started": "2026-10-16",
            "ended": "2026-10-21",
            "builds": [
                "1.23",
                "1.23a",
                "1.23b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest108",
                    "name": new GameText("STAMINA_BATTERY"),
                    "description": new GameText("FREEBIES!_GET_YOUR_FREEBIES_HERE!_I_think_they're_AA,_more_maybe_AAA,_but_who_cares_they're_basically_freeeeeee!!!!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag13",
                    "name": new GameText("TIMELESS_NAMETAG"),
                    "description": new GameText("40%_Damage_Multi_nametag!_Great_for_the_gallery_and_oh_so_very_rare,_good_luck_finding_these_elsewhere!"),
                    "cost": 2950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH_PAPERS"),
                    "description": new GameText("30%_OFF_NORMAL_PRICE!_Use_these_to_instantly_get_2_hours_of_Research_gains!_That_includes_research_EXP,_Minehead_currency,_and_even_Sushi_Bucks!"),
                    "cost": 270,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats35",
                    "name": new GameText("DIAMOND_HORNS"),
                    "description": new GameText("It_used_to_be_the_most_expensive_item_in_the_gemshop..._it_still_is,_but_it_used_to_be_as_well..._NOTE:This_item_has_no_special_stats,_it's_just_for_looks."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD_3_KILL_RING"),
                    "description": new GameText("All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_4_faster!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD_4_KILL_RING"),
                    "description": new GameText("All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster!"),
                    "cost": 685,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD_5_KILL_RING"),
                    "description": new GameText("All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD_6_KILLS_RING"),
                    "description": new GameText("All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster!"),
                    "cost": 925,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(45, <LimitedSpecialsPeriodModel>{
            "first": "1.24",
            "last": "1.27",
            "started": "2026-10-21",
            "ended": undefined,
            "builds": [
                "1.24",
                "1.25",
                "1.26",
                "1.27"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND_TIER_RIBBON"),
                    "description": new GameText("30%_OFF!!!_Gives_you_a_random_ribbon_for_your_Ribbon_Shelf_in_World_4!_35%_chance_for_Tier_13,_30%_for_Tier_14,_20%_for_Tier_15,_10%_for_Tier_16,_and_5%_for_Tier_17!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER_NAMETAG"),
                    "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_look_cooler!_Also_comes_with_a_nifty_1.20x_Damage_Multi!"),
                    "cost": 1900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ19",
                    "name": new GameText("6_STAR_CARDIFIER"),
                    "description": new GameText("FREEBIE!!_Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_use_in_the_Codex."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ19",
                    "name": new GameText("6_STAR_CARDIFIER"),
                    "description": new GameText("Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!_Use_these_in_Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                }
            ]
        })    
]
}
