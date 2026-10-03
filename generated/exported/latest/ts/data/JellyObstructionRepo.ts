import { GameText } from '../model/gameText';
import { JellyObstructionModel } from '../model/jellyObstructionModel';

export class JellyObstructionBase { constructor(public index: number, public data: JellyObstructionModel) { } }



export const initJellyObstructionRepo = () => {
    return [    
        new JellyObstructionBase(0, <JellyObstructionModel>{
            "position": 0,
            "name": new GameText("Longbone"),
            "bonus": new GameText("}x_multiplier_to_Research_EXP_gain_@_Also,_+2_Jelly_Operator_slots!"),
            "bonusAmount": 50
        }),
        new JellyObstructionBase(1, <JellyObstructionModel>{
            "position": 1,
            "name": new GameText("Jawbone"),
            "bonus": new GameText("All_Rank_EXP_gain_is_}x_higher_for_all_of_your_Royal_Guardian's_Outposts_@_Also,_+2_Jelly_Operator_slots!"),
            "bonusAmount": 35
        }),
        new JellyObstructionBase(2, <JellyObstructionModel>{
            "position": 2,
            "name": new GameText("Spine"),
            "bonus": new GameText("All_forms_of_Clearing_Mobs_in_order_to_build_Outposts_on_your_Royal_Guardian_is_}x_higher"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(3, <JellyObstructionModel>{
            "position": 3,
            "name": new GameText("Antler"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_1_get_+{_PTS"),
            "bonusAmount": 5
        }),
        new JellyObstructionBase(4, <JellyObstructionModel>{
            "position": 4,
            "name": new GameText("Vertebrae"),
            "bonus": new GameText("+{_Research_Point"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(5, <JellyObstructionModel>{
            "position": 5,
            "name": new GameText("Skull"),
            "bonus": new GameText("+{_Yellow_PTS_for_Cooking_Mastery"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(6, <JellyObstructionModel>{
            "position": 6,
            "name": new GameText("Mawbone"),
            "bonus": new GameText("+{_Talent_PTS_specifically_for_the_Royal_Guardian_Masterclass"),
            "bonusAmount": 15
        }),
        new JellyObstructionBase(7, <JellyObstructionModel>{
            "position": 7,
            "name": new GameText("Reintler"),
            "bonus": new GameText("All_Optical_Monocles_generate_}x_more_Insight_for_your_Research_Observations!"),
            "bonusAmount": 40
        }),
        new JellyObstructionBase(8, <JellyObstructionModel>{
            "position": 8,
            "name": new GameText("Fatbone"),
            "bonus": new GameText("+{%_Crystal_Monster_spawn_chance_@_Also,_}x_Minehead_Currency_gain"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(9, <JellyObstructionModel>{
            "position": 9,
            "name": new GameText("Invertedbrae"),
            "bonus": new GameText("Boost_your_Damage_dealt_during_Mr._Minehead's_Depth_Charge_by_}x"),
            "bonusAmount": 30
        }),
        new JellyObstructionBase(10, <JellyObstructionModel>{
            "position": 10,
            "name": new GameText("Spinine"),
            "bonus": new GameText("+{%_total_Golden_Food_bonus"),
            "bonusAmount": 100
        }),
        new JellyObstructionBase(11, <JellyObstructionModel>{
            "position": 11,
            "name": new GameText("Demonicle"),
            "bonus": new GameText("The_first_5_upgrades_in_the_Royal_Armory_are_{%_cheaper"),
            "bonusAmount": 50
        }),
        new JellyObstructionBase(12, <JellyObstructionModel>{
            "position": 12,
            "name": new GameText("Ruby_Ring"),
            "bonus": new GameText("+{_maximum_possible_roll_when_rolling_for_new_Observations"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(13, <JellyObstructionModel>{
            "position": 13,
            "name": new GameText("Starry_Bling"),
            "bonus": new GameText("+{_Purple_PTS_for_Cooking_Mastery"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(14, <JellyObstructionModel>{
            "position": 14,
            "name": new GameText("Gold_Bangle"),
            "bonus": new GameText("}x_Drop_Rate"),
            "bonusAmount": 5
        }),
        new JellyObstructionBase(15, <JellyObstructionModel>{
            "position": 15,
            "name": new GameText("Emerald_Broach"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_2_get_+{_PTS"),
            "bonusAmount": 4
        }),
        new JellyObstructionBase(16, <JellyObstructionModel>{
            "position": 16,
            "name": new GameText("Gildrose"),
            "bonus": new GameText("}x_more_Stealth_for_all_your_Ninja_Twins_in_Sneaking"),
            "bonusAmount": 200
        }),
        new JellyObstructionBase(17, <JellyObstructionModel>{
            "position": 17,
            "name": new GameText("Opal_Pendant"),
            "bonus": new GameText("Unlocks_a_new_Atom,_which_boosts_Bloodcell_gain"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(18, <JellyObstructionModel>{
            "position": 18,
            "name": new GameText("Crescent_Bling"),
            "bonus": new GameText("All_Sushi_upgrades_are_{%_cheaper"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(19, <JellyObstructionModel>{
            "position": 19,
            "name": new GameText("Sapphire_Ring"),
            "bonus": new GameText("}x_artifact_find_chance"),
            "bonusAmount": 20
        }),
        new JellyObstructionBase(20, <JellyObstructionModel>{
            "position": 20,
            "name": new GameText("Stud_Pendant"),
            "bonus": new GameText("}x_Bluefin_Fish_gains_from_Poppy"),
            "bonusAmount": 150
        }),
        new JellyObstructionBase(21, <JellyObstructionModel>{
            "position": 21,
            "name": new GameText("Wiltrose"),
            "bonus": new GameText("}x_Spelunking_POW"),
            "bonusAmount": 30
        }),
        new JellyObstructionBase(22, <JellyObstructionModel>{
            "position": 22,
            "name": new GameText("Morning_Glory"),
            "bonus": new GameText("All_Spelunk_Shop_upgrades_are_permanently_{%_off"),
            "bonusAmount": 10
        }),
        new JellyObstructionBase(23, <JellyObstructionModel>{
            "position": 23,
            "name": new GameText("Tiger_Eye"),
            "bonus": new GameText("}x_multiplier_to_Research_EXP_gain"),
            "bonusAmount": 40
        }),
        new JellyObstructionBase(24, <JellyObstructionModel>{
            "position": 24,
            "name": new GameText("Apol"),
            "bonus": new GameText("Multiplies_Bloodcell_gain_by_}x"),
            "bonusAmount": 30
        }),
        new JellyObstructionBase(25, <JellyObstructionModel>{
            "position": 25,
            "name": new GameText("Blubbury"),
            "bonus": new GameText("All_your_Kaleidoscopes_multiply_surrounding_Magnifiers_and_Monocles_by_+{%_more_than_before"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(26, <JellyObstructionModel>{
            "position": 26,
            "name": new GameText("Pair"),
            "bonus": new GameText("The_first_10_upgrades_in_the_Royal_Armory_are_an_extra_{%_cheaper"),
            "bonusAmount": 30
        }),
        new JellyObstructionBase(27, <JellyObstructionModel>{
            "position": 27,
            "name": new GameText("Mongo"),
            "bonus": new GameText("All_Summoning_upgrades_are_{%_cheaper"),
            "bonusAmount": 200
        }),
        new JellyObstructionBase(28, <JellyObstructionModel>{
            "position": 28,
            "name": new GameText("Strabbury"),
            "bonus": new GameText("All_earned_Emperor_Bonuses_are_}x_bigger_than_before!"),
            "bonusAmount": 2
        }),
        new JellyObstructionBase(29, <JellyObstructionModel>{
            "position": 29,
            "name": new GameText("Cosmico"),
            "bonus": new GameText("When_getting_a_new_Tiny_Cog,_there's_a_{%_chance_it'll_be_+1_Tier_higher,_up_to_T10."),
            "bonusAmount": 20
        }),
        new JellyObstructionBase(30, <JellyObstructionModel>{
            "position": 30,
            "name": new GameText("Surrage"),
            "bonus": new GameText("}x_Class_EXP_gain"),
            "bonusAmount": 20
        }),
        new JellyObstructionBase(31, <JellyObstructionModel>{
            "position": 31,
            "name": new GameText("Big_Nut"),
            "bonus": new GameText("}x_Grand_Discovery_Chance_in_Spelunking"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(32, <JellyObstructionModel>{
            "position": 32,
            "name": new GameText("Splega"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_3_get_+{_PTS"),
            "bonusAmount": 3
        }),
        new JellyObstructionBase(33, <JellyObstructionModel>{
            "position": 33,
            "name": new GameText("Onyx_Apple"),
            "bonus": new GameText("+{%_higher_Multi_Meritocracy_bonus"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(34, <JellyObstructionModel>{
            "position": 34,
            "name": new GameText("Rassbury"),
            "bonus": new GameText("+{_more_weekly_Exotic_Market_purchases_for_Farming"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(35, <JellyObstructionModel>{
            "position": 35,
            "name": new GameText("Diamapair"),
            "bonus": new GameText("+{_Regal_Mob_spawned_from_your_Royal_Guardian's_'Regal_Intervention'_effect!"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(36, <JellyObstructionModel>{
            "position": 36,
            "name": new GameText("Bowling_Pin"),
            "bonus": new GameText("All_your_Prisma_Bubbles_give_a_0.01x_higher_bonus_than_before"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(37, <JellyObstructionModel>{
            "position": 37,
            "name": new GameText("Broken_Ball"),
            "bonus": new GameText("}x_Total_DMG"),
            "bonusAmount": 10
        }),
        new JellyObstructionBase(38, <JellyObstructionModel>{
            "position": 38,
            "name": new GameText("Sody_Can"),
            "bonus": new GameText("}x_Spelunking_POW"),
            "bonusAmount": 35
        }),
        new JellyObstructionBase(39, <JellyObstructionModel>{
            "position": 39,
            "name": new GameText("Balloon"),
            "bonus": new GameText("}x_Tartar_Fish_gains_from_Poppy"),
            "bonusAmount": 75
        }),
        new JellyObstructionBase(40, <JellyObstructionModel>{
            "position": 40,
            "name": new GameText("Arcade_Ticket"),
            "bonus": new GameText("Verminous_rats_in_the_Royal_Castle_have_a_+{%_higher_chance_to_drop_Parchments_of_Enchantment"),
            "bonusAmount": 15
        }),
        new JellyObstructionBase(41, <JellyObstructionModel>{
            "position": 41,
            "name": new GameText("Proball"),
            "bonus": new GameText("Your_Royal_Guardian's_Support_Camps_provide_+{%_higher_bonuses_to_connected_Outposts"),
            "bonusAmount": 5
        }),
        new JellyObstructionBase(42, <JellyObstructionModel>{
            "position": 42,
            "name": new GameText("Empty_Can"),
            "bonus": new GameText("}x_higher_odds_of_getting_new_crowns_for_the_Rat_King_in_Gaming"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(43, <JellyObstructionModel>{
            "position": 43,
            "name": new GameText("Ceramic_Ball"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_4_get_+{_PTS"),
            "bonusAmount": 3
        }),
        new JellyObstructionBase(44, <JellyObstructionModel>{
            "position": 44,
            "name": new GameText("Loveloon"),
            "bonus": new GameText("+{_slot_unlock_to_use_right_here_in_Jelly_Operator"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(45, <JellyObstructionModel>{
            "position": 45,
            "name": new GameText("Mangled_Ball"),
            "bonus": new GameText("+{_Golden_Tile_for_Mr._Minehead's_Depth_Charge_game"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(46, <JellyObstructionModel>{
            "position": 46,
            "name": new GameText("Golden_Ticket"),
            "bonus": new GameText("}x_multiplier_to_Research_EXP_gain"),
            "bonusAmount": 30
        }),
        new JellyObstructionBase(47, <JellyObstructionModel>{
            "position": 47,
            "name": new GameText("Angelpin"),
            "bonus": new GameText("+{%_Multi_Page_Drop_Chance_while_Spelunking_for_all_characters"),
            "bonusAmount": 6
        }),
        new JellyObstructionBase(48, <JellyObstructionModel>{
            "position": 48,
            "name": new GameText("Cool_Gem"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_5_get_+{_PTS"),
            "bonusAmount": 3
        }),
        new JellyObstructionBase(49, <JellyObstructionModel>{
            "position": 49,
            "name": new GameText("Pointed_Prism"),
            "bonus": new GameText("+{_Max_LV_for_all_Divinity_Blessings"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(50, <JellyObstructionModel>{
            "position": 50,
            "name": new GameText("Fancy_Facet"),
            "bonus": new GameText("All_your_Exalted_Stamps_give_a_0.01x_higher_bonus_than_before"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(51, <JellyObstructionModel>{
            "position": 51,
            "name": new GameText("Smooth_Stone"),
            "bonus": new GameText("+{%_total_Golden_Food_bonus"),
            "bonusAmount": 200
        }),
        new JellyObstructionBase(52, <JellyObstructionModel>{
            "position": 52,
            "name": new GameText("Funky_Rock"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_6_get_+{_PTS"),
            "bonusAmount": 3
        }),
        new JellyObstructionBase(53, <JellyObstructionModel>{
            "position": 53,
            "name": new GameText("Quirky_Quartz"),
            "bonus": new GameText("All_Symbols_in_Sneaking_have_a_}x_higher_chance_of_being_successful"),
            "bonusAmount": 20
        }),
        new JellyObstructionBase(54, <JellyObstructionModel>{
            "position": 54,
            "name": new GameText("Janky_Jewel"),
            "bonus": new GameText("}x_multiplier_to_Research_EXP_gain"),
            "bonusAmount": 60
        }),
        new JellyObstructionBase(55, <JellyObstructionModel>{
            "position": 55,
            "name": new GameText("Jaguar_Shard"),
            "bonus": new GameText("+{%_Burger"),
            "bonusAmount": 5
        }),
        new JellyObstructionBase(56, <JellyObstructionModel>{
            "position": 56,
            "name": new GameText("Slick_Sphere"),
            "bonus": new GameText("+0.1%_Chance_for_Royal_Guardian_'Royal_Intervention'_effect_to_trigger"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(57, <JellyObstructionModel>{
            "position": 57,
            "name": new GameText("Barbed_Ball"),
            "bonus": new GameText("+{_Research_Point"),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(58, <JellyObstructionModel>{
            "position": 58,
            "name": new GameText("Jagged_Mineral"),
            "bonus": new GameText("Bubba_now_produces_}x_more_Meat_Slices"),
            "bonusAmount": 150
        }),
        new JellyObstructionBase(59, <JellyObstructionModel>{
            "position": 59,
            "name": new GameText("Conical_Crystal"),
            "bonus": new GameText("+{_Talent_PTS_specifically_for_the_Royal_Guardian_Masterclass"),
            "bonusAmount": 20
        }),
        new JellyObstructionBase(60, <JellyObstructionModel>{
            "position": 60,
            "name": new GameText("Soldier_Shiv"),
            "bonus": new GameText("Ribbons_that_are_Tier_20_or_above_now_give_a_+{%_higher_multiplier_to_meal_bonus!"),
            "bonusAmount": 5
        }),
        new JellyObstructionBase(61, <JellyObstructionModel>{
            "position": 61,
            "name": new GameText("Knightly_Rapier"),
            "bonus": new GameText("All_Royal_Guardian_Outposts_in_World_7_get_+{_PTS"),
            "bonusAmount": 3
        }),
        new JellyObstructionBase(62, <JellyObstructionModel>{
            "position": 62,
            "name": new GameText("Tribunal_Helmet"),
            "bonus": new GameText("}x_Class_EXP_gain"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(63, <JellyObstructionModel>{
            "position": 63,
            "name": new GameText("Sharpened_Axe"),
            "bonus": new GameText("+{_Max_LV_for_all_Divinity_Blessings"),
            "bonusAmount": 25
        }),
        new JellyObstructionBase(64, <JellyObstructionModel>{
            "position": 64,
            "name": new GameText("Hotforge_Mace"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(65, <JellyObstructionModel>{
            "position": 65,
            "name": new GameText("Lord_Shield"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(66, <JellyObstructionModel>{
            "position": 66,
            "name": new GameText("Molten_Shiv"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(67, <JellyObstructionModel>{
            "position": 67,
            "name": new GameText("Damascus_Axe"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(68, <JellyObstructionModel>{
            "position": 68,
            "name": new GameText("Coldsteel_Mace"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(69, <JellyObstructionModel>{
            "position": 69,
            "name": new GameText("Radiant_Shield"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(70, <JellyObstructionModel>{
            "position": 70,
            "name": new GameText("Eloquent_Rapier"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        }),
        new JellyObstructionBase(71, <JellyObstructionModel>{
            "position": 71,
            "name": new GameText("Centurion_Helmet"),
            "bonus": new GameText("Nothing_yet..."),
            "bonusAmount": 1
        })    
]
}
