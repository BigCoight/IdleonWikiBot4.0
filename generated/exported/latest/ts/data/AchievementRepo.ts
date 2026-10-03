import { AchievementModel } from '../model/achievementModel';
import { GameText } from '../model/gameText';

export class AchievementBase { constructor(public index: number, public data: AchievementModel) { } }



export const initAchievementRepo = () => {
    return [    
        new AchievementBase(0, <AchievementModel>{
            "name": new GameText("Learn_2_Forge"),
            "quantity": 1,
            "description": new GameText("Get_the_mining_certificate_from_Glumlee."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*10_gems_&*1hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 0
        }),
        new AchievementBase(1, <AchievementModel>{
            "name": new GameText("Another_Me!"),
            "quantity": 1,
            "description": new GameText("Create_a_2nd_character._Trust_me,_you_wanna_do_this_ASAP."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems"),
            "world": "Blunder Hills",
            "steamIndex": 14,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(2, <AchievementModel>{
            "name": new GameText("Sleepy_Gamer"),
            "quantity": 1,
            "description": new GameText("Claim_100+_hours_of_AFK_rewards."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*5_gems_&*1hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": 46,
            "arcadeBallBonus": undefined,
            "displayOrder": 1
        }),
        new AchievementBase(3, <AchievementModel>{
            "name": new GameText("Classy!"),
            "quantity": 1,
            "description": new GameText("Choose_one_of_the_3_starting_classes_from_Promotheus."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*18_gems_&*2hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": 45,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(4, <AchievementModel>{
            "name": new GameText("Hitting_the_Mark"),
            "quantity": 1,
            "description": new GameText("Chop_15_yellow_sections_in_a_row_during_the_Choppin'_Minigame."),
            "rewards": new GameText("{5%_Chopping_EXP_for_&all_character"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(5, <AchievementModel>{
            "name": new GameText("Learn_2_Entertain"),
            "quantity": 1,
            "description": new GameText("Get_the_golden_jam_from_the_Picnic_Stowaway."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems_&*2hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": 43,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(6, <AchievementModel>{
            "name": new GameText("5_'hunned_Copper"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_500_Copper_Ore_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 6
        }),
        new AchievementBase(7, <AchievementModel>{
            "name": new GameText("Rookie_Player"),
            "quantity": 1,
            "description": new GameText("Reach_level_20_on_any_character."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems"),
            "world": "Blunder Hills",
            "steamIndex": 3,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(8, <AchievementModel>{
            "name": new GameText("1.5_Ki'log'grams"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_1500_Oak_Logs_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(9, <AchievementModel>{
            "name": new GameText("Small_Savings"),
            "quantity": 1,
            "description": new GameText("Save_up_10000_coins."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems"),
            "world": "Blunder Hills",
            "steamIndex": 9,
            "arcadeBallBonus": undefined,
            "displayOrder": 10
        }),
        new AchievementBase(10, <AchievementModel>{
            "name": new GameText("Copper_Quipment"),
            "quantity": 1,
            "description": new GameText("Equip_the_Copper_Helmet_and_Copper_Platebody"),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 11
        }),
        new AchievementBase(11, <AchievementModel>{
            "name": new GameText("The_Sculpture_Within"),
            "quantity": 1,
            "description": new GameText("Buy_the_Sculpting_Tools_from_the_Blunder_Hills_town_shop"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*10_gems"),
            "world": "Blunder Hills",
            "steamIndex": 0,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(12, <AchievementModel>{
            "name": new GameText("Card_Collector"),
            "quantity": 1,
            "description": new GameText("Collect_10_unique_cards._They_drop_randomly_from_monsters!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems_"),
            "world": "Blunder Hills",
            "steamIndex": 20,
            "arcadeBallBonus": undefined,
            "displayOrder": 13
        }),
        new AchievementBase(13, <AchievementModel>{
            "name": new GameText("Do_What_You're_Told"),
            "quantity": 1,
            "description": new GameText("Complete_25_unique_quests._Unique_here_means_different,_not_interesting_btw_lol"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems"),
            "world": "Blunder Hills",
            "steamIndex": 17,
            "arcadeBallBonus": undefined,
            "displayOrder": 14
        }),
        new AchievementBase(14, <AchievementModel>{
            "name": new GameText("Learn_2_Translate"),
            "quantity": 1,
            "description": new GameText("Get_the_scouting_report_from_Stiltzcho,_the_friendly_jungle_leaf"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*20_gems_&*2_'2hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 44,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(15, <AchievementModel>{
            "name": new GameText("Wode_Together"),
            "quantity": 250,
            "description": new GameText("Defeat_250_Wode_Boards_with_at_least_1_other_party_member"),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 16
        }),
        new AchievementBase(16, <AchievementModel>{
            "name": new GameText("2_Tons_of_Iron"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_2,000_Iron_Ore_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 17
        }),
        new AchievementBase(17, <AchievementModel>{
            "name": new GameText("Giga_Decimation"),
            "quantity": 1,
            "description": new GameText("Defeat_all_Giga_Frogs_before_any_respawn."),
            "rewards": new GameText("*Encroaching_Forest_BG_&for_Title_Screen"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 20
        }),
        new AchievementBase(18, <AchievementModel>{
            "name": new GameText("Shut_it_Poochy"),
            "quantity": 1,
            "description": new GameText("Defeat_Amarok,_the_stone_golem_wolf_of_the_Encroaching_Forest."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 21
        }),
        new AchievementBase(19, <AchievementModel>{
            "name": new GameText("Average_Player"),
            "quantity": 1,
            "description": new GameText("Reach_level_40_on_any_character"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*12_gems"),
            "world": "Blunder Hills",
            "steamIndex": 4,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(20, <AchievementModel>{
            "name": new GameText("Slimeicidal_Endeavor"),
            "quantity": 1,
            "description": new GameText("Defeat_25,000_slimes_in_total._This_counts_kills_from_all_your_characters!"),
            "rewards": new GameText("*Jungle_Background_&for_Title_Screen"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(21, <AchievementModel>{
            "name": new GameText("Right_to_Bear_Iron"),
            "quantity": 1,
            "description": new GameText("Equip_an_Iron_Helmet,_Iron_Chestplate,_Iron_Pants,_and_one_Iron_Tool."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(22, <AchievementModel>{
            "name": new GameText("5-6_Pick_up_Sticks"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_20,000_Sticks_in_your_Storage_Chest."),
            "rewards": new GameText("*Tree_Interior_BG_&for_Title_Screen"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(23, <AchievementModel>{
            "name": new GameText("20_Bundles_of_Jungle"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_20,000_Forest_Fibers_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(24, <AchievementModel>{
            "name": new GameText("Colosseum_Contender"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_25,000_or_more_in_the_Dewdrop_Colosseum."),
            "rewards": new GameText("*RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(25, <AchievementModel>{
            "name": new GameText("Crystal_Beatdown"),
            "quantity": 1,
            "description": new GameText("Defeat_a_Crystal_monster,_who_have_a_1_in_2000_chance_of_spawning_when_a_monster_dies."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*8_gems_&*2_'1hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 33,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(26, <AchievementModel>{
            "name": new GameText("Ten_Trips_of_Gold"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_30,000_Gold_Ore_in_your_Storage_Chest."),
            "rewards": new GameText("*Mining_Cave_Background_&for_Title_Screen"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(27, <AchievementModel>{
            "name": new GameText("Minecart_Maniac"),
            "quantity": 1,
            "description": new GameText("Slam_on_a_yellow_ore_vein_in_the_Mining_Minigame,_which_gives_3_points!"),
            "rewards": new GameText("{5%_Mining_EXP_Bonus_&for_all_characters"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 30
        }),
        new AchievementBase(28, <AchievementModel>{
            "name": new GameText("Spike_Minigame_Master"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_13_in_the_spike_minigame._Remember_to_say_'If_u_love_me_let_me_go'"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*20_gems_&*4hr_Time_Candy"),
            "world": "Blunder Hills",
            "steamIndex": 27,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(29, <AchievementModel>{
            "name": new GameText("Anvil_Expansion"),
            "quantity": 1,
            "description": new GameText("Craft_the_anvil_expander,_and_unlock_a_new_tab_of_item_recipes!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*10_gems"),
            "world": "Blunder Hills",
            "steamIndex": 23,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(30, <AchievementModel>{
            "name": new GameText("Steppin'_on_the_Rats"),
            "quantity": 500,
            "description": new GameText("Defeat_500_Rats_with_at_least_1_other_party_member"),
            "rewards": new GameText("*Sewers_BG"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 33
        }),
        new AchievementBase(31, <AchievementModel>{
            "name": new GameText("Tree_Top_Dropout"),
            "quantity": 1,
            "description": new GameText("Reach_the_top_of_the_Giant_Tree_in_Blunder_Hills"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems"),
            "world": "Blunder Hills",
            "steamIndex": 28,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(32, <AchievementModel>{
            "name": new GameText("Naked_and_Unafraid"),
            "quantity": 1,
            "description": new GameText("Enter_the_Sewers_with_no_equipment_or_weapon,_and_defeat_a_sewer_poop._Don't_want_to_get_your_stuff_dirty!"),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 35
        }),
        new AchievementBase(33, <AchievementModel>{
            "name": new GameText("House_Flipper"),
            "quantity": 1,
            "description": new GameText("Defeat_Baba_Yaga_in_under_25_seconds_after_they_spawn_in_the_Birch_Enclave"),
            "rewards": new GameText("RNG_Item_unlock"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(34, <AchievementModel>{
            "name": new GameText("Platinum_200G"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_200,000_Platinum_Ore_in_your_Storage_Chest."),
            "rewards": new GameText("*W1_Boss_Key_EZ-Access"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(35, <AchievementModel>{
            "name": new GameText("Guild_Member"),
            "quantity": 1,
            "description": new GameText("Claim_500_GP_for_your_guild."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*14_gems"),
            "world": "Blunder Hills",
            "steamIndex": 12,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(36, <AchievementModel>{
            "name": new GameText("Boss_Buster"),
            "quantity": 1,
            "description": new GameText("Defeat_both_minibosses_in_Blunder_Hills"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems"),
            "world": "Blunder Hills",
            "steamIndex": 25,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(37, <AchievementModel>{
            "name": new GameText("Nutty_Crafter"),
            "quantity": 42,
            "description": new GameText("Craft_42_golden_peanuts,_whatever_those_might_be!"),
            "rewards": new GameText("{5%_Gold_Food_Bonus_&for_all_characters"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(38, <AchievementModel>{
            "name": new GameText("Minecart_Master"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_103+_in_the_Mining_Minigame,_beating_the_developers_highscore!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*2_'4hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 29,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(39, <AchievementModel>{
            "name": new GameText("Choppin'_to_the_Beat"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_141+_in_the_Choppin'_Minigame,_beating_the_developers_highscore!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*4hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": 30,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(40, <AchievementModel>{
            "name": new GameText("Decked_Out_in_Gold"),
            "quantity": 1,
            "description": new GameText("Equip_Golden_Helmet,_Chestplate,_Pants,_Shoes,_two_Golden_tools,_and_the_Defenders_Dignity_ring."),
            "rewards": new GameText("*{3%_Arcade_balls/hr"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": 3,
            "displayOrder": 46
        }),
        new AchievementBase(41, <AchievementModel>{
            "name": new GameText("Nice_Fur_Suit"),
            "quantity": 1,
            "description": new GameText("Equip_all_4_pieces_of_Amarok_armor."),
            "rewards": new GameText("*Forest_Villa_Teleport"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(42, <AchievementModel>{
            "name": new GameText("Half_a_Mill-log"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_500,000_Veiny_Logs_in_your_Storage_Chest."),
            "rewards": new GameText("*W1_Colosseum_EZ-Access_&*W1_Shops_EZ-Access"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(43, <AchievementModel>{
            "name": new GameText("Bad_Doggy!"),
            "quantity": 1,
            "description": new GameText("Defeat_Chaotic_Amarok."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*2_'2hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 36,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(44, <AchievementModel>{
            "name": new GameText("Two-Time_Savior"),
            "quantity": 2,
            "description": new GameText("Equip_the_Blunder_Hero_Trophy,_while_also_having_another_in_your_inventory."),
            "rewards": new GameText("{5%_Faster_Respawn_for_&all_Blunder_Hills_mobs"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 51
        }),
        new AchievementBase(45, <AchievementModel>{
            "name": new GameText("Million_Null_'n_Void"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_1,000,000_Void_Ore_in_your_Storage_Chest."),
            "rewards": new GameText("*Deep_Mining_Teleport"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 52
        }),
        new AchievementBase(46, <AchievementModel>{
            "name": new GameText("Lucky_7s"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Punch_a_monster,_win_the_Jackpot!_Well,_hypothetically..."),
            "rewards": new GameText("*{1%_Arcade_balls/hr_&*15_Gems_&*7_'1hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 54
        }),
        new AchievementBase(47, <AchievementModel>{
            "name": new GameText("What_a_View!"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Climb_the_2nd_tallest_tree_in_all_of_Blunder_Hills,_and_say_'Great_view,_1_star'"),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 55
        }),
        new AchievementBase(48, <AchievementModel>{
            "name": new GameText("Cavernous_Nook"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Find_the_SECRET_mining_area!"),
            "rewards": new GameText("*Nothing!"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(49, <AchievementModel>{
            "name": new GameText("Seriousleaf-ast!"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Score_a_point_in_the_Choppin'_Minigame_while_the_leaf_is_zooming_at_hyperspeed"),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 57
        }),
        new AchievementBase(50, <AchievementModel>{
            "name": new GameText("Peanut_Pioneer"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Talk_to_the_jungle_bush,_join_the_club..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*2_'2hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 39,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(51, <AchievementModel>{
            "name": new GameText("Meel_Time!"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Shake_it!_To_the_left,_to_the_left!_Oh_yea!!!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems"),
            "world": "Blunder Hills",
            "steamIndex": 40,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(52, <AchievementModel>{
            "name": new GameText("Pro_Gamer_Move"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Keep_the_oil._Precious,_precious_oil..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*10_gems_&*1hr_time_candy"),
            "world": "Blunder Hills",
            "steamIndex": 38,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(53, <AchievementModel>{
            "name": new GameText("Meet_the_Dev"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_I_heard_he's_12_feet_tall_and_can_spawn_bosses_just_by_talking..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*40_gems_&*4_'2hr_time_candy'"),
            "world": "Blunder Hills",
            "steamIndex": 41,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(54, <AchievementModel>{
            "name": new GameText("Heyo!"),
            "quantity": 1,
            "description": new GameText("Say_'Hi'_to_250_different_people_without_closing_the_game."),
            "rewards": new GameText("*5_'Tab_1'_Talent_Pts_&*{1%_Arcade_balls/hr"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 7
        }),
        new AchievementBase(55, <AchievementModel>{
            "name": new GameText("Anothervil_Expansion"),
            "quantity": 1,
            "description": new GameText("Craft_the_Anvil_III_expander._More_things_to_craft,_hooray!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems"),
            "world": "Blunder Hills",
            "steamIndex": 24,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(56, <AchievementModel>{
            "name": new GameText("Based_Roots"),
            "quantity": 20,
            "description": new GameText("Reach_The_Roots,_which_is_the_map_below_the_Sticks_monsters_in_the_Giant_Tree"),
            "rewards": new GameText("*Acorn_Hat_Recipe"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(57, <AchievementModel>{
            "name": new GameText("Dungeon_Pinch"),
            "quantity": 1,
            "description": new GameText("Deal_100_or_more_damage_in_a_single_hit_in_any_party_dungeon."),
            "rewards": new GameText("*{1%_Class_EXP_bonus_&for_all_characters"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 18
        }),
        new AchievementBase(58, <AchievementModel>{
            "name": new GameText("Big_Frog_Angry"),
            "quantity": 1,
            "description": new GameText("Defeat_Grandfrogger_on_his_1st_Difficulty."),
            "rewards": new GameText("*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(59, <AchievementModel>{
            "name": new GameText("Big_Frog_Furious"),
            "quantity": 1,
            "description": new GameText("Defeat_Grandfrogger_on_his_2nd_Difficulty."),
            "rewards": new GameText("*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(60, <AchievementModel>{
            "name": new GameText("Big_Frog_Big_Sad"),
            "quantity": 1,
            "description": new GameText("Defeat_Grandfrogger_on_his_3rd_Difficulty."),
            "rewards": new GameText("*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(61, <AchievementModel>{
            "name": new GameText("2_minute_meal"),
            "quantity": 1,
            "description": new GameText("Spawn_Grandfrogger_within_2_minutes_of_entering_the_dungeon."),
            "rewards": new GameText("*{3%_Class_EXP_bonus_&for_all_characters"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(62, <AchievementModel>{
            "name": new GameText("Big_Frog_Big_Mad"),
            "quantity": 1,
            "description": new GameText("Defeat_Grandfrogger_on_his_4th_Difficulty,_and_avoid_becoming_one_with_the_soup..."),
            "rewards": new GameText("*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(63, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(64, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(65, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(66, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(67, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(68, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(69, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Blunder Hills",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        }),
        new AchievementBase(70, <AchievementModel>{
            "name": new GameText("Down_by_the_Desert"),
            "quantity": 1,
            "description": new GameText("Reach_world_2!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*18_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 1,
            "arcadeBallBonus": undefined,
            "displayOrder": 70
        }),
        new AchievementBase(71, <AchievementModel>{
            "name": new GameText("Elite_Player"),
            "quantity": 1,
            "description": new GameText("Reach_level_60_on_any_character"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*16_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 5,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(72, <AchievementModel>{
            "name": new GameText("Retirement_Fund"),
            "quantity": 1,
            "description": new GameText("Save_up_1,000,000_coins,_also_known_as_1_Platinum_coin!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 10,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(73, <AchievementModel>{
            "name": new GameText("More_and_More_Me!"),
            "quantity": 1,
            "description": new GameText("Create_your_4th_character,_who_will_never_appreciate_the_struggle_your_first_3_characters_had."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*16_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 15,
            "arcadeBallBonus": undefined,
            "displayOrder": 1
        }),
        new AchievementBase(74, <AchievementModel>{
            "name": new GameText("Golden_Fly"),
            "quantity": 1,
            "description": new GameText("Pass_through_the_small_golden_hoop_in_the_Catching_Minigame._It's_worth_3_points!"),
            "rewards": new GameText("*{5%_Catching_&Efficiency"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(75, <AchievementModel>{
            "name": new GameText("Hammer_Bub"),
            "quantity": 1,
            "description": new GameText("Level_up_the_'Hammer_Hammer'_Alchemy_bubble_to_Lv._10"),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(76, <AchievementModel>{
            "name": new GameText("Wassup_Yo!"),
            "quantity": 1,
            "description": new GameText("Say_'Hi'_to_100_unique_people_without_closing_the_game_or_changing_Servers."),
            "rewards": new GameText("*2_'Tab_2'_Talent_Pts_&*{2%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 6
        }),
        new AchievementBase(77, <AchievementModel>{
            "name": new GameText("Gold_School"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_1500_Goldfish_in_your_Storage_Chest."),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 7
        }),
        new AchievementBase(78, <AchievementModel>{
            "name": new GameText("Buzz_Buzz"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_2500_Flies_in_your_Storage_Chest."),
            "rewards": new GameText("*3_'Tab_2'_Talent_Pts"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(79, <AchievementModel>{
            "name": new GameText("Careful,_it's_Sharp!"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_15_Glass_Shards_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(80, <AchievementModel>{
            "name": new GameText("Hybernation"),
            "quantity": 1,
            "description": new GameText("Leave_one_of_your_players_AFK_for_an_entire_week,_which_is_168_hours!_Anything_more_counts_too!"),
            "rewards": new GameText("*{3%_Arcade_balls/hr_&*Good_nights_sleep"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 3,
            "displayOrder": 10
        }),
        new AchievementBase(81, <AchievementModel>{
            "name": new GameText("Vial_Noob"),
            "quantity": 1,
            "description": new GameText("Get_3_vials_to_Lv._4,_which_are_the_green_ones"),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 11
        }),
        new AchievementBase(82, <AchievementModel>{
            "name": new GameText("Specializational!"),
            "quantity": 2,
            "description": new GameText("Choose_a_subclass_for_two_of_your_characters."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(83, <AchievementModel>{
            "name": new GameText("Obols_Oh_Boy!"),
            "quantity": 1,
            "description": new GameText("Have_10_Silver_Obols_equipped_at_once._The_Family_tab_counts_here!"),
            "rewards": new GameText("{2%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 13
        }),
        new AchievementBase(84, <AchievementModel>{
            "name": new GameText("Well_Learned"),
            "quantity": 1,
            "description": new GameText("Get_a_lv_92_or_higher_Star_Book_from_Alchemy!_The_1st_one,_specifically."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 14
        }),
        new AchievementBase(85, <AchievementModel>{
            "name": new GameText("B-o-B_to_Help"),
            "quantity": 1,
            "description": new GameText("Complete_75_unique_quests_on_a_single_character._I'm_not_sure_what_B-o-B_stands_for_either..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*16_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 18,
            "arcadeBallBonus": undefined,
            "displayOrder": 17
        }),
        new AchievementBase(86, <AchievementModel>{
            "name": new GameText("Card_Enthusiast"),
            "quantity": 1,
            "description": new GameText("Collect_30_unique_cards._If_u_wanna_trade,_I_got_some_spare_Amarok_cards!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*16_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 21,
            "arcadeBallBonus": undefined,
            "displayOrder": 18
        }),
        new AchievementBase(87, <AchievementModel>{
            "name": new GameText("Efaunt_Trumped"),
            "quantity": 1,
            "description": new GameText("Defeat_Efaunt,_the_Mummified_Elephant_God._He_will_remember_you_doing_this."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(88, <AchievementModel>{
            "name": new GameText("Fishing_Finesse"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_67+_in_the_Fishing_Minigame,_beating_the_developers_highscore!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*2_'4hr_time_candy'"),
            "world": "Yum-Yum Desert",
            "steamIndex": 31,
            "arcadeBallBonus": undefined,
            "displayOrder": 20
        }),
        new AchievementBase(89, <AchievementModel>{
            "name": new GameText("Catching_Coronation"),
            "quantity": 1,
            "description": new GameText("Get_a_score_of_128+_in_the_Catching_Minigame,_beating_the_developers_highscore!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*4hr_time_candy"),
            "world": "Yum-Yum Desert",
            "steamIndex": 32,
            "arcadeBallBonus": undefined,
            "displayOrder": 21
        }),
        new AchievementBase(90, <AchievementModel>{
            "name": new GameText("Crystal_Superslam"),
            "quantity": 1,
            "description": new GameText("Defeat_100_Crystal_Mobs._This_could_go_a_couple_rounds..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*20_gems_&*2_'2hr_time_candy'"),
            "world": "Yum-Yum Desert",
            "steamIndex": 34,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(91, <AchievementModel>{
            "name": new GameText("Slumbering_Gamer"),
            "quantity": 1,
            "description": new GameText("Claim_2000+_hours_of_AFK_progress_across_all_characters._So_lazy!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*12_gems_&*'12hr_time_candy'"),
            "world": "Yum-Yum Desert",
            "steamIndex": 47,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(92, <AchievementModel>{
            "name": new GameText("My_First_Trophy!"),
            "quantity": 1,
            "description": new GameText("Equip_any_trophy,_other_than_the_limited_edition_ones_which_don't_count_lol."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*'4hr_time_candy'"),
            "world": "Yum-Yum Desert",
            "steamIndex": 51,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(93, <AchievementModel>{
            "name": new GameText("A_Fish_Too_Far"),
            "quantity": 1000,
            "description": new GameText("Catch_a_total_of_1000_fish_across_all_Fishing_Minigame_plays."),
            "rewards": new GameText("*Beach_Background_&for_Title_Screen"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(94, <AchievementModel>{
            "name": new GameText("Rat-a-tat-tat"),
            "quantity": 1,
            "description": new GameText("Level_up_the_'FMJ'_Alchemy_bubble_to_Lv._30"),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(95, <AchievementModel>{
            "name": new GameText("Pillars_of_Sand"),
            "quantity": 1,
            "description": new GameText("Defeat_250,000_Sandy_Pots_combined_across_all_characters._Forget_the_Pillars_of_Salt_though."),
            "rewards": new GameText("*Desert_Oasis_BG_&for_Title_Screen"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(96, <AchievementModel>{
            "name": new GameText("Vial_Connoisseur"),
            "quantity": 1,
            "description": new GameText("Get_6_vials_to_Lv._7,_which_are_the_pink_ones"),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(97, <AchievementModel>{
            "name": new GameText("Coarse_Cards"),
            "quantity": 1,
            "description": new GameText("Level_up_cards_for_Mafioso,_Sandcastle,_Pincermin,_and_Mashed_Potato,_all_up_to_1_star."),
            "rewards": new GameText("*Coarse_Mountains_BG_&for_Title_Screen"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(98, <AchievementModel>{
            "name": new GameText("Trial_by_Time"),
            "quantity": 1,
            "description": new GameText("Run_from_Town_to_Efaunt's_Tomb_in_under_2_minutes._No_teleporting_using_the_World_Map."),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 30
        }),
        new AchievementBase(99, <AchievementModel>{
            "name": new GameText("Golden_Obolden!"),
            "quantity": 1,
            "description": new GameText("Have_15_Golden_Obols_equipped_at_once._The_Family_tab_counts_here!"),
            "rewards": new GameText("{20%_Obol_Fragments_&gained_when_trashing_&obols"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(100, <AchievementModel>{
            "name": new GameText("Monocle_No_More"),
            "quantity": 1,
            "description": new GameText("Defeat_160_Sand_Giants_within_10_minutes_of_entering_the_map._Auto_must_be_off."),
            "rewards": new GameText("*Twilight_Desert_BG_&for_Title_Screen"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(101, <AchievementModel>{
            "name": new GameText("Jellyfish_Jelly"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_6000_Jellyfish_in_your_Storage_Chest._I_heard_their_Jelly_goes_good_with_burgers_btw."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 33
        }),
        new AchievementBase(102, <AchievementModel>{
            "name": new GameText("Super_Cereal"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_50,000_Sentient_Cereal_in_your_Storage_Chest."),
            "rewards": new GameText("*W2_Colosseum_EZ-Access_&*W2_Shops_EZ-Access"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(103, <AchievementModel>{
            "name": new GameText("Sweet_Victory"),
            "quantity": 1,
            "description": new GameText("Get_a_Score_of_200,000_or_more_in_the_Sandstone_Colosseum"),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 35
        }),
        new AchievementBase(104, <AchievementModel>{
            "name": new GameText("Ink_Blot"),
            "quantity": 101,
            "description": new GameText("Use_101_silver_pens_in_the_Post_Office"),
            "rewards": new GameText("20%_chance_to_keep_&silver_pens_after_&using_one"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(105, <AchievementModel>{
            "name": new GameText("Demon_Demolisher"),
            "quantity": 1,
            "description": new GameText("Defeat_the_big_hourglass_and_the_toilet_paper_guy!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems"),
            "world": "Yum-Yum Desert",
            "steamIndex": 26,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(106, <AchievementModel>{
            "name": new GameText("Dumbo_Destroyer"),
            "quantity": 1,
            "description": new GameText("Defeat_Chaotic_Efaunt._Look_out_for_the_kick,_kapow!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*35_gems_&*2_'2hr_time_candy'"),
            "world": "Yum-Yum Desert",
            "steamIndex": 37,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(107, <AchievementModel>{
            "name": new GameText("Threadin'_the_Needle"),
            "quantity": 1,
            "description": new GameText("Pass_through_the_teenie_tiny_Lava_hoop_in_the_Catching_Minigame._It_only_appears_if_you_go_through_25_hoops_in_a_row!"),
            "rewards": new GameText("{5%_catching_EXP_for_&all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(108, <AchievementModel>{
            "name": new GameText("S-M-R-T"),
            "quantity": 1,
            "description": new GameText("Level_up_the_'Smarty_Boi'_Alchemy_bubble_to_Lv._50"),
            "rewards": new GameText("-10%_Bubble_upgrading_&costs"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(109, <AchievementModel>{
            "name": new GameText("Two_Desserts!"),
            "quantity": 2,
            "description": new GameText("Have_the_YumYum_Sheriff_trophy_equipped,_while_also_having_another_in_your_inventory."),
            "rewards": new GameText("{5%_faster_respawn_for_&YumYum_Desert_Monsters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(110, <AchievementModel>{
            "name": new GameText("Nuget_Nightmare"),
            "quantity": 1,
            "description": new GameText("Kill_Crabbycakes_manually,_without_Auto_on,_until_one_drops_a_Nuget_Cake._Good_luck..."),
            "rewards": new GameText("*Nuget_Cake_Hat_Recipe"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(111, <AchievementModel>{
            "name": new GameText("Bigtime_Bloacher"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_100,000_Bloaches_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 46
        }),
        new AchievementBase(112, <AchievementModel>{
            "name": new GameText("Vial_Junkee"),
            "quantity": 1,
            "description": new GameText("Get_10_vials_to_Lv._9,_which_are_the_hyperlight_Orange_ones._Stop_focusing_so_much_on_vials,_it's_not_healthy!"),
            "rewards": new GameText("{20%_Sigil_Charging_&Speed"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(113, <AchievementModel>{
            "name": new GameText("Fruit_Salad"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_1,000,000_Fruit_Flies_in_your_Storage_Chest."),
            "rewards": new GameText("{5%_catching_speed_&for_all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(114, <AchievementModel>{
            "name": new GameText("Your_Skin,_My_Skin"),
            "quantity": 1,
            "description": new GameText("Wear_the_Efaunt_helmet,_Ribcage,_Hipillium,_and_Ankles._Also_have_1_Efaunt_Obol_equipped."),
            "rewards": new GameText("*Djonnuttown_Teleport"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(115, <AchievementModel>{
            "name": new GameText("WAAAAAAAHH!"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Complete_all_available_Treasure_Hunts!_You_can_find_them_on_Youtube,_just_search_for_it!"),
            "rewards": new GameText("*{3%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 3,
            "displayOrder": 51
        }),
        new AchievementBase(116, <AchievementModel>{
            "name": new GameText("Bobjoepicklejar"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Pickles_belong_in_containers,_after_all!"),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 52
        }),
        new AchievementBase(117, <AchievementModel>{
            "name": new GameText("Fish_Aint_Biting"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_I'm_tellin'_ya,_the_fish_ain't_bitin'_today_gosh_darn_it!"),
            "rewards": new GameText("{5%_Fishing_Exp_for_&all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(118, <AchievementModel>{
            "name": new GameText("Skill_Master"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Goldric's_bag_of_peanuts_may_be_nearly_empty,_but_even_just_one_peanut_is_enough_for_some..."),
            "rewards": new GameText("*W2_Boss_Key_EZ-Access"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 54
        }),
        new AchievementBase(119, <AchievementModel>{
            "name": new GameText("Tomb_Raider"),
            "quantity": 1,
            "description": new GameText("Defeat_Snakenhotep_on_his_1st_Difficulty."),
            "rewards": new GameText("*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(120, <AchievementModel>{
            "name": new GameText("Tomb_Defiler"),
            "quantity": 1,
            "description": new GameText("Defeat_Snakenhotep_on_his_2nd_Difficulty."),
            "rewards": new GameText("*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(121, <AchievementModel>{
            "name": new GameText("Tomb_Completionist"),
            "quantity": 1,
            "description": new GameText("Defeat_Snakenhotep_on_his_3rd_Difficulty."),
            "rewards": new GameText("*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(122, <AchievementModel>{
            "name": new GameText("Wazzzzam!"),
            "quantity": 125,
            "description": new GameText("Wazam_125_rooms_in_Snakenhotep's_Dungeon_by_performing_exceptionally_well_in_a_room."),
            "rewards": new GameText("*{6%_Multikill_bonus_&for_all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(123, <AchievementModel>{
            "name": new GameText("Just_Passing_By"),
            "quantity": 30,
            "description": new GameText("Pass_30_rooms_in_Snakenhotep's_Dungeon_by_doing_the_thingy_the_room_says_to_do."),
            "rewards": new GameText("*{2%_Multikill_bonus_&for_all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 16
        }),
        new AchievementBase(124, <AchievementModel>{
            "name": new GameText("Dungeon_Slap"),
            "quantity": 1,
            "description": new GameText("Deal_1000_or_more_damage_in_a_single_hit_within_any_Dungeon."),
            "rewards": new GameText("*{2%_Class_EXP_bonus_&for_all_characters"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(125, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 55
        }),
        new AchievementBase(126, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(127, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 57
        }),
        new AchievementBase(128, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(129, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(130, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(131, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(132, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(133, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(134, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(135, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(136, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(137, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(138, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(139, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Yum-Yum Desert",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        }),
        new AchievementBase(140, <AchievementModel>{
            "name": new GameText("Snowy_Wonderland"),
            "quantity": 1,
            "description": new GameText("Reach_World_3,_the_coolest_world_in_the_game!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 2,
            "arcadeBallBonus": 1,
            "displayOrder": 70
        }),
        new AchievementBase(141, <AchievementModel>{
            "name": new GameText("Veteran_Gamer"),
            "quantity": 1,
            "description": new GameText("Reach_level_80_on_any_character._I'm_glad_you're_enjoying_the_game,_hope_you_get_to_Lv._100!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*20_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 6,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(142, <AchievementModel>{
            "name": new GameText("A_Family_of_Me!"),
            "quantity": 1,
            "description": new GameText("Create_your_8th_character,_who_will_never_get_the_love_you_gave_to_your_earlier_characters_when_making_new_ones_was_still_special."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*20_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 16,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(143, <AchievementModel>{
            "name": new GameText("Croakin'_Froge"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_250_Doge_-I_mean_froge-_critters_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(144, <AchievementModel>{
            "name": new GameText("Sad_Souls"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_1,000_Forest_Souls_in_your_Storage_Chest."),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 1
        }),
        new AchievementBase(145, <AchievementModel>{
            "name": new GameText("Checkout_Takeout"),
            "quantity": 1000,
            "description": new GameText("Checkout_a_total_of_1000_talent_books_from_the_Talent_Book_Library"),
            "rewards": new GameText("*{5_Book_Max_LV_&*{30%_Library_charge_&rate"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(146, <AchievementModel>{
            "name": new GameText("Yawning_Cogs"),
            "quantity": 1,
            "description": new GameText("Have_4_unclaimed_Yellow_Cogs_during_any_single_moment_in_time,_apart_from_March_16,_2022_at_3.07pm"),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 6
        }),
        new AchievementBase(147, <AchievementModel>{
            "name": new GameText("Blunder_Skull"),
            "quantity": 1,
            "description": new GameText("Get_a_Copper_Skull_or_higher_on_every_Blunder_Hills_monster_in_the_Deathnote."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 7
        }),
        new AchievementBase(148, <AchievementModel>{
            "name": new GameText("Too_Cute_To_Live"),
            "quantity": 1,
            "description": new GameText("You're_gonna_kill_all_them_lil'_poofs?_You_monster..._well,_at_least_make_it_quick,_like_20s_or_less_after_entering_the_map."),
            "rewards": new GameText("*{5%_Total_Multikill_&on_all_monsters"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(149, <AchievementModel>{
            "name": new GameText("Big_Mobs_Eek"),
            "quantity": 5,
            "description": new GameText("Defeat_5_Giant_Monsters._Giants_only_spawn_IF_you_equip_the_Titan_Tachion_prayer,_unlocked_by_beating_wave_10_of_Waka_Tower_Defence_(world_2)"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems_&*2_'2hr_time_candy'"),
            "world": "Frostbite Tundra",
            "steamIndex": 52,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(150, <AchievementModel>{
            "name": new GameText("Powdered_Neutronium"),
            "quantity": 1,
            "description": new GameText("Rank_up_the_Explosive_Combustion_refinery_chamber_to_Rank_2."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*15_gems_&*3_'2hr_time_candy'"),
            "world": "Frostbite Tundra",
            "steamIndex": 53,
            "arcadeBallBonus": undefined,
            "displayOrder": 10
        }),
        new AchievementBase(151, <AchievementModel>{
            "name": new GameText("Soulslike"),
            "quantity": 1,
            "description": new GameText("Have_4_Prayers_in_your_Prayer_Rock_thingy._You_get_Prayers_by_placing_these_wizard_dudes_into_towers_and_stuff_and_kickin'_butt!"),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 11
        }),
        new AchievementBase(152, <AchievementModel>{
            "name": new GameText("Good_Times_Roll"),
            "quantity": 1,
            "description": new GameText("Beat_wave_50_in_Glublin_Gorefest_using_ONLY_Boulder_Roller_wizards._No_freeze,_no_confetti,_just_boulder."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(153, <AchievementModel>{
            "name": new GameText("Cog_in_the_System"),
            "quantity": 1,
            "description": new GameText("Have_20_Grey_Cogs_placed_on_the_board_at_once._Not_sure_why_this_is_an_achievement,_cogs_are_boring."),
            "rewards": new GameText("*{5%_Build_Speed_&in_Construction"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 13
        }),
        new AchievementBase(154, <AchievementModel>{
            "name": new GameText("I_Create..."),
            "quantity": 1,
            "description": new GameText("Upgrade_buildings_in_construction_a_total_of_50_times._Any_buildings,_utilities,_wizards,_shrines,_they_all_count!"),
            "rewards": new GameText("*{1%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": 1,
            "displayOrder": 14
        }),
        new AchievementBase(155, <AchievementModel>{
            "name": new GameText("I_Sawed..."),
            "quantity": 1,
            "description": new GameText("Upgrade_buildings_in_construction_a_total_of_250_times."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 16
        }),
        new AchievementBase(156, <AchievementModel>{
            "name": new GameText("Hairy_Ice_Comb"),
            "quantity": 3000,
            "description": new GameText("Manually_loot_1000_floof_poofs,_then_1000_melty_cubes,_then_1000_moustache_combs._So_3000_in_total!"),
            "rewards": new GameText("*Frosty_Peaks_BG_&for_Title_Screen"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 17
        }),
        new AchievementBase(157, <AchievementModel>{
            "name": new GameText("Giant_Slayer"),
            "quantity": 25,
            "description": new GameText("Defeat_5_Giant_Mobs_of_each_type;_Bloque,_Mamooth,_Snowman,_Penguin,_then_Thermister,_IN_THAT_ORDER._So_25_in_total!."),
            "rewards": new GameText("*Tundra_Outback_BG_&for_Title_Screen"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 18
        }),
        new AchievementBase(158, <AchievementModel>{
            "name": new GameText("Saharan_Skull"),
            "quantity": 1,
            "description": new GameText("Get_a_Golden_Skull_or_higher_on_every_YumYum_Desert_monster_in_the_Deathnote."),
            "rewards": new GameText("*{1%_Printer_Sample_&Rate"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(159, <AchievementModel>{
            "name": new GameText("Fat_Souls"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_10,000_Dune_Souls_in_your_Storage_Chest."),
            "rewards": new GameText("*Start_with_{15_&more_points_in_Worship_&Tower_Defence"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 20
        }),
        new AchievementBase(160, <AchievementModel>{
            "name": new GameText("Borrowed_Pens"),
            "quantity": 1,
            "description": new GameText("Remember_all_those_pens_you_lent_out_in_school_and_never_got_back?_You've_got_13_seconds_to_vent_your_anger_on_every_penguin_mob!"),
            "rewards": new GameText("*{3%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": 3,
            "displayOrder": 21
        }),
        new AchievementBase(161, <AchievementModel>{
            "name": new GameText("Large_Fortune"),
            "quantity": 1,
            "description": new GameText("Save_up_100,000,000_coins._But_remember,_as_far_as_the_idleon_government_knows,_none_of_those_coins_came_from_a_taxable_income_wink_wink."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 11,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(162, <AchievementModel>{
            "name": new GameText("Sqeakin'_Mousey"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_60,000_Mouseys_in_your_Storage_Chest._Imagine_the_noise_in_that_chest_of_yours..._or_even_the_smell,_ugh."),
            "rewards": new GameText("*Hunters_Grove_BG_&for_Title_Screen"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(163, <AchievementModel>{
            "name": new GameText("Geared_for_Success"),
            "quantity": 1,
            "description": new GameText("Have_40_Yellow_Cogs_placed_on_the_board_at_once._Alright_now_I_see_how_this_is_achievement_worthy,_cogs_are_kinda_neat."),
            "rewards": new GameText("*{5%_Construction_EXP_&gain"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(164, <AchievementModel>{
            "name": new GameText("Guild_Higher-Up"),
            "quantity": 1,
            "description": new GameText("Contribute_3,000_GP_to_your_guild,_putting_you_above_the_other_guild_members_who_only_have_the_500_GP_Achievment!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*22_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 13,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(165, <AchievementModel>{
            "name": new GameText("Legendary_Gamer"),
            "quantity": 1,
            "description": new GameText("Reach_level_100_on_any_character!_Just_4_more_digits_and_you'd_have_a_phone_number!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*23_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 7,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(166, <AchievementModel>{
            "name": new GameText("Entangled_Compounds"),
            "quantity": 1,
            "description": new GameText("Rank_up_the_Spontaneous_Combustion_refinery_chamber_to_Rank_3."),
            "rewards": new GameText("*{5_'Tab_3'_Talent_Pts"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(167, <AchievementModel>{
            "name": new GameText("There_Can_Be_Only_1"),
            "quantity": 1,
            "description": new GameText("Beat_wave_50_of_Wakawaka_War_without_using_more_than_1_of_any_specific_tower._Can't_have_2_pulsers,_or_2_frozones!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*3_'12hr_time_candy'"),
            "world": "Frostbite Tundra",
            "steamIndex": 54,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(168, <AchievementModel>{
            "name": new GameText("Blurple_Skull"),
            "quantity": 1,
            "description": new GameText("Get_a_Dementia_Skull_or_higher_on_every_Frostbite_Tundra_monster_in_the_Deathnote."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*5_'72hr_time_candy'"),
            "world": "Frostbite Tundra",
            "steamIndex": 55,
            "arcadeBallBonus": undefined,
            "displayOrder": 30
        }),
        new AchievementBase(169, <AchievementModel>{
            "name": new GameText("Souped_Up_Salts"),
            "quantity": 1,
            "description": new GameText("Rank_up_the_Redox_Combustion_refinery_chamber_to_Rank_10."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(170, <AchievementModel>{
            "name": new GameText("I_Constructed!"),
            "quantity": 1,
            "description": new GameText("Upgrade_buildings_in_construction_a_total_of_900_times."),
            "rewards": new GameText("*{10_'Tab_3'_Talent_Pts"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(171, <AchievementModel>{
            "name": new GameText("Cogs_Be_Waitin'"),
            "quantity": 1,
            "description": new GameText("Have_16_unclaimed_Grey_Cogs_at_once._Jeez,_I'm_glad_anthropomorphic_cogs_aren't_real."),
            "rewards": new GameText("*{4%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": 4,
            "displayOrder": 33
        }),
        new AchievementBase(172, <AchievementModel>{
            "name": new GameText("Simpin'_for_NPC's"),
            "quantity": 1,
            "description": new GameText("Complete_150_unique_quests_on_a_single_character._Apparently_people_find_'simp'_offensive,_and_I'm_kinda_offended_by_that..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*24_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 19,
            "arcadeBallBonus": undefined,
            "displayOrder": 35
        }),
        new AchievementBase(173, <AchievementModel>{
            "name": new GameText("Top_Cogs"),
            "quantity": 1,
            "description": new GameText("78_Cogs._All_purple_cogs._Did_I_say_cogs_are_great?_I_think_cogs_are_great._Cog_cog_cog!"),
            "rewards": new GameText("*W3_Boss_Key_EZ-Access"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(174, <AchievementModel>{
            "name": new GameText("Card_Dude"),
            "quantity": 1,
            "description": new GameText("Collect_120_unique_cards._Not_sure_why_something_as_mundane_as_'dude'_is_the_descriptor_here,_don't_read_too_much_into_it."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*24_gems"),
            "world": "Frostbite Tundra",
            "steamIndex": 22,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(175, <AchievementModel>{
            "name": new GameText("Crystal_Champ"),
            "quantity": 1,
            "description": new GameText("Defeat_2000_crystal_mobs._You_must've_watched_a_whole_lotta_Dev_Streams_to_get_this!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*12hr_time_candy"),
            "world": "Frostbite Tundra",
            "steamIndex": 35,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(176, <AchievementModel>{
            "name": new GameText("Smirky_Souls"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_250,000_Rooted_Souls_in_your_Storage_Chest."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(177, <AchievementModel>{
            "name": new GameText("Comatosed_Gamer"),
            "quantity": 1,
            "description": new GameText("Claim_30,000+_Hrs_of_AFK_gains._Thats_two_years,_woah!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*25_gems_&*24hr_time_candy"),
            "world": "Frostbite Tundra",
            "steamIndex": 48,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(178, <AchievementModel>{
            "name": new GameText("Knock_on_Wood"),
            "quantity": 1,
            "description": new GameText("Beat_wave_50_of_Acorn_Assault_with_just_4_towers_active._Place_down_a_5th_tower_at_any_time,_and_it_wont_count!"),
            "rewards": new GameText("*{3%_Arcade_balls/hr"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(179, <AchievementModel>{
            "name": new GameText("The_Goose_is_Loose"),
            "quantity": 1,
            "description": new GameText("Have_a_HONK_of_exactly_1,000,000_Honkers_in_your_HONK_Chest._HONKHONKHONK_HOOOONK!!!"),
            "rewards": new GameText("*HONK_Hat_Recipe"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(180, <AchievementModel>{
            "name": new GameText("Sepia_Vision"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_500_Black_Lenses_in_your_Storage_Chest._Better_complete_this_before_I_make_it_1,000!"),
            "rewards": new GameText("*Crystal_Caverns_BG_&for_Title_Screen"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(181, <AchievementModel>{
            "name": new GameText("Rattle_them_Bones"),
            "quantity": 1,
            "description": new GameText("Defeat_every_Bloodbone_in_just_12_seconds_after_entering_the_map._Wow,_wild."),
            "rewards": new GameText("*Pristalle_Lake_BG_&for_Title_Screen"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(182, <AchievementModel>{
            "name": new GameText("A_Most_Nice_Sale"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_You_SOLD_gems_to_the_World_3_town_store...?_All_at_once?_How_many...?_Nice."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*1_gem_&*1_'24hr_time_candy'"),
            "world": "Frostbite Tundra",
            "steamIndex": 56,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(183, <AchievementModel>{
            "name": new GameText("Cool_Score!"),
            "quantity": 1,
            "description": new GameText("Get_a_Score_of_2,500,000_or_more_in_the_Chillsnap_Colosseum"),
            "rewards": new GameText("*W3_Colosseum_EZ-Access_&*W3_Shops_EZ-Access"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(184, <AchievementModel>{
            "name": new GameText("Dungeon_Wallop"),
            "quantity": 1,
            "description": new GameText("Deal_25000_or_more_damage_in_a_single_hit_within_any_Dungeon."),
            "rewards": new GameText("*{4%_Crit_Chance_Bonus_&for_all_characters_&outside_of_dungeon"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(185, <AchievementModel>{
            "name": new GameText("Boss_Defeated"),
            "quantity": 1,
            "description": new GameText("Defeat_Glaciaxus_on_its_1st_difficulty"),
            "rewards": new GameText("*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(186, <AchievementModel>{
            "name": new GameText("Manager_Defeated"),
            "quantity": 1,
            "description": new GameText("Defeat_Glaciaxus_on_its_2nd_difficulty"),
            "rewards": new GameText("*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(187, <AchievementModel>{
            "name": new GameText("Kingpin_Defeated"),
            "quantity": 1,
            "description": new GameText("Defeat_Glaciaxus_on_its_3rd_difficulty"),
            "rewards": new GameText("*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 46
        }),
        new AchievementBase(188, <AchievementModel>{
            "name": new GameText("Capitalist_Win"),
            "quantity": 1000,
            "description": new GameText("Complete_1000_jobs_within_the_Glacial_Basement_dungeon."),
            "rewards": new GameText("*{5%_Class_EXP_for_all_&characters_outside_&of_dungeons"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(189, <AchievementModel>{
            "name": new GameText("Equinox_Visitor"),
            "quantity": 1,
            "description": new GameText("Find_the_Equinox_Mirror_drop_from_Bloodbones,_a_1_in_1000_drop,_and_use_it_to_visit_the_Equinox_Valley."),
            "rewards": new GameText("*{4%_Total_DMG_for_all_&characters"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(190, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(191, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 51
        }),
        new AchievementBase(192, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 52
        }),
        new AchievementBase(193, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(194, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 54
        }),
        new AchievementBase(195, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 55
        }),
        new AchievementBase(196, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(197, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 57
        }),
        new AchievementBase(198, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(199, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(200, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(201, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(202, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(203, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(204, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(205, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(206, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(207, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(208, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(209, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*Item3"),
            "world": "Frostbite Tundra",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        }),
        new AchievementBase(210, <AchievementModel>{
            "name": new GameText("Milky_Wayfarer"),
            "quantity": 1,
            "description": new GameText("Reach_World_4,_the_purple_one_with_outer_space_stuff!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*RNG_item_unlock_&*Some_Gems_and_Candy"),
            "world": "Hyperion Nebula",
            "steamIndex": 60,
            "arcadeBallBonus": undefined,
            "displayOrder": 70
        }),
        new AchievementBase(211, <AchievementModel>{
            "name": new GameText("Channel_Surfing"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_75,000_TV_remotes_in_your_Storage_Chest."),
            "rewards": new GameText("*Nebula_BG_&for_Title_Screen"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 1
        }),
        new AchievementBase(212, <AchievementModel>{
            "name": new GameText("Bottle_Capital"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_800,000_Bottle_Caps_in_your_Storage_Chest."),
            "rewards": new GameText("*{10_Star_Tab_&Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(213, <AchievementModel>{
            "name": new GameText("Too_Many_Tentacles"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_10,000,000_Wriggly_Balls_in_your_Storage_Chest._Green_Stack_bro!"),
            "rewards": new GameText("*{3%_Arcade_balls/hr"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": 3,
            "displayOrder": 20
        }),
        new AchievementBase(214, <AchievementModel>{
            "name": new GameText("Mythical_Gamer"),
            "quantity": 1,
            "description": new GameText("Reach_level_125_on_any_character!_This_used_to_be_a_HUGE_deal,_now_it's_just_a_big_deal."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems"),
            "world": "Hyperion Nebula",
            "steamIndex": 8,
            "arcadeBallBonus": undefined,
            "displayOrder": 10
        }),
        new AchievementBase(215, <AchievementModel>{
            "name": new GameText("Matrix_Wickermen"),
            "quantity": 8760,
            "description": new GameText("Accumulate_8760_hours,_or_an_entire_year,_of_Lab_AFK_time_across_all_players."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 21
        }),
        new AchievementBase(216, <AchievementModel>{
            "name": new GameText("Bland_Dish"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_What_exactly_were_you_expecting_to_cook,_an_invisible_meal?"),
            "rewards": new GameText("{6_Tab_1_&Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(217, <AchievementModel>{
            "name": new GameText("Lv._5_Nothing"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Ah,_I_see_you_enjoy_reading_upgrade_flavor_text_as_well!"),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*30_gems_&*2_'12hr_time_candy'"),
            "world": "Hyperion Nebula",
            "steamIndex": 58,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(218, <AchievementModel>{
            "name": new GameText("I_Like_This_Mob"),
            "quantity": 1,
            "description": new GameText("Get_a_Breedability_III_heart_on_at_least_2_Mobs_within_the_nest."),
            "rewards": new GameText("Mob_Breedability_&multiplier_goes_up_&1.20x_faster"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(219, <AchievementModel>{
            "name": new GameText("I_LOVE_These_Mobs"),
            "quantity": 1,
            "description": new GameText("Get_a_Breedability_VII_heart_on_at_least_15_Mobs_within_the_nest."),
            "rewards": new GameText("{10_Tab_3_&Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 11
        }),
        new AchievementBase(220, <AchievementModel>{
            "name": new GameText("Shiny_Shells"),
            "quantity": 1,
            "description": new GameText("Have_6_bronze_(or_rarer)_eggs_in_your_nest_at_the_same_time,_waiting_to_be_hatched!"),
            "rewards": new GameText("{10%_Faster_Egg_&Incubator_Speed"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(221, <AchievementModel>{
            "name": new GameText("Gilded_Shells"),
            "quantity": 1,
            "description": new GameText("Have_12_gold_(or_rarer)_eggs_in_your_nest_at_the_same_time,_waiting_to_be_hatched!"),
            "rewards": new GameText("Eggs_increase_in_&rarity_1.10x_more_&often"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(222, <AchievementModel>{
            "name": new GameText("Barley_Lost"),
            "quantity": 1,
            "description": new GameText("Fail_a_Mob_battle_with_the_enemy_team_having_only_5%_HP_or_less._Wait,_it's_spelled_HOW???"),
            "rewards": new GameText("{5%_Mob_Fight_&Damage"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(223, <AchievementModel>{
            "name": new GameText("Mobless"),
            "quantity": 1,
            "description": new GameText("Trash_a_total_of_2500_Mobs._How_could_you_be_so_heartless,_so_cold..."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*50_gems_&*1_'72hr_time_candy'"),
            "world": "Hyperion Nebula",
            "steamIndex": 59,
            "arcadeBallBonus": undefined,
            "displayOrder": 13
        }),
        new AchievementBase(224, <AchievementModel>{
            "name": new GameText("Cabbage_Patch"),
            "quantity": 1,
            "description": new GameText("Have_5_kitchens_all_cooking_cabbages_at_the_same_time._Remember_gamers,_eat_your_vegetables,_they_ain't_so_bad!"),
            "rewards": new GameText("{10%_Meal_Cooking_&Speed"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(225, <AchievementModel>{
            "name": new GameText("Le_Pretzel_Bleu"),
            "quantity": 1,
            "description": new GameText("Have_8_kitchens_all_cooking_Pretzels_at_the_same_time._Don't_get_it_twisted,_them_pretzels_are_the_real_deal."),
            "rewards": new GameText("{20%_Meal_Cooking_&Speed"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 14
        }),
        new AchievementBase(226, <AchievementModel>{
            "name": new GameText("Michelin_Ranked"),
            "quantity": 1,
            "description": new GameText("Upgrade_any_kitchen_stat_to_Lv._300,_giving_you_an_elite_crown_over_the_upgrade_bars,_thus_resulting_in_dopamine."),
            "rewards": new GameText("*RNG_item_unlock"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(227, <AchievementModel>{
            "name": new GameText("WOAH_That's_Fast"),
            "quantity": 1,
            "description": new GameText("Have_a_speed_of_'Too_Fast'_displayed_while_cooking_an_Eggplant._No_this_is_not_a_metaphor."),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 16
        }),
        new AchievementBase(228, <AchievementModel>{
            "name": new GameText("Stars_Among_Stars"),
            "quantity": 1,
            "description": new GameText("Complete_all_constellations_in_the_Hyperion_Nebula._Thats_what_world_4_is_called_btw."),
            "rewards": new GameText("*Eternity_Beach_BG_&for_Title_Screen"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(229, <AchievementModel>{
            "name": new GameText("Chippin'_Away"),
            "quantity": 25,
            "description": new GameText("Claim_25_chips_from_the_Chip_Repository._I_was_gonna_make_this_250_chips,_but_people_from_the_future_told_me_not_to."),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 17
        }),
        new AchievementBase(230, <AchievementModel>{
            "name": new GameText("Hunned_Times_a_Day"),
            "quantity": 10000,
            "description": new GameText("Claim_spices_by_any_means_10,000_times._Like,_individual_claims."),
            "rewards": new GameText("{8_Tab_2_&Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(231, <AchievementModel>{
            "name": new GameText("Good_Plate"),
            "quantity": 1,
            "description": new GameText("Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_diamond_plate!"),
            "rewards": new GameText("*RNG_item_unlock_&*W4_Shops_EZ-Access"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 6
        }),
        new AchievementBase(232, <AchievementModel>{
            "name": new GameText("Great_Plate"),
            "quantity": 1,
            "description": new GameText("Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_purple_plate!"),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 18
        }),
        new AchievementBase(233, <AchievementModel>{
            "name": new GameText("Best_Plate"),
            "quantity": 1,
            "description": new GameText("Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_void_pearl_plate!"),
            "rewards": new GameText("-10%_lower_cost_&to_upgrade_meals_&at_the_Dinner_Table"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(234, <AchievementModel>{
            "name": new GameText("Space_Party!!!"),
            "quantity": 1,
            "description": new GameText("Dance_with_at_least_5_other_people_while_you're_all_in_World_4_town!"),
            "rewards": new GameText("*{2%_Arcade_balls/hr"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": 2,
            "displayOrder": 7
        }),
        new AchievementBase(235, <AchievementModel>{
            "name": new GameText("Zero_G_Scorin'"),
            "quantity": 1,
            "description": new GameText("Get_a_Score_of_10,000,000_or_more_in_the_Astro_Colosseum"),
            "rewards": new GameText("{5%_Cash_from_&Monsters"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(236, <AchievementModel>{
            "name": new GameText("Hibernating_Gamer"),
            "quantity": 1,
            "description": new GameText("Claim_111,000_hours_of_AFK_time._Jeez,_thats_like_an_entire_year_of_all_characters_idling_to_the_max."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*100_gems_&*1_'72hr_time_candy'"),
            "world": "Hyperion Nebula",
            "steamIndex": 49,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(237, <AchievementModel>{
            "name": new GameText("Mutant_Massacrer"),
            "quantity": 1,
            "description": new GameText("Defeat_both_Mutant_Minibosses,_the_W3_Slush_and_W4_Mush._You_must_defeat_Slush_before_Mush,_in_that_order."),
            "rewards": new GameText("*STEAM_EXCLUSIVE_&*RNG_item_unlock_&*Some_Gems_and_Candy"),
            "world": "Hyperion Nebula",
            "steamIndex": 57,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(238, <AchievementModel>{
            "name": new GameText("Soda_Poisoning"),
            "quantity": 1,
            "description": new GameText("Beat_wave_50_of_Clash_of_Cans_with_3_Poisonic_Elders_at_Lv_5_or_higher._Also,_you_can't_sell_towers."),
            "rewards": new GameText("*Starfield_Belt_BG_&for_Title_Screen"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(239, <AchievementModel>{
            "name": new GameText("The_True_King"),
            "quantity": 1000000,
            "description": new GameText("Reach_a_total_of_1_million_Orb_Kills."),
            "rewards": new GameText("{10_Tab_4_Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(240, <AchievementModel>{
            "name": new GameText("The_True_Pirate"),
            "quantity": 1000000,
            "description": new GameText("Reach_a_total_of_1_million_Plunderous_Kills._This_one_is_the_true_challenge_of_the_three."),
            "rewards": new GameText("{15_Tab_4_Talent_Pts_&{1%_Total_Dmg"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 30
        }),
        new AchievementBase(241, <AchievementModel>{
            "name": new GameText("The_True_Emperor"),
            "quantity": 1000000,
            "description": new GameText("Reach_a_total_of_1_million_Wormhole_Kills."),
            "rewards": new GameText("{12_Tab_4_Talent_Pts"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(242, <AchievementModel>{
            "name": new GameText("Veritable_Master"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Destruction_comes_to_all_who_cross_your_path,_no_matter_how_many_times_you_cross_paths."),
            "rewards": new GameText("{1_Void_Talent_Pt"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(243, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 33
        }),
        new AchievementBase(244, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(245, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 35
        }),
        new AchievementBase(246, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(247, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(248, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(249, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(250, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(251, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(252, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(253, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(254, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(255, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(256, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 46
        }),
        new AchievementBase(257, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(258, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(259, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(260, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(261, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 51
        }),
        new AchievementBase(262, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 52
        }),
        new AchievementBase(263, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(264, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 54
        }),
        new AchievementBase(265, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 55
        }),
        new AchievementBase(266, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(267, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 57
        }),
        new AchievementBase(268, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(269, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(270, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(271, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(272, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(273, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(274, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(275, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(276, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(277, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(278, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(279, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Hyperion Nebula",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        }),
        new AchievementBase(280, <AchievementModel>{
            "name": new GameText("Maple_Logger"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_200,000_Maple_Logs_in_your_Storage_Chest."),
            "rewards": new GameText("{1%_Damage_for_all_&characters"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 70
        }),
        new AchievementBase(281, <AchievementModel>{
            "name": new GameText("Vitamin_D-licious"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_5,000,000_Orange_Slices_in_your_Storage_Chest."),
            "rewards": new GameText("{50%_Forge_Ore_&Capacity"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 7
        }),
        new AchievementBase(282, <AchievementModel>{
            "name": new GameText("Wurm_Wumbo"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_100,000,000_Mongo_Worm_Slices_in_your_Storage_Chest."),
            "rewards": new GameText("*Wurm_Catacombs_BG"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(283, <AchievementModel>{
            "name": new GameText("Supernatural_Gamer"),
            "quantity": 1,
            "description": new GameText("Reach_level_300_on_any_character!_My_oh_my!_This_would_have_been_inconceivable_just_a_few_years_ago!"),
            "rewards": new GameText("{10%_All_Skill_EXP"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(284, <AchievementModel>{
            "name": new GameText("Smokin'_Stars"),
            "quantity": 1,
            "description": new GameText("Complete_all_constellations_in_the_Smolderin'_Plateau._You_can_check_your_progress_within_the_Telescope."),
            "rewards": new GameText("{20%_All_Skill_EXP"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 20
        }),
        new AchievementBase(285, <AchievementModel>{
            "name": new GameText("The_Plateauourist"),
            "quantity": 1,
            "description": new GameText("Reach_World_5,_a_personal_favorite_world_of_mine!_Look,_I_like_lava_what_can_I_say."),
            "rewards": new GameText("{4_Daily_Crystal_Mob_&Spawn_Guarantee"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 0
        }),
        new AchievementBase(286, <AchievementModel>{
            "name": new GameText("No_Krakens?_):"),
            "quantity": 1,
            "description": new GameText("Reach_Wave_50_of_Citric_Conflict_tower_defence_without_placing_a_single_Kraken_Towers._Not_even_one."),
            "rewards": new GameText("{25%_Class_EXP"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(287, <AchievementModel>{
            "name": new GameText("Artifact_Finder"),
            "quantity": 1,
            "description": new GameText("Collect_15_Artifacts_from_Sailing"),
            "rewards": new GameText("*1_Extra_Chest_Slot_in_&Sailing_Loot_Pile"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(288, <AchievementModel>{
            "name": new GameText("Artifact_Enjoyer"),
            "quantity": 1,
            "description": new GameText("Collect_all_30_Artifacts_from_Sailing"),
            "rewards": new GameText("*Magma_Rivertown_BG"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 6
        }),
        new AchievementBase(289, <AchievementModel>{
            "name": new GameText("Artifact_Jones"),
            "quantity": 1,
            "description": new GameText("Collect_all_30_ANCIENT_Artifacts_from_Sailing._All_that_glitters_is_not_gold,_but_it_sure_is_shiny!"),
            "rewards": new GameText("{20_Star_Talent_Pts"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(290, <AchievementModel>{
            "name": new GameText("Gilded_Vessel"),
            "quantity": 1,
            "description": new GameText("Upgrade_a_boat_to_Lv_100_in_Sailing._It'll_turn_gold_to_reflect_its_power!"),
            "rewards": new GameText("*1_Extra_Chest_Slot_in_&Sailing_Loot_Pile"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 18
        }),
        new AchievementBase(291, <AchievementModel>{
            "name": new GameText("Maroon_Warship"),
            "quantity": 1,
            "description": new GameText("Upgrade_a_boat_to_Lv_300_in_Sailing._This_is_the_pinnacle_of_naval_prowess,_it_doesn't_get_fancier_than_this!"),
            "rewards": new GameText("{1_Lv_to_all_Talents_&for_all_characters"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 21
        }),
        new AchievementBase(292, <AchievementModel>{
            "name": new GameText("Glory_To_Nobisect"),
            "quantity": 1,
            "description": new GameText("Unlock_the_3rd_Divinity_God."),
            "rewards": new GameText("{10_'Tab_4'_Talent_Pts"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(293, <AchievementModel>{
            "name": new GameText("All_Hail_Purrmep"),
            "quantity": 1,
            "description": new GameText("Unlock_the_7th_Divinity_God."),
            "rewards": new GameText("{10_Alternate_Particle_&Alchemy_Upgrades_Per_&Day"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 17
        }),
        new AchievementBase(294, <AchievementModel>{
            "name": new GameText("Long_Live_Bagur"),
            "quantity": 1,
            "description": new GameText("Unlock_the_10th_and_final_Divinity_God."),
            "rewards": new GameText("{10%_All_Skill_EXP"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(295, <AchievementModel>{
            "name": new GameText("POiNG_Champion"),
            "quantity": 1,
            "description": new GameText("Get_a_POiNG_score_of_25,000_or_more!_My_personal_highscore_is_38,323_at_the_time_of_coding_this!"),
            "rewards": new GameText("{10_'Tab_4'_Talent_Pts"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(296, <AchievementModel>{
            "name": new GameText("Lucky_Harvest"),
            "quantity": 1,
            "description": new GameText("Harvest_a_plant_with_a_Bit_worth_who's_first_3_digits_are_777._For_example,_77.7K_Bits_would_count,_or_777M_Bits_too!"),
            "rewards": new GameText("*1.05x_Bit_Gain_in_&Gaming"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 14
        }),
        new AchievementBase(297, <AchievementModel>{
            "name": new GameText("Chemical_Collector"),
            "quantity": 1000,
            "description": new GameText("Harvest_a_total_of_1000_Chemical-type_Plants_in_Gaming."),
            "rewards": new GameText("{3%_Damage_for_all_&characters"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(298, <AchievementModel>{
            "name": new GameText("Voraci_Vantasia"),
            "quantity": 500,
            "description": new GameText("Harvest_a_total_of_500_Voraci-type_Plants_in_Gaming."),
            "rewards": new GameText("{10%_Divinity_Points_&Gained"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(299, <AchievementModel>{
            "name": new GameText("Bonsai_Bonanza"),
            "quantity": 100,
            "description": new GameText("Harvest_a_total_of_100_Bonsai-type_Plants_in_Gaming."),
            "rewards": new GameText("*W5_Shop_EZ-Access"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(300, <AchievementModel>{
            "name": new GameText("Perfect_Trade_Deal"),
            "quantity": 1,
            "description": new GameText("Make_a_trade_with_Blobby_G_worth_a_gold_bar_amount_that_starts_with_777,_like_777K_or_7.77M_for_example._PS;_776_and_778_work_too_lol"),
            "rewards": new GameText("{1_additional_Treasure_&Per_Chest_for_Sailing"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(301, <AchievementModel>{
            "name": new GameText("True_Naval_Captain"),
            "quantity": 1,
            "description": new GameText("Buy_all_20_Boats_in_Sailing._Uh,_yea,_there_is_a_scroll_bar_below_the_boats,_you_can_buy_more_than_5_boats_#"),
            "rewards": new GameText("{20%_Captain_EXP_&for_sailing"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 10
        }),
        new AchievementBase(302, <AchievementModel>{
            "name": new GameText("Legendary_Orb"),
            "quantity": 1,
            "description": new GameText("On_your_Divine_Knight,_get_an_Orb_Score_of_400_or_more_on_OJ_Bay._This_is_the_number_above_your_Orb!"),
            "rewards": new GameText("*Smoggy_Basin_BG"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 11
        }),
        new AchievementBase(303, <AchievementModel>{
            "name": new GameText("Legendary_Flag"),
            "quantity": 1,
            "description": new GameText("On_your_Siege_Breaker,_get_a_Flag_Score_of_150_or_more_on_Erruption_River._This_is_the_number_above_your_Flag!"),
            "rewards": new GameText("{2%_Damage_for_all_&characters"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(304, <AchievementModel>{
            "name": new GameText("Legendary_Wormhole"),
            "quantity": 1,
            "description": new GameText("On_your_Elemental_Sorcerer,_get_a_Wormhole_Score_of_83_or_more_on_Niagrilled_Falls._This_is_the_number_above_your_Wormhole!"),
            "rewards": new GameText("{10%_Divinity_Points_&Gained"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 13
        }),
        new AchievementBase(305, <AchievementModel>{
            "name": new GameText("Utter_DISRESPECT"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Why_did_you_even_hire_the_poor_fella_in_the_first_place???"),
            "rewards": new GameText("{20_Star_Talent_Pts"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(306, <AchievementModel>{
            "name": new GameText("Sneaky_Stealing"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Walk_to_a_uh..._weird_location?_Well_it's_not_that_weird,_but_it's_just_like,_what_ya_doin'_back_there?"),
            "rewards": new GameText("{25%_Shop_Capacity_&for_all_Town_Shops"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(307, <AchievementModel>{
            "name": new GameText("Broken_Controller"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_You_got..._zero?_Literally_zero??_Jeez,_Im_sorry_but_I_think_you_need_to_uninstall_^"),
            "rewards": new GameText("*1.05x_Bit_Gain_in_&Gaming"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 30
        }),
        new AchievementBase(308, <AchievementModel>{
            "name": new GameText("Lavathian_Skulls"),
            "quantity": 1,
            "description": new GameText("Get_a_Lava_Skull_or_higher_on_every_Smolderin'_Plateau_monster_in_the_Deathnote._Yea,_the_100M_Kill_Skull._This_is_gonna_take_a_while."),
            "rewards": new GameText("{2%_Faster_Monster_&Respawn_Time_for_&All_World_5_mobs"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(309, <AchievementModel>{
            "name": new GameText("Seaworthy_Captain"),
            "quantity": 1,
            "description": new GameText("Level_up_a_Sailing_Captain_to_Lv_15._Few_captains_in_the_universe_can_rival_their_ability_to_plunder!"),
            "rewards": new GameText("{1%_ALL_STAT_for_&all_characters"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(310, <AchievementModel>{
            "name": new GameText("Grand_Captain"),
            "quantity": 1,
            "description": new GameText("Level_up_a_Sailing_Captain_to_Lv_10._They_shall_sail_the_seas_with_confidence!"),
            "rewards": new GameText("{20%_Captain_EXP_&for_sailing"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 16
        }),
        new AchievementBase(311, <AchievementModel>{
            "name": new GameText("Hug_from_Timmy"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_The_lil'_fella_REALLY_likes_icecream!"),
            "rewards": new GameText("{10%_Monument_AFK"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(312, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(313, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 33
        }),
        new AchievementBase(314, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(315, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 35
        }),
        new AchievementBase(316, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(317, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(318, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(319, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(320, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(321, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(322, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(323, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(324, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(325, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(326, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 46
        }),
        new AchievementBase(327, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(328, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(329, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(330, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(331, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 51
        }),
        new AchievementBase(332, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 52
        }),
        new AchievementBase(333, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(334, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 54
        }),
        new AchievementBase(335, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 55
        }),
        new AchievementBase(336, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(337, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 57
        }),
        new AchievementBase(338, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(339, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(340, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(341, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(342, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(343, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(344, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(345, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(346, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(347, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(348, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(349, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Smolderin' Plateau",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        }),
        new AchievementBase(350, <AchievementModel>{
            "name": new GameText("Valley_Visitor"),
            "quantity": 1,
            "description": new GameText("Reach_World_6,_the_Spirited_Valley!_You'll_love_it_here,_all_the_spirits_are_very_friendly!"),
            "rewards": new GameText("{10%_Money_for_all_&characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 70
        }),
        new AchievementBase(351, <AchievementModel>{
            "name": new GameText("Scorin'_the_Ladies"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_250,000_Ladybugs_in_your_Storage_Chest."),
            "rewards": new GameText("{10%_Catching_&Efficiency"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 1
        }),
        new AchievementBase(352, <AchievementModel>{
            "name": new GameText("Effervess_Enthusiess"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_5,000,000_Effervescent_Logs_in_your_Storage_Chest."),
            "rewards": new GameText("{10%_Choppin_Efficiency"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 16
        }),
        new AchievementBase(353, <AchievementModel>{
            "name": new GameText("That's_MY_Crown"),
            "quantity": 1,
            "description": new GameText("Have_a_stack_of_exactly_100,000,000_Royal_Headpiece_in_your_Storage_Chest."),
            "rewards": new GameText("*Dharma_Mesa_BG"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 28
        }),
        new AchievementBase(354, <AchievementModel>{
            "name": new GameText("Leet_Lanterns"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Oh_yea,_that's_a_good_number._Sure,_it's_no_69420,_but_it's_vintage!"),
            "rewards": new GameText("{4%_Damage_for_all_&characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 33
        }),
        new AchievementBase(355, <AchievementModel>{
            "name": new GameText("Lil'_Overgrowth"),
            "quantity": 1,
            "description": new GameText("Get_an_overgrowth_of_32x_on_a_single_crop."),
            "rewards": new GameText("*1.05x_Crop_Evo_&chance"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 2
        }),
        new AchievementBase(356, <AchievementModel>{
            "name": new GameText("Major_Overgrowth"),
            "quantity": 1,
            "description": new GameText("Get_an_overgrowth_of_1,024x_on_a_single_crop."),
            "rewards": new GameText("{15%_Farming_EXP"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 12
        }),
        new AchievementBase(357, <AchievementModel>{
            "name": new GameText("Unreal_Overgrowth"),
            "quantity": 1,
            "description": new GameText("Get_an_overgrowth_of_8,192x_on_a_single_crop."),
            "rewards": new GameText("{20%_Class_EXP"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 21
        }),
        new AchievementBase(358, <AchievementModel>{
            "name": new GameText("Doctor_Repellant"),
            "quantity": 1,
            "description": new GameText("Have_10,000_or_more_Apple_crops_in_your_Depot_at_once._You_can_lock_the_first_crop_before_it_grows_to_guarantee_an_apple!"),
            "rewards": new GameText("*W6_Shop_EZ_Access"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 9
        }),
        new AchievementBase(359, <AchievementModel>{
            "name": new GameText("Cob_Enjoyer"),
            "quantity": 1,
            "description": new GameText("Have_1,000,000_or_more_Corn_crops_in_your_Depot_at_once._Mmmm,_Corn!"),
            "rewards": new GameText("{15%_All_Skill_EXP"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 26
        }),
        new AchievementBase(360, <AchievementModel>{
            "name": new GameText("Science_Undergrad"),
            "quantity": 1,
            "description": new GameText("Find_30_unique_crops,_as_shown_by_the_Crop_Scientist!"),
            "rewards": new GameText("{10%_Farm_EXP"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 3
        }),
        new AchievementBase(361, <AchievementModel>{
            "name": new GameText("Science_Graduate"),
            "quantity": 1,
            "description": new GameText("Find_70_unique_crops,_as_shown_by_the_Crop_Scientist!"),
            "rewards": new GameText("*Spirit_Fields_BG"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 11
        }),
        new AchievementBase(362, <AchievementModel>{
            "name": new GameText("Science_Post_Doc"),
            "quantity": 1,
            "description": new GameText("Find_110_unique_crops,_as_shown_by_the_Crop_Scientist!"),
            "rewards": new GameText("{1%_All_Stat_&for_all_characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 24
        }),
        new AchievementBase(363, <AchievementModel>{
            "name": new GameText("Crop_Flooding"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_That's..._That's_enough..._THAT'S_ENOUGH_WATER!_THAT'S_ENOUGH!"),
            "rewards": new GameText("{5%_Magic_Beans_&from_Legumulyte"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 30
        }),
        new AchievementBase(364, <AchievementModel>{
            "name": new GameText("Legumulucky"),
            "quantity": 1,
            "description": new GameText("Make_a_crop_trade_with_the_Legumulyte_worth_exactly_777_magic_beans."),
            "rewards": new GameText("{2%_Damage_for_all_&characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 7
        }),
        new AchievementBase(365, <AchievementModel>{
            "name": new GameText("Big_Time_Land_Owner"),
            "quantity": 1,
            "description": new GameText("Get_27_plots_of_land_in_your_farm."),
            "rewards": new GameText("*1.15x_Crop_OG_Chance"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 15
        }),
        new AchievementBase(366, <AchievementModel>{
            "name": new GameText("Ceramic_Sneaking"),
            "quantity": 1,
            "description": new GameText("Reach_the_Sneaking_Floor_with_the_Petrified_Ceramist_guest."),
            "rewards": new GameText("*1.03x_Jade_Gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 4
        }),
        new AchievementBase(367, <AchievementModel>{
            "name": new GameText("Top_Floor_Sneaking"),
            "quantity": 1,
            "description": new GameText("Reach_what_seems_like_the_top_Floor_of_Sneaking_with_the_Eldar_Kingulyte_guest."),
            "rewards": new GameText("*1.07x_Jade_Gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 23
        }),
        new AchievementBase(368, <AchievementModel>{
            "name": new GameText("Untying_Extraordinaire"),
            "quantity": 1,
            "description": new GameText("Untie_6_other_Ninja_Twins."),
            "rewards": new GameText("*1.05x_Stealth_for_&all_Ninja_Twins"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 10
        }),
        new AchievementBase(369, <AchievementModel>{
            "name": new GameText("Lucky_Stealy"),
            "quantity": 1,
            "description": new GameText("Successfully_find_6_items_in_a_row,_in_a_single_AFK_claim_within_Sneaking."),
            "rewards": new GameText("*1.05x_Jade_Gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 20
        }),
        new AchievementBase(370, <AchievementModel>{
            "name": new GameText("Yellow_Belt"),
            "quantity": 1,
            "description": new GameText("Find_a_论50_Yellow_Belt_Sneaking_Charm._Yes,_exactly_论50."),
            "rewards": new GameText("{10%_Sneaking_EXP_gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 13
        }),
        new AchievementBase(371, <AchievementModel>{
            "name": new GameText("Straw_Hat_Stacking"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_It's_a_shame_you_can't_wear_them_all_at_once..."),
            "rewards": new GameText("*1.01x_DMG_Multiplier_&for_all_characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 34
        }),
        new AchievementBase(372, <AchievementModel>{
            "name": new GameText("Best_Bloomie"),
            "quantity": 1,
            "description": new GameText("Get_a_Bloomy_Summoning_Familiar."),
            "rewards": new GameText("*1.05x_All_Essence_&Gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 8
        }),
        new AchievementBase(373, <AchievementModel>{
            "name": new GameText("Regalis_My_Beloved"),
            "quantity": 1,
            "description": new GameText("Get_a_Regalis_Summoning_Familiar."),
            "rewards": new GameText("*1.01x_larger_Winners_&Bonuses_from_Summoning"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 27
        }),
        new AchievementBase(374, <AchievementModel>{
            "name": new GameText("This,_is,_Summoning!"),
            "quantity": 1,
            "description": new GameText("Survive_for_5_minutes_in_The_King's_Gambit._Find_this_feature_in_Cavern_14_of_the_Hole_in_world_5."),
            "rewards": new GameText("*1.05x_All_Essence_&Gain"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 14
        }),
        new AchievementBase(375, <AchievementModel>{
            "name": new GameText("Summoning_CM"),
            "quantity": 1,
            "description": new GameText("Get_10_Career_Wins_within_Summoning"),
            "rewards": new GameText("{3%_Damage_for_all_&characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 5
        }),
        new AchievementBase(376, <AchievementModel>{
            "name": new GameText("Summoning_IM"),
            "quantity": 1,
            "description": new GameText("Get_25_Career_Wins_within_Summoning"),
            "rewards": new GameText("{20%_Money_for_all_&characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 17
        }),
        new AchievementBase(377, <AchievementModel>{
            "name": new GameText("Summoning_GM"),
            "quantity": 1,
            "description": new GameText("Get_58_Career_Wins_within_Summoning"),
            "rewards": new GameText("{6%_Drop_Rate_&for_all_characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 25
        }),
        new AchievementBase(378, <AchievementModel>{
            "name": new GameText("Penta_Defence"),
            "quantity": 1,
            "description": new GameText("Reach_Wave_50_in_Breezy_Battle_without_placing_more_than_5_Towers_in_total."),
            "rewards": new GameText("*Lullaby_Airways_BG"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 18
        }),
        new AchievementBase(379, <AchievementModel>{
            "name": new GameText("Spectre_Stars"),
            "quantity": 1,
            "description": new GameText("Complete_all_constellations_in_the_Spirited_Valley._You_can_check_your_progress_within_the_Telescope."),
            "rewards": new GameText("*1.01x_larger_Winners_&Bonuses_from_Summoning"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 22
        }),
        new AchievementBase(380, <AchievementModel>{
            "name": new GameText("Beanstacker_Trainee"),
            "quantity": 1,
            "description": new GameText("Add_5_different_golden_foods_to_The_Beanstalk."),
            "rewards": new GameText("{2%_All_Golden_Food_&Bonuses"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 6
        }),
        new AchievementBase(381, <AchievementModel>{
            "name": new GameText("Big_Big_Hampter"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_Hampter_is_worth_it!"),
            "rewards": new GameText("{4%_Drop_Rate_&for_all_characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 32
        }),
        new AchievementBase(382, <AchievementModel>{
            "name": new GameText("Ghost_Buster"),
            "quantity": 1,
            "description": new GameText("SECRET_ACHIEVEMENT_------------------------_You_took_out_the_baddest_spirit_of_them_all!"),
            "rewards": new GameText("*Bamboo_Forest_BG"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 31
        }),
        new AchievementBase(383, <AchievementModel>{
            "name": new GameText("Beanstacker_Prodigy"),
            "quantity": 1,
            "description": new GameText("Add_14_different_golden_foods_to_The_Beanstalk."),
            "rewards": new GameText("{3%_All_Golden_Food_&Bonuses"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 19
        }),
        new AchievementBase(384, <AchievementModel>{
            "name": new GameText("W6_is_Donezo"),
            "quantity": 1,
            "description": new GameText("Get_a_Lava_Skull_or_higher_on_every_Spirited_Valley_monster_in_the_Deathnote."),
            "rewards": new GameText("*1.01x_DMG_Multiplier_&for_all_characters"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 29
        }),
        new AchievementBase(385, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 35
        }),
        new AchievementBase(386, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 36
        }),
        new AchievementBase(387, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 37
        }),
        new AchievementBase(388, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 38
        }),
        new AchievementBase(389, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 39
        }),
        new AchievementBase(390, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 40
        }),
        new AchievementBase(391, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 41
        }),
        new AchievementBase(392, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 42
        }),
        new AchievementBase(393, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 43
        }),
        new AchievementBase(394, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 44
        }),
        new AchievementBase(395, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 45
        }),
        new AchievementBase(396, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 46
        }),
        new AchievementBase(397, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 47
        }),
        new AchievementBase(398, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 48
        }),
        new AchievementBase(399, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 49
        }),
        new AchievementBase(400, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 50
        }),
        new AchievementBase(401, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 51
        }),
        new AchievementBase(402, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 52
        }),
        new AchievementBase(403, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 53
        }),
        new AchievementBase(404, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 54
        }),
        new AchievementBase(405, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 55
        }),
        new AchievementBase(406, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 56
        }),
        new AchievementBase(407, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 57
        }),
        new AchievementBase(408, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 58
        }),
        new AchievementBase(409, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 59
        }),
        new AchievementBase(410, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 60
        }),
        new AchievementBase(411, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 61
        }),
        new AchievementBase(412, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 62
        }),
        new AchievementBase(413, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 63
        }),
        new AchievementBase(414, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 64
        }),
        new AchievementBase(415, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 65
        }),
        new AchievementBase(416, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 66
        }),
        new AchievementBase(417, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 67
        }),
        new AchievementBase(418, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 68
        }),
        new AchievementBase(419, <AchievementModel>{
            "name": new GameText("FILLERZZZ_ACH"),
            "quantity": 20,
            "description": new GameText("-"),
            "rewards": new GameText("*FILLERZ_&*FILLERZ_&*FILLERZ"),
            "world": "Spirited Valley",
            "steamIndex": undefined,
            "arcadeBallBonus": undefined,
            "displayOrder": 69
        })    
]
}
