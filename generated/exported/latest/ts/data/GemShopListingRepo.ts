import { CardPackSummaryModel } from '../model/cardPackSummaryModel';
import { GameText } from '../model/gameText';
import { GemShopListingModel } from '../model/gemShopListingModel';

export class GemShopListingBase { constructor(public index: number, public data: GemShopListingModel) { } }



export const initGemShopListingRepo = () => {
    return [    
        new GemShopListingBase(0, <GemShopListingModel>{
            "order": 1,
            "item": "Quest90",
            "shopName": new GameText("2_HOUR_LANTERN"),
            "description": new GameText("Gives_you_a_Lantern_usable_item,_use_it_to_instantly_get_2_hours_of_ALL_cavern_progress!!_____(Except_for_skilling_caverns,_like_Motherlode)_____________This_item_restocks_each_day."),
            "cost": 160,
            "purchaseIndex": 0,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Caverns",
            "slot": 1,
            "itemId": "Quest90",
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(1, <GemShopListingModel>{
            "order": 2,
            "item": "GemP40",
            "shopName": new GameText("PARALLEL_VILLAGERS"),
            "description": new GameText("Permanently_get_a_2x_EXP_boost_for_the_villager_of_your_choice!_@_You_can_only_buy_this_once_per_villager."),
            "cost": 780,
            "purchaseIndex": 1,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Caverns",
            "slot": 2,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(2, <GemShopListingModel>{
            "order": 3,
            "item": "GemP41",
            "shopName": new GameText("RESOURCE_BOOST"),
            "description": new GameText("Permanently_get_a_1.50x_boost_to_resources_collected_from_The_Well_and_The_Harp_caverns!_Two_purchases_would_mean_2.00x_resources,_three_purchases_are_2.50x,_etc."),
            "cost": 420,
            "purchaseIndex": 2,
            "quantity": 0,
            "costIncrement": 15,
            "tab": "Oddities",
            "section": "Caverns",
            "slot": 3,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(3, <GemShopListingModel>{
            "order": 4,
            "item": "GemP42",
            "shopName": new GameText("CONJUROR_PTS"),
            "description": new GameText("Gives_you_+1_Conjure_Point_to_invest_in_bonuses!_If_you_haven't_rescued_Cosmo_the_Conjuror_Villager_yet,_you'll_want_to_hold_off_buying_any_of_these."),
            "cost": 330,
            "purchaseIndex": 4,
            "quantity": 0,
            "costIncrement": 15,
            "tab": "Oddities",
            "section": "Caverns",
            "slot": 5,
            "itemId": undefined,
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(4, <GemShopListingModel>{
            "order": 5,
            "item": "GemP43",
            "shopName": new GameText("OPAL"),
            "description": new GameText("Gives_you_+1_Opal_to_invest_into_villagers!_You'll_find_most_of_your_opals_in_the_caverns,_but_some_____________________ended_up_here!__________________NOTE:_You_can_only_buy_4_per_day."),
            "cost": 250,
            "purchaseIndex": 5,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Caverns",
            "slot": 6,
            "itemId": undefined,
            "limit": 60,
            "pack": undefined
        }),
        new GemShopListingBase(5, <GemShopListingModel>{
            "order": 6,
            "item": "Quest72",
            "shopName": new GameText("BOTTLED_WIND"),
            "description": new GameText("____Gives_you_a_bottled_wind_item._Use_it_in_your_______player_inventory_to_instantly_get_6_hours_of___________________________sailing_progress!_______________________This_item_restocks_each_day."),
            "cost": 240,
            "purchaseIndex": 128,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 1,
            "itemId": "Quest72",
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(6, <GemShopListingModel>{
            "order": 7,
            "item": "Quest73",
            "shopName": new GameText("GAMING_FERTILIZER"),
            "description": new GameText("Gives_you_a_gaming_fertilizer_item._Use_it_in_your____player_inventory_to_instantly_get_8_hours_of_________________________gaming_progress!_____________________This_item_restocks_each_day."),
            "cost": 290,
            "purchaseIndex": 132,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 2,
            "itemId": "Quest73",
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(7, <GemShopListingModel>{
            "order": 8,
            "item": "GemP30",
            "shopName": new GameText("SAND_OF_TIME"),
            "description": new GameText("Gives_you_a_Sand_of_Time_usable_item._Use_it_in_your_player_inventory_to_instantly_get_6_hours_of_________Sneaking_progress_for_all_Ninja_Twins!___________This_item_restocks_each_day."),
            "cost": 110,
            "purchaseIndex": 138,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 3,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(8, <GemShopListingModel>{
            "order": 9,
            "item": "Quest81",
            "shopName": new GameText("COMPOST_BAG"),
            "description": new GameText("Gives_you_a_Compost_Bag_usable_item._Use_it_in_your_player_inventory_to_instantly_get_4_hours_of_____Farming_growth_for_all_your_crops,_instantly!________This_item_restocks_each_day."),
            "cost": 295,
            "purchaseIndex": 150,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 4,
            "itemId": "Quest81",
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(9, <GemShopListingModel>{
            "order": 10,
            "item": "Quest82",
            "shopName": new GameText("SUMMONER_STONE"),
            "description": new GameText("Gives_you_a_Summoner_Stone_usable_item_Use_it_in_your_player_inventory_to_instantly_get_4_hours____________of_Summoning_Essence,_instantly!____________This_item_restocks_each_day."),
            "cost": 95,
            "purchaseIndex": 151,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 5,
            "itemId": "Quest82",
            "limit": 9,
            "pack": undefined
        }),
        new GemShopListingBase(10, <GemShopListingModel>{
            "order": 11,
            "item": "Quest108",
            "shopName": new GameText("STAMINA_BATTERY"),
            "description": new GameText("Gives_you_a_Stamina_Battery_usable_item_Use_it_in_your_player_inventory_to_instantly_get_FULL____________Stamina_for_ALL_your_players,_instantly!____________This_item_restocks_each_day."),
            "cost": 595,
            "purchaseIndex": 13,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Time Skips",
            "slot": 6,
            "itemId": "Quest108",
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(11, <GemShopListingModel>{
            "order": 12,
            "item": "StonePremSTR",
            "shopName": new GameText("STR_STONE"),
            "description": new GameText("Gives_+5_STR_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop!"),
            "cost": 200,
            "purchaseIndex": 95,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 1,
            "itemId": "StonePremSTR",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(12, <GemShopListingModel>{
            "order": 13,
            "item": "StonePremAGI",
            "shopName": new GameText("AGI_STONE"),
            "description": new GameText("Gives_+5_AGI_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop!"),
            "cost": 200,
            "purchaseIndex": 96,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 2,
            "itemId": "StonePremAGI",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(13, <GemShopListingModel>{
            "order": 14,
            "item": "StonePremWIS",
            "shopName": new GameText("WIS_STONE"),
            "description": new GameText("Gives_+5_WIS_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop!"),
            "cost": 200,
            "purchaseIndex": 97,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 3,
            "itemId": "StonePremWIS",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(14, <GemShopListingModel>{
            "order": 15,
            "item": "StonePremLUK",
            "shopName": new GameText("LUK_STONE"),
            "description": new GameText("Gives_+5_LUK_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop!"),
            "cost": 175,
            "purchaseIndex": 98,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 4,
            "itemId": "StonePremLUK",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(15, <GemShopListingModel>{
            "order": 16,
            "item": "Ht",
            "shopName": new GameText("HAT_PREMIUMIFIER"),
            "description": new GameText("Turns_any_normal_hat_into_a_premium_hat!_This_is_the_same_item_buyable_in_the_Cosmetics_section,_but_I'm_putting_it_here_also_since_it_works_great_with_the_Premium_Hat_Swapper_Stone!"),
            "cost": 250,
            "purchaseIndex": 100,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 6,
            "itemId": "Ht",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(16, <GemShopListingModel>{
            "order": 17,
            "item": "StonePremStatswap",
            "shopName": new GameText("PREMIUM_HAT_SWAPPER"),
            "description": new GameText("Put_two_hats_on_either_side_of_this_stone,_and_it'll_swap_the_special_bonuses_between_them!_Works_with_Premium_hats,_as_well_as_normal_hats_that_you've_Premium-ified!"),
            "cost": 25,
            "purchaseIndex": 101,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 7,
            "itemId": "StonePremStatswap",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(17, <GemShopListingModel>{
            "order": 18,
            "item": "StonePremRestore",
            "shopName": new GameText("PREMIUM_STONE_REFUND"),
            "description": new GameText("Use_this_on_a_premium_hat_to_refund_all_Premium_Stones_used_on_it,_and_reset_the_hat_back_to_starting_stats._No,_this_does_not_reset_upgrades_on_regular_items_lol"),
            "cost": 30,
            "purchaseIndex": 102,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Premium Stones",
            "slot": 8,
            "itemId": "StonePremRestore",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(18, <GemShopListingModel>{
            "order": 19,
            "item": "EquipmentRingsChat1",
            "shopName": new GameText("LOVERS_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 300,
            "purchaseIndex": 24,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 1,
            "itemId": "EquipmentRingsChat1",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(19, <GemShopListingModel>{
            "order": 20,
            "item": "EquipmentRingsChat2",
            "shopName": new GameText("ALL_NATURAL_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 250,
            "purchaseIndex": 25,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 2,
            "itemId": "EquipmentRingsChat2",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(20, <GemShopListingModel>{
            "order": 21,
            "item": "EquipmentRingsChat4",
            "shopName": new GameText("BANDIT_BOB_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 350,
            "purchaseIndex": 26,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 3,
            "itemId": "EquipmentRingsChat4",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(21, <GemShopListingModel>{
            "order": 22,
            "item": "EquipmentRingsChat5",
            "shopName": new GameText("BUBBLE_POP_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 325,
            "purchaseIndex": 27,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 4,
            "itemId": "EquipmentRingsChat5",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(22, <GemShopListingModel>{
            "order": 23,
            "item": "EquipmentRingsChat6",
            "shopName": new GameText("EYES_OF_CTHULU_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 400,
            "purchaseIndex": 28,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 5,
            "itemId": "EquipmentRingsChat6",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(23, <GemShopListingModel>{
            "order": 24,
            "item": "EquipmentRingsChat3",
            "shopName": new GameText("MONEY_TALKS_CHAT_RING"),
            "description": new GameText("_"),
            "cost": 2500,
            "purchaseIndex": 31,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 6,
            "itemId": "EquipmentRingsChat3",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(24, <GemShopListingModel>{
            "order": 25,
            "item": "EquipmentRingsChat9",
            "shopName": new GameText("HONK_RING"),
            "description": new GameText("_"),
            "cost": 300,
            "purchaseIndex": 29,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Oddities",
            "section": "Chat Rings",
            "slot": 7,
            "itemId": "EquipmentRingsChat9",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(25, <GemShopListingModel>{
            "order": 26,
            "item": "Timecandy1",
            "shopName": new GameText("JUST_ONE,_PLEASE"),
            "description": new GameText("Gives_you_a_single_1_Hour_Candy!"),
            "cost": 40,
            "purchaseIndex": 47,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Time Candy",
            "slot": 1,
            "itemId": "Timecandy1",
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(26, <GemShopListingModel>{
            "order": 27,
            "item": "Timecandy2",
            "shopName": new GameText("BABY'S_FIRST_LOLLY"),
            "description": new GameText("Gives_a_random_Time_Candy._The_chances_are:_34%_for_1_Hr,_33%_for_2_Hr,_and_33%_for_4_Hr."),
            "cost": 80,
            "purchaseIndex": 48,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Time Candy",
            "slot": 2,
            "itemId": "Timecandy2",
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(27, <GemShopListingModel>{
            "order": 28,
            "item": "Timecandy3",
            "shopName": new GameText("KID_IN_A_CANDY_STORE"),
            "description": new GameText("Gives_a_random_Time_Candy._The_chances_are:_50%_for_2_Hr,_25%_for_4_Hr,_18%_for_12_Hr,_and_7%_for_24_Hr."),
            "cost": 150,
            "purchaseIndex": 49,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Time Candy",
            "slot": 3,
            "itemId": "Timecandy3",
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(28, <GemShopListingModel>{
            "order": 29,
            "item": "Timecandy4",
            "shopName": new GameText("ABSOLUTE_SUGAR_MANIAC"),
            "description": new GameText("Gives_a_random_Time_Candy._The_chances_are:_33%_for_4_Hr,_40%_for_12_Hr,_22%_for_24_Hr,_and_4%_for_72_Hr."),
            "cost": 270,
            "purchaseIndex": 50,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Time Candy",
            "slot": 4,
            "itemId": "Timecandy4",
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(29, <GemShopListingModel>{
            "order": 30,
            "item": "InvBag21",
            "shopName": new GameText("ITEM_BACKPACK_SPACE"),
            "description": new GameText("Gives_+4_extra_Item_Slots_for_your_backpack!_Applies_to_all_your_characters,_even_ones_you_haven't_made_yet!"),
            "cost": 200,
            "purchaseIndex": 55,
            "quantity": 1,
            "costIncrement": 25,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 1,
            "itemId": "InvBag21",
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(30, <GemShopListingModel>{
            "order": 31,
            "item": "InvStorage31",
            "shopName": new GameText("STORAGE_CHEST_SPACE"),
            "description": new GameText("Gives_+9_extra_Storage_Chest_Slots!_Storage_Chests_are_found_in_each_town,_and_the_items_you_put_in_are_shared_by_all_your_players!"),
            "cost": 175,
            "purchaseIndex": 56,
            "quantity": 1,
            "costIncrement": 25,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 2,
            "itemId": "InvStorage31",
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(31, <GemShopListingModel>{
            "order": 32,
            "item": "GemP2",
            "shopName": new GameText("CARRY_CAPACITY"),
            "description": new GameText("Each_purchase_boosts_the_carry_capacity_by_+25%_for_all_your_characters._This_starts_working_immediately,_and_applies_to_every_item_type!"),
            "cost": 150,
            "purchaseIndex": 58,
            "quantity": 0,
            "costIncrement": 25,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 3,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(32, <GemShopListingModel>{
            "order": 33,
            "item": "GemP8",
            "shopName": new GameText("FOOD_SLOT"),
            "description": new GameText("Gives_+1_extra_food_slot_for_all_characters,_forever!_Dont_worry,_4_food_slots_will_be_added_FOR_FREE_in_game_in_later_updates,_scattered_across_the_game!"),
            "cost": 450,
            "purchaseIndex": 59,
            "quantity": 0,
            "costIncrement": 300,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 4,
            "itemId": undefined,
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(33, <GemShopListingModel>{
            "order": 34,
            "item": "InvStorage99",
            "shopName": new GameText("MORE_STORAGE_SPACE"),
            "description": new GameText("Gives_+9_extra_Storage_Chest_Slots!_Perfect_for_any_hoarding_tendencies_you_may_have!"),
            "cost": 450,
            "purchaseIndex": 109,
            "quantity": 1,
            "costIncrement": 12,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 6,
            "itemId": "InvStorage99",
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(34, <GemShopListingModel>{
            "order": 35,
            "item": "GemQ9",
            "shopName": new GameText("CARD_PRESETS"),
            "description": new GameText("Lets_you_swap_between_different_card_loadouts_with_ease!_No_more_manually_swapping_cards_around_when_doing_different_things!_Each_purchase_gives_+1_preset_for_ALL_characters!"),
            "cost": 250,
            "purchaseIndex": 66,
            "quantity": 0,
            "costIncrement": 160,
            "tab": "Usables",
            "section": "Inventory & Storage",
            "slot": 7,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(35, <GemShopListingModel>{
            "order": 36,
            "item": "Pdaily0",
            "shopName": new GameText("DAILY_TELEPORTS"),
            "description": new GameText("Each_purchase_gives_+13_daily_teleports_every_day,_forever._You_can_use_these_on_the_Map_Screen._You_can_be_gone_for_up_to_6_days_and_claim_them_all_upon_your_return!"),
            "cost": 120,
            "purchaseIndex": 71,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 1,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(36, <GemShopListingModel>{
            "order": 37,
            "item": "Pdaily1",
            "shopName": new GameText("DAILY_MINIGAME_PLAYS"),
            "description": new GameText("Each_purchase_gives_you_+4_additional_Daily_Minigame_Plays_across_your_account._These_dont_stack_from_day_to_day,_else_youd_be_swimmin'_in_them!"),
            "cost": 150,
            "purchaseIndex": 72,
            "quantity": 0,
            "costIncrement": 50,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 2,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(37, <GemShopListingModel>{
            "order": 38,
            "item": "ResetCompleted",
            "shopName": new GameText("REGULAR_TALENT_RESET"),
            "description": new GameText("Resets_all_your_talents_to_Lv_0,_and_fully_refunds_all_talent_points._This_does_NOT_reset_any_of_the_____________________Star_Tab_talents.__________________This_item_restocks_each_week."),
            "cost": 200,
            "purchaseIndex": 73,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 3,
            "itemId": "ResetCompleted",
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(38, <GemShopListingModel>{
            "order": 39,
            "item": "ResetCompletedS",
            "shopName": new GameText("STAR_TALENT_RESET"),
            "description": new GameText("Resets_all_the_talents_in_the_Star_Tab_to_Lv_0,_and_fully_refunds_all_talent_points._This_does_NOT_reset_other_talents,_only_ones_in_the_Star_Tab._This_item_restocks_each_week."),
            "cost": 300,
            "purchaseIndex": 74,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 4,
            "itemId": "ResetCompletedS",
            "limit": 3,
            "pack": undefined
        }),
        new GemShopListingBase(39, <GemShopListingModel>{
            "order": 40,
            "item": "ClassSwap",
            "shopName": new GameText("SUBCLASS_SWAP_TOKEN"),
            "description": new GameText("Lets_you_swap_subclass,_like_going_from_Barbarian_to_Squire._HOWEVER,_you_CANT_change_between_main_classes,_like_Warrior_or_Archer,_or_change_Elite_Classes_like_Blood_Berserker._Stock_refreshes_after_each_major_update."),
            "cost": 500,
            "purchaseIndex": 75,
            "quantity": 1,
            "costIncrement": 250,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 5,
            "itemId": "ClassSwap",
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(40, <GemShopListingModel>{
            "order": 41,
            "item": "ResetBox",
            "shopName": new GameText("PANDORAS_OFFICE_BOX"),
            "description": new GameText("____Resets_all_your_post_office_upgrades,_and____________refunds_all_boxes_spent._This_lets_you_choose__________different_post_office_box_upgrades!____________This_item_restocks_each_week."),
            "cost": 250,
            "purchaseIndex": 76,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 6,
            "itemId": "ResetBox",
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(41, <GemShopListingModel>{
            "order": 42,
            "item": "ClassSwapC",
            "shopName": new GameText("COMPLETE_CLASS_REDO"),
            "description": new GameText("Sets_you_back_to_being_a_Level_1_Beginner._Nothing_else_resets._You_can_then_redo_the_Class_quests_and_become_whatever_you_like._And_yea,_you_can_only_buy_ONE_of_these."),
            "cost": 999,
            "purchaseIndex": 78,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Dailies N' Resets",
            "slot": 8,
            "itemId": "ClassSwapC",
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(42, <GemShopListingModel>{
            "order": 43,
            "item": "CardPack1",
            "shopName": new GameText("NEWBIE_CARD_PACK"),
            "description": new GameText("Contains_3_cards_from_._Has_a_15%_chance_to_give_at_least_one_Boss_Card._Card_Lv_Rarities_are:_50%_for_Lv_1,_35%_for_Lv_2,_and_15%_for_Lv_3."),
            "cost": 200,
            "purchaseIndex": 64,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 1,
            "itemId": "CardPack1",
            "limit": undefined,
            "pack": {
                "pack": "CardPack1",
                "passes": 3,
                "rolls": [
                    [
                        0,
                        1,
                        2
                    ]
                ],
                "bossByPass": [
                    0.050000000000000044,
                    0.050000000000000044,
                    0.050000000000000044
                ],
                "firstSets": [
                    {
                        "category": "Blunder Hills",
                        "chance": 0.5605000000000001
                    },
                    {
                        "category": "Easy Resources",
                        "chance": 0.38949999999999996
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.050000000000000044
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsA16",
                "firstRequirement": 10,
                "firstPulls": [
                    {
                        "cards": 1,
                        "share": 0.5,
                        "code": undefined
                    },
                    {
                        "cards": 11,
                        "share": 0.35,
                        "code": "_*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 41,
                        "share": 0.15,
                        "code": "_*Math.pow(2,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsZ14",
                        "chance": 0.09
                    },
                    {
                        "item": "CardsZ0",
                        "chance": 0.3
                    },
                    {
                        "item": "CardsZ1",
                        "chance": 0.35
                    },
                    {
                        "item": "CardsZ2",
                        "chance": 0.26
                    }
                ]
            }
        }),
        new GemShopListingBase(43, <GemShopListingModel>{
            "order": 44,
            "item": "CardPack2",
            "shopName": new GameText("ANCIENT_CARD_PACK"),
            "description": new GameText("Contains_4_cards_from_any_set_in_the_game,_other_than_world_3_because_it's_not_out_yet._Has_a_40%_chance_to_give_at_least_one_Boss_Card._Card_Lv_Rarities_are:_26%_for_Lv_1,_30%_for_Lv_2,_27%_for_Lv_3,_and_17%_for_Lv_4."),
            "cost": 425,
            "purchaseIndex": 65,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 2,
            "itemId": "CardPack2",
            "limit": undefined,
            "pack": {
                "pack": "CardPack2",
                "passes": 4,
                "rolls": [
                    [
                        0,
                        1,
                        2,
                        3
                    ]
                ],
                "bossByPass": [
                    0.13,
                    0.13,
                    0.13,
                    0.13
                ],
                "firstSets": [
                    {
                        "category": "Yum-Yum Desert",
                        "chance": 0.35669999999999985
                    },
                    {
                        "category": "Medium Resources",
                        "chance": 0.5132999999999999
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.13
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsB1",
                "firstRequirement": 10,
                "firstPulls": [
                    {
                        "cards": 1,
                        "share": 0.26000000000000006,
                        "code": undefined
                    },
                    {
                        "cards": 11,
                        "share": 0.3,
                        "code": "_*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 41,
                        "share": 0.2700000000000001,
                        "code": "_*Math.pow(2,2)+1"
                    },
                    {
                        "cards": 91,
                        "share": 0.17,
                        "code": "_*Math.pow(3,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsZ15",
                        "chance": 0.04
                    },
                    {
                        "item": "CardsA15",
                        "chance": 0.05
                    },
                    {
                        "item": "CardsZ0",
                        "chance": 0.14999999999999997
                    },
                    {
                        "item": "CardsZ1",
                        "chance": 0.22000000000000003
                    },
                    {
                        "item": "CardsZ2",
                        "chance": 0.19000000000000003
                    },
                    {
                        "item": "CardsZ4",
                        "chance": 0.07
                    },
                    {
                        "item": "CardsZ6",
                        "chance": 0.04666666666666667
                    },
                    {
                        "item": "CardsZ5",
                        "chance": 0.09333333333333335
                    },
                    {
                        "item": "CardsZ7",
                        "chance": 0.04666666666666667
                    },
                    {
                        "item": "CardsZ3",
                        "chance": 0.09333333333333335
                    }
                ]
            }
        }),
        new GemShopListingBase(44, <GemShopListingModel>{
            "order": 45,
            "item": "CardPack3",
            "shopName": new GameText("ETERNAL_CARD_PACK"),
            "description": new GameText("Blah"),
            "cost": 600,
            "purchaseIndex": 65,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 3,
            "itemId": "CardPack3",
            "limit": undefined,
            "pack": {
                "pack": "CardPack3",
                "passes": 4,
                "rolls": [
                    [
                        0,
                        1,
                        2
                    ],
                    [
                        3
                    ]
                ],
                "bossByPass": [
                    0.09999999999999996,
                    0.09999999999999996,
                    0.09999999999999996,
                    1
                ],
                "firstSets": [
                    {
                        "category": "Frostbite Tundra",
                        "chance": 0.5489999999999997
                    },
                    {
                        "category": "Medium Resources",
                        "chance": 0.24803999999999998
                    },
                    {
                        "category": "Hard Resources",
                        "chance": 0.10296000000000001
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.09999999999999995
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsE0",
                "firstRequirement": 11,
                "firstPulls": [
                    {
                        "cards": 12,
                        "share": 0.29000000000000004,
                        "code": "_*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 45,
                        "share": 0.35000000000000003,
                        "code": "_*Math.pow(2,2)+1"
                    },
                    {
                        "cards": 100,
                        "share": 0.36,
                        "code": "_*Math.pow(3,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsZ16",
                        "chance": 0.019801980198019802
                    },
                    {
                        "item": "CardsA15",
                        "chance": 0.019801980198019802
                    },
                    {
                        "item": "CardsZ0",
                        "chance": 0.019801980198019802
                    },
                    {
                        "item": "CardsZ1",
                        "chance": 0.0297029702970297
                    },
                    {
                        "item": "CardsZ2",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ3",
                        "chance": 0.039603960396039604
                    },
                    {
                        "item": "CardsZ4",
                        "chance": 0.08910891089108912
                    },
                    {
                        "item": "CardsZ5",
                        "chance": 0.17821782178217824
                    },
                    {
                        "item": "CardsZ6",
                        "chance": 0.18811881188118812
                    },
                    {
                        "item": "CardsZ12",
                        "chance": 0.06930693069306933
                    },
                    {
                        "item": "CardsZ7",
                        "chance": 0.1188118811881188
                    },
                    {
                        "item": "CardsZ8",
                        "chance": 0.10891089108910892
                    },
                    {
                        "item": "CardsZ9",
                        "chance": 0.06930693069306933
                    }
                ]
            }
        }),
        new GemShopListingBase(45, <GemShopListingModel>{
            "order": 46,
            "item": "CardPack5",
            "shopName": new GameText("GALAXY_CARD_PACK"),
            "description": new GameText("Blah"),
            "cost": 650,
            "purchaseIndex": 69,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 4,
            "itemId": "CardPack5",
            "limit": undefined,
            "pack": {
                "pack": "CardPack5",
                "passes": 4,
                "rolls": [
                    [
                        0,
                        1,
                        2
                    ],
                    [
                        3
                    ]
                ],
                "bossByPass": [
                    0.09999999999999998,
                    0.09999999999999998,
                    0.09999999999999998,
                    1
                ],
                "firstSets": [
                    {
                        "category": "Hyperion Nebula",
                        "chance": 0.675
                    },
                    {
                        "category": "Medium Resources",
                        "chance": 0.14103216
                    },
                    {
                        "category": "Hard Resources",
                        "chance": 0.06812784000000001
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.09999999999999998
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsG1",
                "firstRequirement": 15,
                "firstPulls": [
                    {
                        "cards": 16,
                        "share": 0.29000000000000004,
                        "code": "_*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 61,
                        "share": 0.35,
                        "code": "_*Math.pow(2,2)+1"
                    },
                    {
                        "cards": 136,
                        "share": 0.3600000000000001,
                        "code": "_*Math.pow(3,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsZ12",
                        "chance": 0.1
                    },
                    {
                        "item": "CardsZ7",
                        "chance": 0.17142857142857143
                    },
                    {
                        "item": "CardsZ8",
                        "chance": 0.15714285714285714
                    },
                    {
                        "item": "CardsZ9",
                        "chance": 0.14285714285714285
                    },
                    {
                        "item": "CardsZ10",
                        "chance": 0.22857142857142856
                    },
                    {
                        "item": "CardsZ13",
                        "chance": 0.07142857142857142
                    },
                    {
                        "item": "CardsZ17",
                        "chance": 0.05714285714285714
                    },
                    {
                        "item": "CardsZ11",
                        "chance": 0.07142857142857142
                    }
                ]
            }
        }),
        new GemShopListingBase(46, <GemShopListingModel>{
            "order": 47,
            "item": "GemP3",
            "shopName": new GameText("EXTRA_CARD_SLOT"),
            "description": new GameText("Lets_you_equip_another_card,_so_you_can_have_more_card_bonuses!_This_applies_to_all_characters,_and_is_recommended_before_buying_card_packs!"),
            "cost": 150,
            "purchaseIndex": 63,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Usables",
            "section": "Cards",
            "slot": 5,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(47, <GemShopListingModel>{
            "order": 48,
            "item": "GemQ17",
            "shopName": new GameText("4_STAR_CARDIFIER"),
            "description": new GameText("Use_this_on_a_3_star_card_to_upgrade_it_to_4_stars!_You_can_use_it_on_any_3_star_card_you_have,_it's_up_to_you!_Each_purchase_allows_for_one_card_of_your_choice_to_be_upgraded."),
            "cost": 325,
            "purchaseIndex": 67,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 6,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(48, <GemShopListingModel>{
            "order": 49,
            "item": "CardPack6",
            "shopName": new GameText("SMOLDERIN_CARD_PACK"),
            "description": new GameText("Blah"),
            "cost": 690,
            "purchaseIndex": 61,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 7,
            "itemId": "CardPack6",
            "limit": undefined,
            "pack": {
                "pack": "CardPack6",
                "passes": 4,
                "rolls": [
                    [
                        0,
                        1,
                        2
                    ],
                    [
                        3
                    ]
                ],
                "bossByPass": [
                    0.08999999999999997,
                    0.08999999999999997,
                    0.08999999999999997,
                    1
                ],
                "firstSets": [
                    {
                        "category": "Smolderin' Plateau",
                        "chance": 0.6279000000000001
                    },
                    {
                        "category": "Hard Resources",
                        "chance": 0.2821000000000001
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.08999999999999997
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsH1",
                "firstRequirement": 25,
                "firstPulls": [
                    {
                        "cards": 26,
                        "share": 0.29,
                        "code": "t*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 101,
                        "share": 0.35,
                        "code": "t*Math.pow(2,2)+1"
                    },
                    {
                        "cards": 226,
                        "share": 0.36,
                        "code": "t*Math.pow(3,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsA15",
                        "chance": 0.0099009900990099
                    },
                    {
                        "item": "CardsZ15",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ9",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ16",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ10",
                        "chance": 0.0693069306930693
                    },
                    {
                        "item": "CardsZ13",
                        "chance": 0.0693069306930693
                    },
                    {
                        "item": "CardsZ17",
                        "chance": 0.09900990099009901
                    },
                    {
                        "item": "CardsZ11",
                        "chance": 0.12871287128712872
                    },
                    {
                        "item": "CardsZ18",
                        "chance": 0.22772277227722773
                    },
                    {
                        "item": "CardsZ19",
                        "chance": 0.1584158415841584
                    },
                    {
                        "item": "CardsZ20",
                        "chance": 0.0891089108910891
                    }
                ]
            }
        }),
        new GemShopListingBase(49, <GemShopListingModel>{
            "order": 50,
            "item": "CardPack7",
            "shopName": new GameText("SPIRIT_CARD_PACK"),
            "description": new GameText("Blah"),
            "cost": 720,
            "purchaseIndex": 70,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Cards",
            "slot": 8,
            "itemId": "CardPack7",
            "limit": undefined,
            "pack": {
                "pack": "CardPack7",
                "passes": 4,
                "rolls": [
                    [
                        0,
                        1,
                        2
                    ],
                    [
                        3
                    ]
                ],
                "bossByPass": [
                    0.08999999999999997,
                    0.08999999999999997,
                    0.08999999999999997,
                    1
                ],
                "firstSets": [
                    {
                        "category": "Spirited Valley",
                        "chance": 0.6279
                    },
                    {
                        "category": "Hard Resources",
                        "chance": 0.2821000000000001
                    },
                    {
                        "category": "Bosses",
                        "chance": 0.08999999999999997
                    }
                ],
                "laterSets": [],
                "firstCard": "CardsI1",
                "firstRequirement": 50,
                "firstPulls": [
                    {
                        "cards": 51,
                        "share": 0.29,
                        "code": "t*Math.pow(1,2)+1"
                    },
                    {
                        "cards": 201,
                        "share": 0.35000000000000003,
                        "code": "t*Math.pow(2,2)+1"
                    },
                    {
                        "cards": 451,
                        "share": 0.36000000000000004,
                        "code": "t*Math.pow(3,2)+1"
                    }
                ],
                "lastBosses": [
                    {
                        "item": "CardsA15",
                        "chance": 0.0099009900990099
                    },
                    {
                        "item": "CardsZ6",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ12",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ16",
                        "chance": 0.04950495049504951
                    },
                    {
                        "item": "CardsZ13",
                        "chance": 0.0693069306930693
                    },
                    {
                        "item": "CardsZ19",
                        "chance": 0.0693069306930693
                    },
                    {
                        "item": "CardsZ18",
                        "chance": 0.09900990099009901
                    },
                    {
                        "item": "CardsZ17",
                        "chance": 0.12871287128712872
                    },
                    {
                        "item": "CardsZ21",
                        "chance": 0.22772277227722773
                    },
                    {
                        "item": "CardsZ22",
                        "chance": 0.1584158415841584
                    },
                    {
                        "item": "CardsZ23",
                        "chance": 0.0891089108910891
                    }
                ]
            }
        }),
        new GemShopListingBase(50, <GemShopListingModel>{
            "order": 51,
            "item": "GemP11",
            "shopName": new GameText("SMOL_ARCADE_BALLS"),
            "description": new GameText("30_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!"),
            "cost": 100,
            "purchaseIndex": 79,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 1,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(51, <GemShopListingModel>{
            "order": 52,
            "item": "GemP12",
            "shopName": new GameText("MED_ARCADE_BALLS"),
            "description": new GameText("100_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!_+20%_better_value_compared_to_smol_ball_pack!"),
            "cost": 275,
            "purchaseIndex": 80,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 2,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(52, <GemShopListingModel>{
            "order": 53,
            "item": "GemP13",
            "shopName": new GameText("BIGGY_ARCADE_BALLS"),
            "description": new GameText("500_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!_+33%_better_value_compared_to_smol_ball_pack!"),
            "cost": 1250,
            "purchaseIndex": 81,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 3,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(53, <GemShopListingModel>{
            "order": 54,
            "item": "GemP15",
            "shopName": new GameText("WEEKLY_DUNGEON_BOOSTERS"),
            "description": new GameText("Get_an_additional_+3_Dungeon_runs_every_week,_FOREVER!_I_give_you_12_per_week_for_free,_so_buying_this_once,_for_example,_would_get_you_15_runs_every_week!"),
            "cost": 275,
            "purchaseIndex": 84,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 5,
            "itemId": undefined,
            "limit": 11,
            "pack": undefined
        }),
        new GemShopListingBase(54, <GemShopListingModel>{
            "order": 55,
            "item": "EquipmentKeychain0",
            "shopName": new GameText("TIER_1_KEYCHAIN"),
            "description": new GameText("Gives_you_40_keychain_fragments,_enough_to_claim_a_Tier_1_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_Base_Def, Accuracy,_Move_speed,_Base_Dmg,_Card_Drop_rate,_Money,_Base_Stat"),
            "cost": 150,
            "purchaseIndex": 86,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 6,
            "itemId": "EquipmentKeychain0",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(55, <GemShopListingModel>{
            "order": 56,
            "item": "EquipmentKeychain8",
            "shopName": new GameText("TIER_2_KEYCHAIN"),
            "description": new GameText("Gives_you_120_keychain_fragments,_enough_to_claim_a_Tier_2_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_%DEF,_Mining_XP,_Fishing_XP,_%DMG,_Drop_Rate,_Atk_speed,_Crit_chance,_Multikill"),
            "cost": 325,
            "purchaseIndex": 85,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 7,
            "itemId": "EquipmentKeychain8",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(56, <GemShopListingModel>{
            "order": 57,
            "item": "EquipmentKeychain17",
            "shopName": new GameText("TIER_3_KEYCHAIN"),
            "description": new GameText("Gives_you_300_keychain_fragments,_enough_to_claim_a_Tier_3_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_%DEF,_%Stat,_%AFK_gain,_%DMG,_mob_respawn,_Skilling_spd,_%All_stat"),
            "cost": 490,
            "purchaseIndex": 83,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Goods & Services",
            "slot": 8,
            "itemId": "EquipmentKeychain17",
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(57, <GemShopListingModel>{
            "order": 58,
            "item": "RibbonBig16",
            "shopName": new GameText("LEGEND_TIER_RIBBON"),
            "description": new GameText("30%_OFF!!!_Gives_you_a_random_ribbon_for_your_Ribbon_Shelf_in_World_4!_35%_chance_for_Tier_13,_30%_for_Tier_14,_20%_for_Tier_15,_10%_for_Tier_16,_and_5%_for_Tier_17!"),
            "cost": 690,
            "purchaseIndex": 87,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Limited Specials",
            "slot": 1,
            "itemId": "RibbonBig16",
            "limit": 20,
            "pack": undefined
        }),
        new GemShopListingBase(58, <GemShopListingModel>{
            "order": 59,
            "item": "EquipmentNametag12",
            "shopName": new GameText("MEGAFEATHER_NAMETAG"),
            "description": new GameText("Equip_this_nametag_to_make_your_nameplate_under_your_character_look_cooler!_Also_comes_with_a_nifty_1.20x_Damage_Multi!"),
            "cost": 1900,
            "purchaseIndex": 88,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Limited Specials",
            "slot": 2,
            "itemId": "EquipmentNametag12",
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(59, <GemShopListingModel>{
            "order": 60,
            "item": "GemQ19",
            "shopName": new GameText("6_STAR_CARDIFIER"),
            "description": new GameText("FREEBIE!!_Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_use_in_the_Codex."),
            "cost": 1,
            "purchaseIndex": 89,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Limited Specials",
            "slot": 3,
            "itemId": undefined,
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(60, <GemShopListingModel>{
            "order": 61,
            "item": "GemQ19",
            "shopName": new GameText("6_STAR_CARDIFIER"),
            "description": new GameText("Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!_Use_these_in_Codex."),
            "cost": 880,
            "purchaseIndex": 90,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Usables",
            "section": "Limited Specials",
            "slot": 4,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(61, <GemShopListingModel>{
            "order": 62,
            "item": "GemP1",
            "shopName": new GameText("INFINITY_HAMMER"),
            "description": new GameText("Lets_you_produce_TWO_anvil_items_at_once!_Applies_to_all_characters_you_make._Stacks_with_other_bonuses_that_give_+1_anvil_hammer."),
            "cost": 300,
            "purchaseIndex": 103,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 1,
            "itemId": undefined,
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(62, <GemShopListingModel>{
            "order": 63,
            "item": "GemP4",
            "shopName": new GameText("BRIMSTONE_FORGE_SLOT"),
            "description": new GameText("Brimstone_slots_smelt_bars_50%_faster,_and_have_+50%_multi-bar_chance,_meaning_you'll_get_extra_bars_for_every_ore!_These_MULTIPLY_with_forge_upgrades,_so_they're_always_good!"),
            "cost": 100,
            "purchaseIndex": 104,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 2,
            "itemId": undefined,
            "limit": 16,
            "pack": undefined
        }),
        new GemShopListingBase(63, <GemShopListingModel>{
            "order": 64,
            "item": "GemP6",
            "shopName": new GameText("IVORY_BUBBLE_CAULDRONS"),
            "description": new GameText("Can_assign_+2_extra_players_to_this_cauldron._Also_has_1.5x_faster_brewing,_and_1.5x_higher_new_bubble_chance."),
            "cost": 300,
            "purchaseIndex": 105,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 3,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(64, <GemShopListingModel>{
            "order": 65,
            "item": "GemP7",
            "shopName": new GameText("BLEACH_LIQUID_CAULDRONS"),
            "description": new GameText("Can_assign_+1_extra_player_to_this_cauldron._Also_has_1.5x_higher_Liquid_Cap,_and_1.5x_faster_liquid_regeneration_rate._Unlike_the_Bubble_Cauldrons,_you_have_to_buy_these_in_order."),
            "cost": 250,
            "purchaseIndex": 106,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 4,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(65, <GemShopListingModel>{
            "order": 66,
            "item": "GemP5",
            "shopName": new GameText("OBOL_STORAGE_SPACE"),
            "description": new GameText("Every_purchase_gives_+4_Circle_Slots._Every_2nd_purchase_gives_+4_Square_Slots._Every_3rd_purchase_gives_+4_Hexagon_and_+4_Sparkle_Slots._So_buying_this_4_times_would_give_+16_Circles,_+8_square,_and_+4_Hexagon_and_Sparkle"),
            "cost": 125,
            "purchaseIndex": 57,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 5,
            "itemId": undefined,
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(66, <GemShopListingModel>{
            "order": 67,
            "item": "GemP9",
            "shopName": new GameText("QUALITY_OBOL_STACK"),
            "description": new GameText("Gives_3_random_obols._Each_obol_has_a_70%_chance_to_be_Silver,_and_30%_chance_to_be_gold._Guaranteed_at_least_1_Gold_obol_per_stack!"),
            "cost": 250,
            "purchaseIndex": 107,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 6,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(67, <GemShopListingModel>{
            "order": 68,
            "item": "GemP10",
            "shopName": new GameText("MARVELOUS_OBOL_STACK"),
            "description": new GameText("Gives_3_random_obols._Each_obol_has_65%_chance_to_be_Gold,_25%_chance_to_be_Platinum,_and_10%_chance_to_be_Dementia_rarity._Guaranteed_at_least_1_Platinum_or_Dementia_Obol_per_stack!"),
            "cost": 550,
            "purchaseIndex": 108,
            "quantity": 1,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 7,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(68, <GemShopListingModel>{
            "order": 69,
            "item": "GemP17",
            "shopName": new GameText("SIGIL_SUPERCHARGE"),
            "description": new GameText("Each_purchase_gives_you_a_permanent_bonus_of_+20%_Sigil_EXP_gain!_Remember,_you_must_reach_World_4_before_you_can_level_up_sigils!"),
            "cost": 140,
            "purchaseIndex": 110,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 1&2",
            "slot": 8,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(69, <GemShopListingModel>{
            "order": 70,
            "item": "GemQ1",
            "shopName": new GameText("CRYSTAL_3D_PRINTER"),
            "description": new GameText("Unlocks_the_2nd_printer_chamber_to_print_stuff_in!_This_lets_you_print_two_things_at_once,_on_all_characters!_It_can_even_be_the_same_thing_twice!"),
            "cost": 875,
            "purchaseIndex": 111,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 1,
            "itemId": undefined,
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(70, <GemShopListingModel>{
            "order": 71,
            "item": "GemQ2",
            "shopName": new GameText("MORE_SAMPLE_SPACES"),
            "description": new GameText("Unlocks_+1_space_to_take_samples_in._These_are_the_tiny_blue_squares._Buy_this_if_you_want_to_juggle_between_different_samples_without_having_to_retake_them_all_the_time."),
            "cost": 250,
            "purchaseIndex": 112,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 2,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(71, <GemShopListingModel>{
            "order": 72,
            "item": "GemQ3",
            "shopName": new GameText("BURNING_BAD_BOOKS"),
            "description": new GameText("Raises_the_minimum_level_of_books_from_the_Talent_Book_Library_by_+5._This_means_it's_more_likely_for_you_to_get_the_highest_possible_level_books!"),
            "cost": 250,
            "purchaseIndex": 113,
            "quantity": 0,
            "costIncrement": 75,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 3,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(72, <GemShopListingModel>{
            "order": 73,
            "item": "GemQ4",
            "shopName": new GameText("PRAYER_SLOTS"),
            "description": new GameText("Lets_you_equip_+1_more_Prayer_at_the_same_time,_on_all_characters!"),
            "cost": 250,
            "purchaseIndex": 114,
            "quantity": 0,
            "costIncrement": 75,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 4,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(73, <GemShopListingModel>{
            "order": 74,
            "item": "GemQ5",
            "shopName": new GameText("ZEN_COGS"),
            "description": new GameText("These_premium_cogs_are_the_best_in_the_game!_Yin_Cogs_have_the_best_base_stats!_Yang_Cogs_have_the_best_Surround_Effects!_Each_purchase_gives_1_of_each!"),
            "cost": 500,
            "purchaseIndex": 115,
            "quantity": 0,
            "costIncrement": 125,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 5,
            "itemId": undefined,
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(74, <GemShopListingModel>{
            "order": 75,
            "item": "GemQ6",
            "shopName": new GameText("COG_INVENTORY_SPACE"),
            "description": new GameText("Each_purchase_gives_you_+4_cog_inventory_spaces,_to_store_all_your_cogs_in!"),
            "cost": 100,
            "purchaseIndex": 116,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 6,
            "itemId": undefined,
            "limit": 20,
            "pack": undefined
        }),
        new GemShopListingBase(75, <GemShopListingModel>{
            "order": 76,
            "item": "GemQ7",
            "shopName": new GameText("TOWER_BUILDING_SLOTS"),
            "description": new GameText("Unlocks_+1_more_slot_to_build_towers_in!_Remember,_each_slot_builds_at_your_FULL_build_rate,_so_this_upgrade_helps_massively_to_upgrade_all_your_towers_to_max_level!"),
            "cost": 350,
            "purchaseIndex": 117,
            "quantity": 0,
            "costIncrement": 100,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 7,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(76, <GemShopListingModel>{
            "order": 77,
            "item": "GemQ8",
            "shopName": new GameText("FLUORESCENT_FLAGGIES"),
            "description": new GameText("Makes_your_flaggies_unlock_spaces_faster,_opening_up_your_board_for_more_cogs!_Each_purchase_boosts_Flaggy_rate_by_+50%"),
            "cost": 250,
            "purchaseIndex": 118,
            "quantity": 0,
            "costIncrement": 75,
            "tab": "Bonuses",
            "section": "World 3",
            "slot": 8,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(77, <GemShopListingModel>{
            "order": 78,
            "item": "GemQ10",
            "shopName": new GameText("ROYAL_EGG_CAP"),
            "description": new GameText("Boosts_the_max_number_of_eggs_in_your_breeding_nest_by_+1._ALSO,_as_an_added_bonus,_you_get_1.10x_New_Mob_Breeding_Chance_for_each_time_you_buy_this!"),
            "cost": 350,
            "purchaseIndex": 119,
            "quantity": 0,
            "costIncrement": 50,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 1,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(78, <GemShopListingModel>{
            "order": 79,
            "item": "GemQ11",
            "shopName": new GameText("RICHELIN_KITCHEN"),
            "description": new GameText("Upgrades_1_kitchen,_in_order_from_first_to_last,_to_a_Richelin_Kitchen!_These_have_3x_Meal_Cooking_Speed,_2x_New_Recipe_Speed,_and_40%_Cheaper_Upgrade_Costs!"),
            "cost": 250,
            "purchaseIndex": 120,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 2,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(79, <GemShopListingModel>{
            "order": 80,
            "item": "GemQ12",
            "shopName": new GameText("CONSOLE_CHIP"),
            "description": new GameText("Gives_you_a_random_console_chip._There_are_currently_22_Chips_in_the_game,_so_you_have_a_1_in______22_chance_of_getting_any_particular_chip.______This_item_restocks_each_week."),
            "cost": 385,
            "purchaseIndex": 121,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 3,
            "itemId": undefined,
            "limit": 7,
            "pack": undefined
        }),
        new GemShopListingBase(80, <GemShopListingModel>{
            "order": 81,
            "item": "GemQ13",
            "shopName": new GameText("MAINFRAME_JEWEL"),
            "description": new GameText("Gives_you_a_random_Jewel_that_you_don't_already____own._No_need_to_worry_about_duplicate_jewels!____This_item_restocks_each_week,_unless_you_own_all_Jewels,_then_it_wont_restock."),
            "cost": 450,
            "purchaseIndex": 122,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 4,
            "itemId": undefined,
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(81, <GemShopListingModel>{
            "order": 82,
            "item": "GemQ14",
            "shopName": new GameText("SOUPED_UP_TUBE"),
            "description": new GameText("Each_purchase_soups_up_2_lab_Tubes._Players_in_souped-up_tubes_get_2x_Lab_EXP_gain,_and_+30%_Line_Width._Keep_in_mind,_players_are_placed_in_tubes_in_chronological_order."),
            "cost": 480,
            "purchaseIndex": 123,
            "quantity": 0,
            "costIncrement": 65,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 5,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(82, <GemShopListingModel>{
            "order": 83,
            "item": "GemQ15",
            "shopName": new GameText("MOB_STORAGE"),
            "description": new GameText("Unlocks_12_Mob_storage_spaces,_which_is_an_entire_row!_"),
            "cost": 325,
            "purchaseIndex": 124,
            "quantity": 0,
            "costIncrement": 55,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 6,
            "itemId": undefined,
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(83, <GemShopListingModel>{
            "order": 84,
            "item": "GemQ16",
            "shopName": new GameText("FENCEYARD_SPACE"),
            "description": new GameText("Unlocks_2_Fenceyard_slots,_which_are_great_for_Breedability_Mobs_and_Shiny_Mobs!"),
            "cost": 275,
            "purchaseIndex": 125,
            "quantity": 0,
            "costIncrement": 45,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 7,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(84, <GemShopListingModel>{
            "order": 85,
            "item": "GemP56",
            "shopName": new GameText("NEW_MEAL"),
            "description": new GameText("Each_purchase_unlocks_a_new_meal_type_to_cook!_You're_meant_to_unlock_all_the_meals_for_free_with_spices,_but_you_can_buy_them_here_instead_if_you're_having_trouble..."),
            "cost": 250,
            "purchaseIndex": 126,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 4",
            "slot": 8,
            "itemId": undefined,
            "limit": undefined,
            "pack": undefined
        }),
        new GemShopListingBase(85, <GemShopListingModel>{
            "order": 86,
            "item": "GemP20",
            "shopName": new GameText("MIRACLE_CHEST"),
            "description": new GameText("Gives_you_1_Miracle_Chest_from_a_random_island!_These_have_20x_more_treasure_and_30x_higher_____Artifact_chance,_including_Ancient_Artifacts!______________This_item_restocks_each_day."),
            "cost": 275,
            "purchaseIndex": 127,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 1,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(86, <GemShopListingModel>{
            "order": 87,
            "item": "GemP53",
            "shopName": new GameText("DAVEY_JONES_TRAINING"),
            "description": new GameText("Each_purchase_boosts_the_following_Sailing_stats_by_1.50x:Boat_Travel_Speed,_Loot_Value_from_chests,_Artifact_Find_Chance,_and_Captain_EXP_gain_per_trip._Also_reduces_minimum_travel_time_by_4_minutes."),
            "cost": 450,
            "purchaseIndex": 8,
            "quantity": 0,
            "costIncrement": 10,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 2,
            "itemId": undefined,
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(87, <GemShopListingModel>{
            "order": 88,
            "item": "GemP21",
            "shopName": new GameText("CHEST_SLUGGO"),
            "description": new GameText("Increases_the_maximum_number_of_chests_your_sailing_Loot_Pile_can_hold_by_+1!_Also_adds_a_Chest_Sluggo_to_roam_around_your_dock!_(Note:Not_every_purchase_will_visually_add_another_slug,_it'd_be_too_chaotic!)"),
            "cost": 320,
            "purchaseIndex": 129,
            "quantity": 0,
            "costIncrement": 30,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 3,
            "itemId": undefined,
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(88, <GemShopListingModel>{
            "order": 89,
            "item": "GemP26",
            "shopName": new GameText("ANCIENT_ARTIFACT"),
            "description": new GameText("Upgrades_a_random_artifact_you_own_to_its_ANCIENT_form!_100%_Success_chance,_no_foolin!_This_item_restocks_every_week._See_Guild_GP_claim_for_when_that_happens._You_must_own_a_normal_artifact_to_buy_this."),
            "cost": 690,
            "purchaseIndex": 134,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 4,
            "itemId": undefined,
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(89, <GemShopListingModel>{
            "order": 90,
            "item": "GemP22",
            "shopName": new GameText("DIVINITY_SPARKIE"),
            "description": new GameText("Boosts_the_amount_of_Divinity_Points_and_Divinity_EXP_gained_by_+25%_for_all_of_your_players!_Also_adds_a_divinity_sparkie_that_wanders_around_the_deity_volcanos,_pondering_its_existence."),
            "cost": 250,
            "purchaseIndex": 130,
            "quantity": 0,
            "costIncrement": 50,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 5,
            "itemId": undefined,
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(90, <GemShopListingModel>{
            "order": 91,
            "item": "GemP23",
            "shopName": new GameText("GOLDEN_SPRINKLER"),
            "description": new GameText("The_Sprinkler_in_the_garden,_which_instantly_regrows_sprouts,_now_has_a_30%_chance_to_not_use_up_its_charge!_Each_additional_purchase_boosts_this_chance_by_1.5x!_Instantly_unlocks_Sprinkler_if_not_unlocked_yet!"),
            "cost": 425,
            "purchaseIndex": 131,
            "quantity": 0,
            "costIncrement": 25,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 6,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(91, <GemShopListingModel>{
            "order": 92,
            "item": "GemP24",
            "shopName": new GameText("LAVA_SPROUTS"),
            "description": new GameText("Increases_the_maximum_number_of_sprouts_your_garden_can_hold_by_+1!_Also_adds_a_small_lava_sprout_to_your_underground_gamer_lair,_which_complements_the_dankness_of_the_ground_walls!"),
            "cost": 360,
            "purchaseIndex": 133,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 7,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(92, <GemShopListingModel>{
            "order": 93,
            "item": "GemP57",
            "shopName": new GameText("SNEHEBATU_LINK"),
            "description": new GameText("Your_entire_account_is_permanently_linked_to_Snehebatu!_This_means_you_always_get_his_Major_and_Minor_bonuses_without_being_linked,_so_you_can_link_to_a_different_divinity_and_get_THEIR_bonus!"),
            "cost": 950,
            "purchaseIndex": 9,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 5",
            "slot": 8,
            "itemId": undefined,
            "limit": 1,
            "pack": undefined
        }),
        new GemShopListingBase(93, <GemShopListingModel>{
            "order": 94,
            "item": "GemP27",
            "shopName": new GameText("PLOT_OF_LAND"),
            "description": new GameText("Permanently_gives_you_+1_Land_Plot_to_grow_crops_in!"),
            "cost": 420,
            "purchaseIndex": 135,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 1,
            "itemId": undefined,
            "limit": 12,
            "pack": undefined
        }),
        new GemShopListingBase(94, <GemShopListingModel>{
            "order": 95,
            "item": "GemP28",
            "shopName": new GameText("PRISTINE_CHARM"),
            "description": new GameText("Gives_you_a_random_Pristine_Charm!_Find_it_in_your_Sneaking_Inventory._You_cannot_get_duplicates_from_this._This_item_restocks_each_day."),
            "cost": 790,
            "purchaseIndex": 136,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 2,
            "itemId": undefined,
            "limit": 2,
            "pack": undefined
        }),
        new GemShopListingBase(95, <GemShopListingModel>{
            "order": 96,
            "item": "GemP29",
            "shopName": new GameText("SHROOM_FAMILIAR"),
            "description": new GameText("Adds_a_shroom_familiar_to_your_Summoning_Sanctuary,_which_gives_a_permanent_1.40x_bonus_to_all_Essence_gain."),
            "cost": 650,
            "purchaseIndex": 137,
            "quantity": 0,
            "costIncrement": 10,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 3,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(96, <GemShopListingModel>{
            "order": 97,
            "item": "GemP54",
            "shopName": new GameText("NOVELTY_JADE_COINS"),
            "description": new GameText("Each_purchase_boosts_your_jade_coin_gain_by_2x!_So_two_purchases_will_gives_4x,_then_8x,_then_16x,_then_32x,_then_a_super_64x!"),
            "cost": 460,
            "purchaseIndex": 10,
            "quantity": 0,
            "costIncrement": 20,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 4,
            "itemId": undefined,
            "limit": 7,
            "pack": undefined
        }),
        new GemShopListingBase(97, <GemShopListingModel>{
            "order": 98,
            "item": "GemP31",
            "shopName": new GameText("INSTAGROW_GENERATOR"),
            "description": new GameText("Each_purchase_gives_+2_daily_crop_instagrows_every_day_you_log_in,_forever._Also,_each_purchase_gives_+20%_additional_chance_for_+1_crop_when_fully_grown."),
            "cost": 610,
            "purchaseIndex": 139,
            "quantity": 0,
            "costIncrement": 50,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 5,
            "itemId": undefined,
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(98, <GemShopListingModel>{
            "order": 99,
            "item": "GemP32",
            "shopName": new GameText("LIFE_REFILL"),
            "description": new GameText("Refills_1_life_in_Summoning,_so_you_can_try_again_now_without_waiting_for_the_free_life_refill_you_get_every_day._This_restocks_every_day,_so_you_can_buy_15_every_day."),
            "cost": 60,
            "purchaseIndex": 140,
            "quantity": 0,
            "costIncrement": 9,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 6,
            "itemId": undefined,
            "limit": 15,
            "pack": undefined
        }),
        new GemShopListingBase(99, <GemShopListingModel>{
            "order": 100,
            "item": "GemP55",
            "shopName": new GameText("KING_OF_ALL_WINNERS"),
            "description": new GameText("Boosts_all_of_your_Winner_Bonuses_from_summoning_by_1.10x!_So_if_you_bought_this_say,_three_times,_all_your_Winner_Bonuses_would_be_1.30x_bigger!"),
            "cost": 590,
            "purchaseIndex": 11,
            "quantity": 0,
            "costIncrement": 20,
            "tab": "Bonuses",
            "section": "World 6",
            "slot": 7,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(100, <GemShopListingModel>{
            "order": 101,
            "item": "GemP48",
            "shopName": new GameText("GALLERY_SHOWCASES"),
            "description": new GameText("Gives_you_+1_gallery_slot,_wherein_Trophies_give_100%_of_their_bonuses_instead_of_30%!_Every_2nd_purchase_will_also_BOOST_a_slot_to_give_150%,_and_every_3rd_purchase_will_SUPERBOOST_a_slot_to_give_200%_bonus!"),
            "cost": 690,
            "purchaseIndex": 40,
            "quantity": 0,
            "costIncrement": 20,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 1,
            "itemId": undefined,
            "limit": 6,
            "pack": undefined
        }),
        new GemShopListingBase(101, <GemShopListingModel>{
            "order": 102,
            "item": "GemP49",
            "shopName": new GameText("MORE_CORAL"),
            "description": new GameText("Boosts_the_amount_of_coral_you_get_for_the_Coral_Reef_every_day_by_1.20x!_Buying_all_ten_would_thus_give_a_total_bonus_of_3.00x_coral!"),
            "cost": 330,
            "purchaseIndex": 41,
            "quantity": 0,
            "costIncrement": 15,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 2,
            "itemId": undefined,
            "limit": 10,
            "pack": undefined
        }),
        new GemShopListingBase(102, <GemShopListingModel>{
            "order": 103,
            "item": "GemP50",
            "shopName": new GameText("LEGEND_TALENT_PTS"),
            "description": new GameText("Gives_you_+1_point_to_spend_on_Whallamus'_Legend_Talents!_These_are_super_powerful_and_awesome,_so_I_don't_have_that_many_in_stock!"),
            "cost": 750,
            "purchaseIndex": 42,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 3,
            "itemId": undefined,
            "limit": 5,
            "pack": undefined
        }),
        new GemShopListingBase(103, <GemShopListingModel>{
            "order": 104,
            "item": "GemP51",
            "shopName": new GameText("SUPER_AUTO_MODE"),
            "description": new GameText("Each_purchase_lets_you_click_the_Auto_button_in_Spelunking_tunnels_1_additional_time_to_make_it_go_2x_faster!_Each_purchase_also_gives_2x_Spelunking_POW._NOTE:You_unlock_a_slow_version_of_Auto_Mode_for_free_later."),
            "cost": 580,
            "purchaseIndex": 43,
            "quantity": 0,
            "costIncrement": 40,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 4,
            "itemId": undefined,
            "limit": 4,
            "pack": undefined
        }),
        new GemShopListingBase(104, <GemShopListingModel>{
            "order": 105,
            "item": "GemP52",
            "shopName": new GameText("BLING_BAGS"),
            "description": new GameText("Spelunking_objects_can_now_drop_Bling_Bags,_with_each_one_boosting_Amber_Gain_by_1.10x_for_the_entire_delve!_Each_purchase_here_boosts_the_chance_they_drop_by_1.50x!"),
            "cost": 490,
            "purchaseIndex": 44,
            "quantity": 0,
            "costIncrement": 0,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 5,
            "itemId": undefined,
            "limit": 8,
            "pack": undefined
        }),
        new GemShopListingBase(105, <GemShopListingModel>{
            "order": 106,
            "item": "Quest116",
            "shopName": new GameText("PROFESSIONAL_PAPERS"),
            "description": new GameText("Permanently_increase_your_AFK_Gains_for_Research_by_+2%_per_purchase!_Keep_in_mind_that_Research_AFK_Gains_is_capped_at_100%"),
            "cost": 350,
            "purchaseIndex": 45,
            "quantity": 0,
            "costIncrement": 30,
            "tab": "Bonuses",
            "section": "World 7",
            "slot": 6,
            "itemId": "Quest116",
            "limit": 10,
            "pack": undefined
        })    
]
}
