import { EventShopUpgradeModel } from '../model/eventShopUpgradeModel';
import { GameText } from '../model/gameText';

export class EventShopUpgradeBase { constructor(public index: number, public data: EventShopUpgradeModel) { } }



export const initEventShopUpgradeRepo = () => {
    return [    
        new EventShopUpgradeBase(0, <EventShopUpgradeModel>{
            "index": 0,
            "name": new GameText("Golden_Tome"),
            "description": new GameText("Adds_a_new_DMG_Multi_bonus_type_to_the_Tome_in_World_4"),
            "price": 35
        }),
        new EventShopUpgradeBase(1, <EventShopUpgradeModel>{
            "index": 1,
            "name": new GameText("Stamp_Stack"),
            "description": new GameText("Get_+3_Stamp_LVs_every_day_for_a_random_Stamp"),
            "price": 30
        }),
        new EventShopUpgradeBase(2, <EventShopUpgradeModel>{
            "index": 2,
            "name": new GameText("Bubble_Broth"),
            "description": new GameText("Get_+5_LVs_for_a_random_Alchemy_Bubble_every_day"),
            "price": 20
        }),
        new EventShopUpgradeBase(3, <EventShopUpgradeModel>{
            "index": 3,
            "name": new GameText("Equinox_Enhancement"),
            "description": new GameText("Get_1.5x_faster_Bar_Fill_Rate_in_Equinox_Valley_in_World_3"),
            "price": 15
        }),
        new EventShopUpgradeBase(4, <EventShopUpgradeModel>{
            "index": 4,
            "name": new GameText("Supreme_Wiring"),
            "description": new GameText("+2%_Printer_Output_per_day,_taking_new_sample_resets_this"),
            "price": 45
        }),
        new EventShopUpgradeBase(5, <EventShopUpgradeModel>{
            "index": 5,
            "name": new GameText("Sleepy_Joe_Armstrong"),
            "description": new GameText("+20%_AFK_Gains_for_all_things_IdleOn_related"),
            "price": 25
        }),
        new EventShopUpgradeBase(6, <EventShopUpgradeModel>{
            "index": 6,
            "name": new GameText("Village_Encouragement"),
            "description": new GameText("All_Villagers_in_World_5_Camp_get_1.25x_EXP_Gain"),
            "price": 40
        }),
        new EventShopUpgradeBase(7, <EventShopUpgradeModel>{
            "index": 7,
            "name": new GameText("Gilded_Vote_Button"),
            "description": new GameText("Get_+17%_higher_Ballot_Bonus_Multi_from_Voting"),
            "price": 35
        }),
        new EventShopUpgradeBase(8, <EventShopUpgradeModel>{
            "index": 8,
            "name": new GameText("Extra_Page"),
            "description": new GameText("Get_+1_more_Filter_Page._Find_it_on_the_left_side_of_Cards"),
            "price": 20
        }),
        new EventShopUpgradeBase(9, <EventShopUpgradeModel>{
            "index": 9,
            "name": new GameText("Coin_Stacking"),
            "description": new GameText("Get_a_1.50x_multiplier_to_ALL_coin_gain,_and_profit_big_time!"),
            "price": 15
        }),
        new EventShopUpgradeBase(10, <EventShopUpgradeModel>{
            "index": 10,
            "name": new GameText("Storage_Chest"),
            "description": new GameText("Get_+12_storage_slots_for_your_storage_chest"),
            "price": 20
        }),
        new EventShopUpgradeBase(11, <EventShopUpgradeModel>{
            "index": 11,
            "name": new GameText("Storage_Vault"),
            "description": new GameText("Get_+16_storage_slots_for_your_storage_chest"),
            "price": 40
        }),
        new EventShopUpgradeBase(12, <EventShopUpgradeModel>{
            "index": 12,
            "name": new GameText("Secret_Pouch"),
            "description": new GameText("Get_+3_Inventory_slots_for_your_Items_Backpack"),
            "price": 30
        }),
        new EventShopUpgradeBase(13, <EventShopUpgradeModel>{
            "index": 13,
            "name": new GameText("Ribbon_Connoisseur"),
            "description": new GameText("Get_+3_more_ribbons_every_day_for_your_Ribbon_Shelf"),
            "price": 60
        }),
        new EventShopUpgradeBase(14, <EventShopUpgradeModel>{
            "index": 14,
            "name": new GameText("Golden_Square"),
            "description": new GameText("Get_+1_Trimmed_Construction_slot,_which_has_3x_speed!"),
            "price": 23
        }),
        new EventShopUpgradeBase(15, <EventShopUpgradeModel>{
            "index": 15,
            "name": new GameText("Summoning_Star"),
            "description": new GameText("Get_+10_Summoning_Doublers,_used_on_Summoning_Upgrades!"),
            "price": 50
        }),
        new EventShopUpgradeBase(16, <EventShopUpgradeModel>{
            "index": 16,
            "name": new GameText("Royal_Vote_Button"),
            "description": new GameText("Get_+30%_higher_Ballot_Bonus_Multi_instead_of_+17%"),
            "price": 35
        }),
        new EventShopUpgradeBase(17, <EventShopUpgradeModel>{
            "index": 17,
            "name": new GameText("Another_Page"),
            "description": new GameText("Get_+1_more_Filter_Page._Find_it_on_the_left_side_of_Cards"),
            "price": 50
        }),
        new EventShopUpgradeBase(18, <EventShopUpgradeModel>{
            "index": 18,
            "name": new GameText("Extra_Exaltedness"),
            "description": new GameText("Get_+1_Exalted_Stamp_use,_and_+20%_Exalt_Bonus."),
            "price": 35
        }),
        new EventShopUpgradeBase(19, <EventShopUpgradeModel>{
            "index": 19,
            "name": new GameText("Smiley_Statue"),
            "description": new GameText("All_statues_give_1.30x_higher_bonuses,_forever!"),
            "price": 90
        }),
        new EventShopUpgradeBase(20, <EventShopUpgradeModel>{
            "index": 20,
            "name": new GameText("Government_Subsidy"),
            "description": new GameText("Get_1.60x_more_coins_from_defeating_monsters!"),
            "price": 17
        }),
        new EventShopUpgradeBase(21, <EventShopUpgradeModel>{
            "index": 21,
            "name": new GameText("Automated_Mail"),
            "description": new GameText("Get_+5_Boxes_at_the_Post_Office_every_day_you_play!"),
            "price": 15
        }),
        new EventShopUpgradeBase(22, <EventShopUpgradeModel>{
            "index": 22,
            "name": new GameText("Friendly_Slot"),
            "description": new GameText("Adds_+1_more_slot_for_your_Friend_Bonuses_in_Codex!"),
            "price": 12
        }),
        new EventShopUpgradeBase(23, <EventShopUpgradeModel>{
            "index": 23,
            "name": new GameText("Fossil_Meritocracy"),
            "description": new GameText("Get_+20%_higher_Meritocracy_Bonus_in_World_7"),
            "price": 45
        }),
        new EventShopUpgradeBase(24, <EventShopUpgradeModel>{
            "index": 24,
            "name": new GameText("Bonus_Points"),
            "description": new GameText("You_now_earn_1.5x_PTS_for_the_Hoops_and_Darts_shops!"),
            "price": 20
        }),
        new EventShopUpgradeBase(25, <EventShopUpgradeModel>{
            "index": 25,
            "name": new GameText("Coolral"),
            "description": new GameText("Boosts_daily_gain_for_the_Coral_Reef_in_W7_by_1.30x"),
            "price": 30
        }),
        new EventShopUpgradeBase(26, <EventShopUpgradeModel>{
            "index": 26,
            "name": new GameText("Plain_Showcase"),
            "description": new GameText("Get_+1_more_trophy_slot_for_the_Gallery_in_World_7"),
            "price": 35
        }),
        new EventShopUpgradeBase(27, <EventShopUpgradeModel>{
            "index": 27,
            "name": new GameText("Singed_Tome"),
            "description": new GameText("Adds_a_new_Drop_Rate_Multi_bonus_to_the_Tome_in_World_4"),
            "price": 125
        }),
        new EventShopUpgradeBase(28, <EventShopUpgradeModel>{
            "index": 28,
            "name": new GameText("Higgs_Boson"),
            "description": new GameText("All_atoms_have_a_+20_higher_Max_LV"),
            "price": 150
        }),
        new EventShopUpgradeBase(29, <EventShopUpgradeModel>{
            "index": 29,
            "name": new GameText("Worldclass_Showcase"),
            "description": new GameText("Turns_a_Gallery_Slot_in_World_7_to_Grade_4"),
            "price": 180
        }),
        new EventShopUpgradeBase(30, <EventShopUpgradeModel>{
            "index": 30,
            "name": new GameText("King_of_the_Rack"),
            "description": new GameText("+10%_Hat_Rack_Bonus_Multi"),
            "price": 35
        }),
        new EventShopUpgradeBase(31, <EventShopUpgradeModel>{
            "index": 31,
            "name": new GameText("Omega_Bubble"),
            "description": new GameText("Kattlekruk_divinity_gives_1.50x_more_daily_bubbles"),
            "price": 90
        }),
        new EventShopUpgradeBase(32, <EventShopUpgradeModel>{
            "index": 32,
            "name": new GameText("Legend_Scroll"),
            "description": new GameText("Get_+2_more_Legend_Talent_PTS_for_World_7"),
            "price": 25
        }),
        new EventShopUpgradeBase(33, <EventShopUpgradeModel>{
            "index": 33,
            "name": new GameText("Kaleidoscope"),
            "description": new GameText("Gives_you_1_more_Kaleidoscope_for_Research_in_World_7"),
            "price": 35
        }),
        new EventShopUpgradeBase(34, <EventShopUpgradeModel>{
            "index": 34,
            "name": new GameText("Magnifying_Glass"),
            "description": new GameText("Gives_you_1_more_Magnifier_for_Research_in_World_7"),
            "price": 25
        }),
        new EventShopUpgradeBase(35, <EventShopUpgradeModel>{
            "index": 35,
            "name": new GameText("Keen_Observations"),
            "description": new GameText("Get_+3_more_Daily_Attempts_at_finding_Observations!"),
            "price": 33
        }),
        new EventShopUpgradeBase(36, <EventShopUpgradeModel>{
            "index": 36,
            "name": new GameText("Shape_Obsession"),
            "description": new GameText("Get_+1_more_Shape_for_your_Research_Grid_in_World_7"),
            "price": 200
        }),
        new EventShopUpgradeBase(37, <EventShopUpgradeModel>{
            "index": 37,
            "name": new GameText("Rift_Guy_Sticker"),
            "description": new GameText("Increases_all_Sticker_Bonuses_by_+30%"),
            "price": 75
        }),
        new EventShopUpgradeBase(38, <EventShopUpgradeModel>{
            "index": 38,
            "name": new GameText("Glimbo_Coupon"),
            "description": new GameText("Lowers_the_cost_of_all_Glimbo_Trades_in_World_7_by_25%"),
            "price": 60
        }),
        new EventShopUpgradeBase(39, <EventShopUpgradeModel>{
            "index": 39,
            "name": new GameText("Tiny_Cog_Twins"),
            "description": new GameText("Daily_producion_of_Tiny_Cogs_is_now_double!"),
            "price": 175
        }),
        new EventShopUpgradeBase(40, <EventShopUpgradeModel>{
            "index": 40,
            "name": new GameText("Glimbo_VIP_Pass"),
            "description": new GameText("Each_Glimbo_Trade_boosts_Vault_Max_LV_by_+2_not_+1"),
            "price": 210
        }),
        new EventShopUpgradeBase(41, <EventShopUpgradeModel>{
            "index": 41,
            "name": new GameText("Golden_Registrant"),
            "description": new GameText("Registering_for_Tournament_gives_1000_Gold_Balls"),
            "price": 15
        }),
        new EventShopUpgradeBase(42, <EventShopUpgradeModel>{
            "index": 42,
            "name": new GameText("Glass_Dice"),
            "description": new GameText("+50%_total_Crystal_Mob_Spawn_Chance"),
            "price": 35
        }),
        new EventShopUpgradeBase(43, <EventShopUpgradeModel>{
            "index": 43,
            "name": new GameText("Magnate_Exotica"),
            "description": new GameText("+8_weekly_Exotic_Market_purchases_and_+30%_are_free"),
            "price": 170
        }),
        new EventShopUpgradeBase(44, <EventShopUpgradeModel>{
            "index": 44,
            "name": new GameText("Minehead_Money"),
            "description": new GameText("Earn_2x_more_currency_for_World_7's_Depth_Charge"),
            "price": 35
        }),
        new EventShopUpgradeBase(45, <EventShopUpgradeModel>{
            "index": 45,
            "name": new GameText("Sushi_Stackz"),
            "description": new GameText("Earn_2x_more_currency_for_World_7's_Sushi_Station"),
            "price": 20
        }),
        new EventShopUpgradeBase(46, <EventShopUpgradeModel>{
            "index": 46,
            "name": new GameText("Research_Registrant"),
            "description": new GameText("Registering_for_Tournament_gives_12hrs_Research_gains"),
            "price": 180
        }),
        new EventShopUpgradeBase(47, <EventShopUpgradeModel>{
            "index": 47,
            "name": new GameText("Monumental_Reverence"),
            "description": new GameText("+100_LVs_for_all_Monument_bonuses_every_day_forever"),
            "price": 175
        }),
        new EventShopUpgradeBase(48, <EventShopUpgradeModel>{
            "index": 48,
            "name": new GameText("Noble_Sluggo"),
            "description": new GameText("Roams_your_dock,_giving_1.50x_Artifact_Find_chance"),
            "price": 90
        }),
        new EventShopUpgradeBase(49, <EventShopUpgradeModel>{
            "index": 49,
            "name": new GameText("Doggie_Sticker"),
            "description": new GameText("Boosts_Sticker_odds_by_2x_daily,_resets_when_finding_one"),
            "price": 250
        }),
        new EventShopUpgradeBase(50, <EventShopUpgradeModel>{
            "index": 50,
            "name": new GameText("6_Star_Cardifiers"),
            "description": new GameText("Gives_you_EIGHT_usable_6star_cardifiers!"),
            "price": 200
        }),
        new EventShopUpgradeBase(51, <EventShopUpgradeModel>{
            "index": 51,
            "name": new GameText("Elegant_Ribbons"),
            "description": new GameText("New_ribbons_have_25%_chance_to_be_+1_Tier_higher!"),
            "price": 190
        }),
        new EventShopUpgradeBase(52, <EventShopUpgradeModel>{
            "index": 52,
            "name": new GameText("Fishmaxxing"),
            "description": new GameText("5x_Fish_and_75%_cheaper_upgrades_for_Poppy!"),
            "price": 275
        }),
        new EventShopUpgradeBase(53, <EventShopUpgradeModel>{
            "index": 53,
            "name": new GameText("Dough_Roller"),
            "description": new GameText("2x_Cooking_Speed"),
            "price": 50
        }),
        new EventShopUpgradeBase(54, <EventShopUpgradeModel>{
            "index": 54,
            "name": new GameText("Bejeweled_Ladle"),
            "description": new GameText("+5_Purple_and_Yellow_PTS_for_Cooking_Mastery!"),
            "price": 250
        }),
        new EventShopUpgradeBase(55, <EventShopUpgradeModel>{
            "index": 55,
            "name": new GameText("Boat_Discount"),
            "description": new GameText("All_sailing_boat_upgrades_are_30%_cheaper"),
            "price": 100
        }),
        new EventShopUpgradeBase(56, <EventShopUpgradeModel>{
            "index": 56,
            "name": new GameText("Big_Clot"),
            "description": new GameText("Earn_2x_more_currency_from_World_7's_Jelly_Operator"),
            "price": 30
        }),
        new EventShopUpgradeBase(57, <EventShopUpgradeModel>{
            "index": 57,
            "name": new GameText("Ivory_Locket"),
            "description": new GameText("+3_Slot_Unlocks_for_Jelly_Operator"),
            "price": 100
        }),
        new EventShopUpgradeBase(58, <EventShopUpgradeModel>{
            "index": 58,
            "name": new GameText("Meatmaxxing"),
            "description": new GameText("3x_Fish_and_50%_cheaper_upgrades_for_Bubba!"),
            "price": 250
        }),
        new EventShopUpgradeBase(59, <EventShopUpgradeModel>{
            "index": 59,
            "name": new GameText("Smol_Pouch"),
            "description": new GameText("Get_+2_Inventory_slots_for_your_Items_Backpack"),
            "price": 25
        }),
        new EventShopUpgradeBase(60, <EventShopUpgradeModel>{
            "index": 60,
            "name": new GameText("A_North_Star"),
            "description": new GameText("+1_Black_Star_to_use_in_the_Gaming_Palette"),
            "price": 60
        }),
        new EventShopUpgradeBase(61, <EventShopUpgradeModel>{
            "index": 61,
            "name": new GameText("Organic_Label"),
            "description": new GameText("+5_uses,_doubles_your_choice_of_Exotic_Market_upgrade!"),
            "price": 90
        }),
        new EventShopUpgradeBase(62, <EventShopUpgradeModel>{
            "index": 62,
            "name": new GameText("Extra_Lumi"),
            "description": new GameText("+50%_Lumi_Gains_for_the_Menagerie_in_World_7"),
            "price": 50
        }),
        new EventShopUpgradeBase(63, <EventShopUpgradeModel>{
            "index": 63,
            "name": new GameText("Menagerie_Shell"),
            "description": new GameText("Instantly_get_+5_Shells_for_the_Luminous_Menagerie"),
            "price": 250
        }),
        new EventShopUpgradeBase(64, <EventShopUpgradeModel>{
            "index": 64,
            "name": new GameText("Graduate_Thesis"),
            "description": new GameText("Get_+1_Research_PTS"),
            "price": 15
        }),
        new EventShopUpgradeBase(65, <EventShopUpgradeModel>{
            "index": 65,
            "name": new GameText("Gilded_Awnings"),
            "description": new GameText("+25_Max_LV_for_most_of_the_Upgrade_Vault"),
            "price": 120
        }),
        new EventShopUpgradeBase(66, <EventShopUpgradeModel>{
            "index": 66,
            "name": new GameText("Full_Kitchen_Simmer"),
            "description": new GameText("10x_Max_Fuel_Capacity_for_the_Sushi_Station"),
            "price": 190
        }),
        new EventShopUpgradeBase(67, <EventShopUpgradeModel>{
            "index": 67,
            "name": new GameText("Slot_of_Friendship"),
            "description": new GameText("Adds_+1_more_slot_for_your_Friend_Bonuses"),
            "price": 200
        }),
        new EventShopUpgradeBase(68, <EventShopUpgradeModel>{
            "index": 68,
            "name": new GameText("Sharp_Pickaxe"),
            "description": new GameText("Boosts_Mining_Efficiency_by_2x"),
            "price": 25
        }),
        new EventShopUpgradeBase(69, <EventShopUpgradeModel>{
            "index": 69,
            "name": new GameText("Golden_Vine"),
            "description": new GameText("+1_Golden_Vine_slot_for_the_Cape_Vine_in_W4"),
            "price": 60
        }),
        new EventShopUpgradeBase(70, <EventShopUpgradeModel>{
            "index": 70,
            "name": new GameText("Lil_Sack"),
            "description": new GameText("All_Ore_Muncher_costs_are_reduced_by_3x"),
            "price": 70
        }),
        new EventShopUpgradeBase(71, <EventShopUpgradeModel>{
            "index": 71,
            "name": new GameText("Omega_Balls"),
            "description": new GameText("Instantly_get_+10_Omega_Balls_for_the_Arcade"),
            "price": 200
        }),
        new EventShopUpgradeBase(72, <EventShopUpgradeModel>{
            "index": 72,
            "name": new GameText("Nametag_Opus"),
            "description": new GameText("Having_5_of_the_same_nametag_now_gives_3.00x_bonus"),
            "price": 300
        })    
]
}
