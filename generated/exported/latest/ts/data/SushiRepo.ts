import { GameText } from '../model/gameText';
import { SushiModel } from '../model/sushiModel';

export class SushiBase { constructor(public index: number, public data: SushiModel) { } }



export const initSushiRepo = () => {
    return [    
        new SushiBase(0, <SushiModel>{
            "index": 0,
            "name": new GameText("Fish_Eggs"),
            "unlockDescription": new GameText("}x_multiplier_to_Research_EXP_gain"),
            "unlockBonus": 100,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(1, <SushiModel>{
            "index": 1,
            "name": new GameText("Eggroll"),
            "unlockDescription": new GameText("All_Minehead_upgrades_are_{%_cheaper"),
            "unlockBonus": 30,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(2, <SushiModel>{
            "index": 2,
            "name": new GameText("Egg_Maki"),
            "unlockDescription": new GameText("+{_daily_rolls_for_getting_new_Observations_in_Research"),
            "unlockBonus": 2,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(3, <SushiModel>{
            "index": 3,
            "name": new GameText("Sashimi"),
            "unlockDescription": new GameText("+{_Research_Points_to_buy_upgrades_with"),
            "unlockBonus": 2,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(4, <SushiModel>{
            "index": 4,
            "name": new GameText("Tuna_Maki"),
            "unlockDescription": new GameText("+{%_Research_AFK_gains..._if_you're_at_100%,_I_have_good_news_and_bad_news..."),
            "unlockBonus": 2,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(5, <SushiModel>{
            "index": 5,
            "name": new GameText("Salmon_Uramaki"),
            "unlockDescription": new GameText("Every_new_event,_you_get_+{_play_at_the_event_game,_FOREVER!"),
            "unlockBonus": 1,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(6, <SushiModel>{
            "index": 6,
            "name": new GameText("Salmon_Maki"),
            "unlockDescription": new GameText("All_Spelunk_Shop_upgrades_are_{%_cheaper"),
            "unlockBonus": 30,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(7, <SushiModel>{
            "index": 7,
            "name": new GameText("Cucumber_Uramaki"),
            "unlockDescription": new GameText("}x_artifact_find_chance"),
            "unlockBonus": 30,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(8, <SushiModel>{
            "index": 8,
            "name": new GameText("Cucumber_Maki"),
            "unlockDescription": new GameText("+{_new_magnifier_to_study_your_observations_with"),
            "unlockBonus": 1,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(9, <SushiModel>{
            "index": 9,
            "name": new GameText("Onigiri"),
            "unlockDescription": new GameText("All_Summoning_upgrades_are_{%_cheaper"),
            "unlockBonus": 30,
            "knowledgeCategory": 4,
            "knowledgeLabel": new GameText("+{%_faster_Fuel_generation"),
            "knowledgeBase": 3
        }),
        new SushiBase(10, <SushiModel>{
            "index": 10,
            "name": new GameText("Toro_Slice"),
            "unlockDescription": new GameText("All_your_breeding_Mobs_deal_}x_damage_when_fighting"),
            "unlockBonus": 100,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(11, <SushiModel>{
            "index": 11,
            "name": new GameText("Toro_Nigiri"),
            "unlockDescription": new GameText("}x_Stamina_Regen_Multi_so_you_can_get_back_to_delving_asap"),
            "unlockBonus": 25,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(12, <SushiModel>{
            "index": 12,
            "name": new GameText("Beef_Nigiri"),
            "unlockDescription": new GameText("}x_multiplier_to_Minehead_currency_gain"),
            "unlockBonus": 50,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(13, <SushiModel>{
            "index": 13,
            "name": new GameText("Beef_Tobo_Nigiri"),
            "unlockDescription": new GameText("+{_Research_Point_to_buy_upgrades"),
            "unlockBonus": 1,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(14, <SushiModel>{
            "index": 14,
            "name": new GameText("Tobiko_Maki"),
            "unlockDescription": new GameText("Whenever_you_get_a_new_ribbon,_theres_a_{%_chance_it's_1_tier_higher"),
            "unlockBonus": 10,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(15, <SushiModel>{
            "index": 15,
            "name": new GameText("Tobiko_Temaki"),
            "unlockDescription": new GameText("}x_Class_EXP_gain"),
            "unlockBonus": 25,
            "knowledgeCategory": 4,
            "knowledgeLabel": new GameText("+{%_faster_Fuel_generation"),
            "knowledgeBase": 3
        }),
        new SushiBase(16, <SushiModel>{
            "index": 16,
            "name": new GameText("Tobiko_Cluster"),
            "unlockDescription": new GameText("All_Minehead_upgrades_are_now_{%_cheaper_instead_of_just_25%"),
            "unlockBonus": 50,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(17, <SushiModel>{
            "index": 17,
            "name": new GameText("Tobo_Sardine"),
            "unlockDescription": new GameText("All_your_Exalted_Stamps_give_a_0.01x_higher_bonus_than_before"),
            "unlockBonus": 1,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(18, <SushiModel>{
            "index": 18,
            "name": new GameText("Tobo_Twins"),
            "unlockDescription": new GameText("}x_extra_coins_dropped_by_monsters"),
            "unlockBonus": 20,
            "knowledgeCategory": 6,
            "knowledgeLabel": new GameText("+{%_cheaper_upgrades"),
            "knowledgeBase": 1
        }),
        new SushiBase(19, <SushiModel>{
            "index": 19,
            "name": new GameText("Live_Squid"),
            "unlockDescription": new GameText("+{_Legend_Talent_Point._Sponsored_by_Whallamus."),
            "unlockBonus": 1,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(20, <SushiModel>{
            "index": 20,
            "name": new GameText("Live_Octopus"),
            "unlockDescription": new GameText("}x_Spelunking_POW"),
            "unlockBonus": 200,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(21, <SushiModel>{
            "index": 21,
            "name": new GameText("Calamari_Ring"),
            "unlockDescription": new GameText("+{%_grand_discovery_chance_per_Spelunking_LV"),
            "unlockBonus": 3,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(22, <SushiModel>{
            "index": 22,
            "name": new GameText("Bluefin_Ring"),
            "unlockDescription": new GameText("Unlocks_a_new_Atom,_which_boosts_Bucks_gained"),
            "unlockBonus": 1,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(23, <SushiModel>{
            "index": 23,
            "name": new GameText("Tobo_Tamago"),
            "unlockDescription": new GameText("All_your_Prisma_Bubbles_give_a_0.01x_higher_bonus_than_before"),
            "unlockBonus": 1,
            "knowledgeCategory": 4,
            "knowledgeLabel": new GameText("+{%_faster_Fuel_generation"),
            "knowledgeBase": 3
        }),
        new SushiBase(24, <SushiModel>{
            "index": 24,
            "name": new GameText("Tako_Sashimi"),
            "unlockDescription": new GameText("+{%_Research_AFK_gains"),
            "unlockBonus": 2,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(25, <SushiModel>{
            "index": 25,
            "name": new GameText("Hamachi_Sashimi"),
            "unlockDescription": new GameText("}x_Burger."),
            "unlockBonus": 30,
            "knowledgeCategory": 6,
            "knowledgeLabel": new GameText("+{%_cheaper_upgrades"),
            "knowledgeBase": 1
        }),
        new SushiBase(26, <SushiModel>{
            "index": 26,
            "name": new GameText("Fat_Tuna_Sashimi"),
            "unlockDescription": new GameText("All_Sushi_Station_upgrades_are_{%_cheaper"),
            "unlockBonus": 25,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(27, <SushiModel>{
            "index": 27,
            "name": new GameText("King_Beef_Sashimi"),
            "unlockDescription": new GameText("All_Spelunk_Shop_upgrades_are_now_{%_cheaper_instead_of_just_25%"),
            "unlockBonus": 50,
            "knowledgeCategory": 7,
            "knowledgeLabel": new GameText("}x_faster_Fuel_generation"),
            "knowledgeBase": 2
        }),
        new SushiBase(28, <SushiModel>{
            "index": 28,
            "name": new GameText("Salmon_Sashimi"),
            "unlockDescription": new GameText("}x_more_Amber_gained_from_Spelunking,_time_for_new_Biggest_Hauls!"),
            "unlockBonus": 100,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(29, <SushiModel>{
            "index": 29,
            "name": new GameText("Salmon_Nigiri"),
            "unlockDescription": new GameText("}x_bits_gained_from_Gaming"),
            "unlockBonus": 100,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(30, <SushiModel>{
            "index": 30,
            "name": new GameText("Fried_Bass_Nigiri"),
            "unlockDescription": new GameText("+{_maximum_possible_roll_when_rolling_for_new_Observations"),
            "unlockBonus": 1,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(31, <SushiModel>{
            "index": 31,
            "name": new GameText("Seasoned_Bass_Nigiri"),
            "unlockDescription": new GameText("}x_higher_odds_of_getting_new_crowns_for_the_Rat_King_in_Gaming"),
            "unlockBonus": 50,
            "knowledgeCategory": 6,
            "knowledgeLabel": new GameText("+{%_cheaper_upgrades"),
            "knowledgeBase": 1
        }),
        new SushiBase(32, <SushiModel>{
            "index": 32,
            "name": new GameText("Jumbo_Shrimp"),
            "unlockDescription": new GameText("}x_more_Stealth_for_all_your_Ninja_Twins_in_Sneaking"),
            "unlockBonus": 100,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(33, <SushiModel>{
            "index": 33,
            "name": new GameText("Aged_Shrimp_Nigiri"),
            "unlockDescription": new GameText("Get_+{_more_Exotic_Market_purchases_at_the_start_of_each_week"),
            "unlockBonus": 3,
            "knowledgeCategory": 4,
            "knowledgeLabel": new GameText("+{%_faster_Fuel_generation"),
            "knowledgeBase": 3
        }),
        new SushiBase(34, <SushiModel>{
            "index": 34,
            "name": new GameText("Tempura_Shrimp"),
            "unlockDescription": new GameText("All_Summoning_upgrades_are_now_{%_cheaper_instead_of_just_25%"),
            "unlockBonus": 50,
            "knowledgeCategory": 8,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Slots"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(35, <SushiModel>{
            "index": 35,
            "name": new GameText("Ika_Sashimi"),
            "unlockDescription": new GameText("}x_higher_farming_Evo_chance,_to_get_new_crop_types_with"),
            "unlockBonus": 100,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(36, <SushiModel>{
            "index": 36,
            "name": new GameText("Abalone_Sashimi"),
            "unlockDescription": new GameText("+{%_Hat_Rack_multi"),
            "unlockBonus": 1,
            "knowledgeCategory": 7,
            "knowledgeLabel": new GameText("}x_faster_Fuel_generation"),
            "knowledgeBase": 2
        }),
        new SushiBase(37, <SushiModel>{
            "index": 37,
            "name": new GameText("Aji_Sashimi"),
            "unlockDescription": new GameText("}x_extra_coins_dropped_by_monsters"),
            "unlockBonus": 40,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(38, <SushiModel>{
            "index": 38,
            "name": new GameText("Aji_Aji_Sashimi"),
            "unlockDescription": new GameText("All_Upgrade_Vault_upgrades_are_{%_cheaper"),
            "unlockBonus": 25,
            "knowledgeCategory": 6,
            "knowledgeLabel": new GameText("+{%_cheaper_upgrades"),
            "knowledgeBase": 1
        }),
        new SushiBase(39, <SushiModel>{
            "index": 39,
            "name": new GameText("Bubba_Grand_Salmon"),
            "unlockDescription": new GameText("Bubba_now_produces_}x_more_Meat_Slices._Business_is_BOOMING!"),
            "unlockBonus": 100,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(40, <SushiModel>{
            "index": 40,
            "name": new GameText("Tobiko_Roll"),
            "unlockDescription": new GameText("Get_+{_more_Tiny_Cogs_every_day._You_do_have_them_unlocked_by_now_right?"),
            "unlockBonus": 1,
            "knowledgeCategory": 1,
            "knowledgeLabel": new GameText("+{%_bonus_Knowledge_XP"),
            "knowledgeBase": 2
        }),
        new SushiBase(41, <SushiModel>{
            "index": 41,
            "name": new GameText("Spicy_Tuna_Roll"),
            "unlockDescription": new GameText("}x_multiplier_to_all_Sigil_EXP_gains"),
            "unlockBonus": 100,
            "knowledgeCategory": 8,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Slots"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(42, <SushiModel>{
            "index": 42,
            "name": new GameText("Salmon_Uramajor"),
            "unlockDescription": new GameText("}x_higher_Palette_Luck_in_Gaming"),
            "unlockBonus": 20,
            "knowledgeCategory": 4,
            "knowledgeLabel": new GameText("+{%_faster_Fuel_generation"),
            "knowledgeBase": 3
        }),
        new SushiBase(43, <SushiModel>{
            "index": 43,
            "name": new GameText("Sesame_Salmon_Muramajor"),
            "unlockDescription": new GameText("}x_Lab_EXP_gain"),
            "unlockBonus": 50,
            "knowledgeCategory": 9,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Fireplaces"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(44, <SushiModel>{
            "index": 44,
            "name": new GameText("Dragon_Roll"),
            "unlockDescription": new GameText("All_Sushi_Station_upgrades_are_now_{%_cheaper_instead_of_just_25%"),
            "unlockBonus": 50,
            "knowledgeCategory": 2,
            "knowledgeLabel": new GameText("+^%_chance_for_+1_Tier_for_cooked_sushi"),
            "knowledgeBase": 0.1
        }),
        new SushiBase(45, <SushiModel>{
            "index": 45,
            "name": new GameText("Imaginei_Dragonroll"),
            "unlockDescription": new GameText("All_your_Sailing_Captains_earn_}x_more_personal_EXP_than_before"),
            "unlockBonus": 25,
            "knowledgeCategory": 7,
            "knowledgeLabel": new GameText("}x_faster_Fuel_generation"),
            "knowledgeBase": 2
        }),
        new SushiBase(46, <SushiModel>{
            "index": 46,
            "name": new GameText("Dragon_Nigiri"),
            "unlockDescription": new GameText("Generate_}x_more_Divinity_PTS_for_Divinity"),
            "unlockBonus": 30,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(47, <SushiModel>{
            "index": 47,
            "name": new GameText("Tamago_Nigiri"),
            "unlockDescription": new GameText("All_Upgrade_Vault_upgrades_are_now_{%_cheaper_instead_of_just_25%"),
            "unlockBonus": 50,
            "knowledgeCategory": 8,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Slots"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(48, <SushiModel>{
            "index": 48,
            "name": new GameText("Unagi_Nigiri"),
            "unlockDescription": new GameText("}x_Drop_Rate"),
            "unlockBonus": 10,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(49, <SushiModel>{
            "index": 49,
            "name": new GameText("Soylent_Nigiri"),
            "unlockDescription": new GameText("}x_Total_DMG"),
            "unlockBonus": 10,
            "knowledgeCategory": 10,
            "knowledgeLabel": new GameText("}x_higher_chance_to_Perfecto_all_sushi"),
            "knowledgeBase": 100
        }),
        new SushiBase(50, <SushiModel>{
            "index": 50,
            "name": new GameText("Masago"),
            "unlockDescription": new GameText("+{%_Bonus_Ballot_Multiplier"),
            "unlockBonus": 10,
            "knowledgeCategory": 6,
            "knowledgeLabel": new GameText("+{%_cheaper_upgrades"),
            "knowledgeBase": 1
        }),
        new SushiBase(51, <SushiModel>{
            "index": 51,
            "name": new GameText("Masago_Temaki"),
            "unlockDescription": new GameText("+{%_Meritocracy_Bonus_Multi"),
            "unlockBonus": 10,
            "knowledgeCategory": 9,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Fireplaces"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(52, <SushiModel>{
            "index": 52,
            "name": new GameText("Masagoroll"),
            "unlockDescription": new GameText("}x_chance_for_'Blue_Chest'_Monument_Rewards"),
            "unlockBonus": 50,
            "knowledgeCategory": 8,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Slots"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(53, <SushiModel>{
            "index": 53,
            "name": new GameText("Caviar_Supreme"),
            "unlockDescription": new GameText("}x_bonuses_from_ALL_Research_upgrades"),
            "unlockBonus": 1,
            "knowledgeCategory": 10,
            "knowledgeLabel": new GameText("}x_higher_chance_to_Perfecto_all_sushi"),
            "knowledgeBase": 100
        }),
        new SushiBase(54, <SushiModel>{
            "index": 54,
            "name": new GameText("Dulce_Vitiri"),
            "unlockDescription": new GameText("+{%_Gallery_Bonus_Multi"),
            "unlockBonus": 1,
            "knowledgeCategory": 3,
            "knowledgeLabel": new GameText("}x_higher_Fuel_Capacity"),
            "knowledgeBase": 10
        }),
        new SushiBase(55, <SushiModel>{
            "index": 55,
            "name": new GameText("Wasabaisamarama"),
            "unlockDescription": new GameText("}x_Megacrop_Growth_Chance_for_getting_more_Farming_Stickers"),
            "unlockBonus": 25,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(56, <SushiModel>{
            "index": 56,
            "name": new GameText("Kraken_Roll"),
            "unlockDescription": new GameText("+{_Opals_for_your_Villagers"),
            "unlockBonus": 2,
            "knowledgeCategory": 8,
            "knowledgeLabel": new GameText("+^%_bigger_effects_from_Slots"),
            "knowledgeBase": 0.2
        }),
        new SushiBase(57, <SushiModel>{
            "index": 57,
            "name": new GameText("Leviathan_Roll"),
            "unlockDescription": new GameText("}x_extra_Treasure_found_from_opening_Sailing_Chests"),
            "unlockBonus": 30,
            "knowledgeCategory": 7,
            "knowledgeLabel": new GameText("}x_faster_Fuel_generation"),
            "knowledgeBase": 2
        }),
        new SushiBase(58, <SushiModel>{
            "index": 58,
            "name": new GameText("Golthulu_Roll"),
            "unlockDescription": new GameText("+{_Max_Build_LVs_for_all_Shrines_in_Construction"),
            "unlockBonus": 10,
            "knowledgeCategory": 5,
            "knowledgeLabel": new GameText("+^%_chance_for_free_shaker_usage"),
            "knowledgeBase": 0.05
        }),
        new SushiBase(59, <SushiModel>{
            "index": 59,
            "name": new GameText("Wasomber_Nigiri"),
            "unlockDescription": new GameText("+{%_chance_for_an_additional_Orblet_stack_to_drop_on_Royal_Guardians!"),
            "unlockBonus": 10,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(60, <SushiModel>{
            "index": 60,
            "name": new GameText("Leek_Nigiri"),
            "unlockDescription": new GameText("+{%_Resource_Collection_Rate_for_all_your_Royal_Guardian_outposts!"),
            "unlockBonus": 30,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(61, <SushiModel>{
            "index": 61,
            "name": new GameText("Atomiroll"),
            "unlockDescription": new GameText("Regal_Intervention_spawns_+{_more_Regal_Mobs_than_normal_when_triggered"),
            "unlockBonus": 2,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(62, <SushiModel>{
            "index": 62,
            "name": new GameText("Octolingo"),
            "unlockDescription": new GameText("+{%_drop_chance_for_Marble_for_your_Royal_Guardian"),
            "unlockBonus": 10,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        }),
        new SushiBase(63, <SushiModel>{
            "index": 63,
            "name": new GameText("Chromatic_Nigiri"),
            "unlockDescription": new GameText("Organelle_cell_in_Jelly_Operator_boosts_adjacent_cell_SPD_by_+0.{x_more_than_before"),
            "unlockBonus": 10,
            "knowledgeCategory": 0,
            "knowledgeLabel": new GameText("+{%_more_Bucks_generated"),
            "knowledgeBase": 20
        })    
]
}
