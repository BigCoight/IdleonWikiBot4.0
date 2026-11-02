import { GameText } from '../model/gameText';
import { LegendTalentModel } from '../model/legendTalentModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class LegendTalentBase { constructor(public index: number, public data: LegendTalentModel) { } }



export const initLegendTalentRepo = () => {
    return [    
        new LegendTalentBase(0, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Coral_Restoration"),
            "maxLevel": 2,
            "bonusValue": 30,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_Daily_Coral_gain"),
            "description": new GameText("+{%_more_Daily_Coral_gained_each_and_every_day!"),
            "position": 19,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(1, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 500,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Greatest_Drop_Party_Ever"),
            "maxLevel": 4,
            "bonusValue": 500,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_Drop_Rate"),
            "description": new GameText("+{%_Drop_Rate_for_all_players!_@_This_bonus_is_additive,_not_a_multiplier."),
            "position": 15,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(2, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Double_Aint_Enough"),
            "maxLevel": 3,
            "bonusValue": 100,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("$x_Statue_and_Gold_Food_drops"),
            "description": new GameText("''2x_Statue_and_Gold_Food_drops''_now_drop_in_bundles_of_$x_instead!"),
            "position": 5,
            "menagerieUnlock": undefined,
            "dollarCurve": {
                "kind": "add",
                "per": 1,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new LegendTalentBase(3, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Extended_Database"),
            "maxLevel": 3,
            "bonusValue": 10,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_Max_LV_for_5th_column"),
            "description": new GameText("+{_Max_LV_for_5th_column_of_Farming_Land_Rank_Database"),
            "position": 7,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(4, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Familiar_Firesale"),
            "maxLevel": 2,
            "bonusValue": 40,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("{%_chance_for_no_Familiar_cost_increase"),
            "description": new GameText("Whenever_you_buy_a_Summoning_Familiar,_there's_a_{%_chance_for_the_cost_to_not_go_up_at_all..._almost_like_it's_free!)"),
            "position": 10,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(5, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Kruk_be_Bubblin'"),
            "maxLevel": 5,
            "bonusValue": 10,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_LVs_per_day_from_Kattlekruk"),
            "description": new GameText("Kattlekruk_gives_+{_more_Bubble_LVs_per_day_for_each_of_his_bubbles"),
            "position": 9,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(6, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("The_Charms_got_Rizz"),
            "maxLevel": 2,
            "bonusValue": 25,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_higher_bonuses"),
            "description": new GameText("All_of_your_Gold_Charms_in_Sneaking_give_}x_higher_bonuses"),
            "position": 30,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(7, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Super_Duper_Talents"),
            "maxLevel": 5,
            "bonusValue": 10,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_LVs"),
            "description": new GameText("Super_Talent_PTS_give_+{_more_LVs_to_talents_than_they_normally_do"),
            "position": 1,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(8, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Buy_One_Get_One_Free"),
            "maxLevel": 2,
            "bonusValue": 100,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_more_LVs"),
            "description": new GameText("Get_}x_more_LVs_when_buying_Exotic_Market_upgrades"),
            "position": 29,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(9, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Superb_Gallerium"),
            "maxLevel": 2,
            "bonusValue": 2,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("{_showcase_slots_are_1_grade_higher"),
            "description": new GameText("The_first_{_normal_showcase_slots_in_your_Gallery_are_1_grade_higher_(i.e._they_become_Featured,_and_give_150%_bonuses)"),
            "position": 11,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(10, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Picasso_Gaming"),
            "maxLevel": 5,
            "bonusValue": 25,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_higher_Palette_bonuses"),
            "description": new GameText("All_the_bonuses_from_your_Gaming_Palette_colours_are_}x_higher"),
            "position": 35,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(11, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Davey_Jones_Returns"),
            "maxLevel": 4,
            "bonusValue": 15,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_higher_bonuses,_and_{%_less_minimum_time"),
            "description": new GameText("}x_bonus_to_all_the_same_stats_that_'Davey_Jones_Training'_gives,_check_it_in_W5_Gemshop._Also,_-{%_Minimum_Travel_Time"),
            "position": 26,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(12, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Opa_Opal_Style"),
            "maxLevel": 3,
            "bonusValue": 100,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Villager_EXP_gains"),
            "description": new GameText("Villagers_at_the_Hole_in_World_5_gain_}x_more_EXP"),
            "position": 27,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(13, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Blue_Ribbon_Certification"),
            "maxLevel": 4,
            "bonusValue": 1,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_more_daily_Ribbons"),
            "description": new GameText("Get_+{_more_Ribbons_every_day_for_your_Ribbon_Shelf_in_Cooking"),
            "position": 6,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(14, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Recycled_Particle_Upgrades"),
            "maxLevel": 1,
            "bonusValue": 100,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("{%_of_unspent_upgrades_are_spent"),
            "description": new GameText("{%_of_Unspent_'Alternate_Particle_Upgrades'_each_day_are_spent_equally_across_the_1st_bubbles_of_each_colour,_for_free!"),
            "position": 3,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(15, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Reduced_Jail_Sentence"),
            "maxLevel": 2,
            "bonusValue": 150,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Lab_and_Divinity_EXP_gain"),
            "description": new GameText("}x_higher_EXP_gain_for_both_Laboratory_and_Divinity"),
            "position": 24,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(16, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 200,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Thanatos's_Teachings"),
            "maxLevel": 2,
            "bonusValue": 200,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_extra_kills"),
            "description": new GameText("+{%_extra_kills,_for_opening_portals_and_Deathnote._@_This_bonus_is_additive,_not_a_multiplier."),
            "position": 16,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(17, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Yet_Another_Printer_Multi"),
            "maxLevel": 2,
            "bonusValue": 5,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_daily_printer_output,_maxed_out_at_20_days"),
            "description": new GameText("+{%_printer_output_every_day_for_20_days,_resets_when_taking_a_new_sample!"),
            "position": 23,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(18, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cog_Lover"),
            "maxLevel": 2,
            "bonusValue": 2,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_daily_Jeweled_Cog_claims"),
            "description": new GameText("You_can_claim_+{_more_Jeweled_Cogs_every_day,_if_you_have_them_unlocked..."),
            "position": 8,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(19, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("More_Soot_More_Salt"),
            "maxLevel": 2,
            "bonusValue": 75,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_faster_Refinery_cycles"),
            "description": new GameText("Refinery_cycles_are_}x_faster"),
            "position": 22,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(20, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Skillium_Fancyson"),
            "maxLevel": 4,
            "bonusValue": 75,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Skill_EXP_gain"),
            "description": new GameText("}x_higher_EXP_gain_for_all_skills,_except_Research_and_W7_Skill_3!"),
            "position": 20,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(21, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Flopping_a_Full_House"),
            "maxLevel": 5,
            "bonusValue": 15,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Active_Card_bonuses"),
            "description": new GameText("Actively_equipped_cards_give_}x_higher_bonuses,_and_this_stacks_with_Lab_chips!"),
            "position": 34,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(22, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Democracy_FTW"),
            "maxLevel": 1,
            "bonusValue": 25,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_higher_Ballot_Bonus"),
            "description": new GameText("The_Bonus_Ballot_gives_a_+{%_higher_bonus_for_the_winning_bonus_of_the_week"),
            "position": 38,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(23, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Daily_Shopping_Spree"),
            "maxLevel": 3,
            "bonusValue": 8,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{_daily_cheap_upgrades"),
            "description": new GameText("The_first_{_upgrades_you_buy_each_day_for_Masterclasses_are_80%_cheaper"),
            "position": 12,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(24, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("May_the_Best_Man_Win"),
            "maxLevel": 1,
            "bonusValue": 20,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_higher_Meritocracy_Multi"),
            "description": new GameText("The_Multi_Meritocracy_gives_a_+{%_higher_multiplier_for_the_winning_bonus_of_the_week"),
            "position": 39,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(25, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 500,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Midusian_Appetite"),
            "maxLevel": 3,
            "bonusValue": 500,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_Golden_Food_bonus"),
            "description": new GameText("+{%_total_Golden_Food_bonus._@_This_bonus_is_additive,_not_a_multiplier."),
            "position": 17,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(26, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 200,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Furry_Friends_Forever"),
            "maxLevel": 2,
            "bonusValue": 200,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_bigger_'rest-of-the-game'_bonuses"),
            "description": new GameText("The_'rest-of-the-game'_bonuses_from_your_friends_Orion_and_Poppy_are_all_}x_bigger"),
            "position": 33,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(27, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Best_Story_Ever_Told"),
            "maxLevel": 3,
            "bonusValue": 50,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_higher_Reward_Multi"),
            "description": new GameText("}x_higher_Reward_Multi_for_all_Monument_Stories_in_the_W5_caverns._Also,_reward_multi's_build_up_for_an_extra_+{_hours!"),
            "position": 28,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(28, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("+1_Slab"),
            "maxLevel": 2,
            "bonusValue": 15,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_bigger_Slab_bonuses"),
            "description": new GameText("The_Slab_in_World_5_gives_}x_bigger_bonuses"),
            "position": 36,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(29, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Whats_in_your_Jar?"),
            "maxLevel": 2,
            "bonusValue": 20,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_collectible_bonuses"),
            "description": new GameText("}x_higher_bonuses_from_all_of_your_Jar_Collectibles_in_Cavern_11"),
            "position": 37,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(30, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Lightning_Fast_Naps"),
            "maxLevel": 2,
            "bonusValue": 25,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_faster_Stamina_Regen"),
            "description": new GameText("}x_faster_Stamina_regeneration_for_Spelunking"),
            "position": 32,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(31, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Big_Sig_Fig"),
            "maxLevel": 3,
            "bonusValue": 150,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Sigil_level_up_speed"),
            "description": new GameText("All_your_Sigils_in_Alchemy_level_up_}x_faster_than_normal"),
            "position": 21,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(32, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 900,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Purebred_Eggs"),
            "maxLevel": 1,
            "bonusValue": 900,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Breeding_Egg_luck"),
            "description": new GameText("The_chance_for_eggs_in_Breeding_to_rank_up,_which_remember_gives_higher_Mob_Power,_is_}x_higher_than_normal!"),
            "position": 25,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(33, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Inevitable_Builder"),
            "maxLevel": 2,
            "bonusValue": 75,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Trimmed_slot_build_speed"),
            "description": new GameText("Gives_1_additional_Trimmed_Construction_Slot,_and_makes_them_}x_faster_for_a_total_bonus_speed_of_$x!"),
            "position": 13,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(34, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Blessed_Be_Thy_Luck"),
            "maxLevel": 2,
            "bonusValue": 100,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_better_Blessing_luck"),
            "description": new GameText("}x_better_luck_when_using_Blessings_in_your_Sneaking_inventory"),
            "position": 31,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(35, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Obsolete_No_More"),
            "maxLevel": 1,
            "bonusValue": 25,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("Perma_Metal_Detector,_and_}x_Equinox_Bar_Fill_Rate"),
            "description": new GameText("The_Metal_Detector_bonus_from_Equinox_Valley_no_longer_resets_when_you_find_a_new_best_nugget._Also,_}x_Equinox_Bar_Fill_Rate"),
            "position": 4,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(36, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wowa_Woowa"),
            "maxLevel": 5,
            "bonusValue": 3,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("+{%_higher_Prisma_and_Exalted_bonuses"),
            "description": new GameText("The_bonus_from_Prisma_Bubbles_and_Exalted_Stamps_is_+{%_higher"),
            "position": 18,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(37, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 300,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("6_O'Clock_Crystals"),
            "maxLevel": 1,
            "bonusValue": 300,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_more_Daily_Guaranteed_Crystal_Mobs"),
            "description": new GameText("}x_more_Guaranteed_Crystal_Mobs_every_day._You_currently_get_$_daily_guaranteed."),
            "position": 14,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(38, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Shrine_World_Order_Bill"),
            "maxLevel": 1,
            "bonusValue": 1,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("All_7_Worlds_will_ratify_this_bill_into_the_IdleOn_constitution"),
            "description": new GameText("Introduces_a_bill_to_congress_that_will_make_Shrines_gain_EXP_from_AFK_gains_no_matter_what_world_you're_in!"),
            "position": 2,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(39, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Super_Talent_Points"),
            "maxLevel": 1,
            "bonusValue": 1,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("Unlocks_this_system_for_all_characters!"),
            "description": new GameText("You_get_+1_Super_Talent_Point_at_Class_LV_500,_LV_600,_LV_700_and_so_on._Spend_these_on_Talents_to_give_them_+$_LV!"),
            "position": 0,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(40, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Minehead_My_Beloved"),
            "maxLevel": 6,
            "bonusValue": 50,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Minehead_Currency_and_DMG"),
            "description": new GameText("}x_Minehead_Currency_Gain_and_Damage._Also,_opponent_gets_-1_Depth_Charge_the_1st,_3rd,_and_5th_time_you_upgrade_this!"),
            "position": 40,
            "menagerieUnlock": 14,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(41, <LegendTalentModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Two_Time_Jelly_Operation"),
            "maxLevel": 6,
            "bonusValue": 50,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("}x_Jelly_Operator_DMG"),
            "description": new GameText("}x_Jelly_Operator_Damage._Also,_you_get_+1_Slot_Unlock_to_use_the_1st,_3rd,_and_5th_time_you_upgrade_this!"),
            "position": 41,
            "menagerieUnlock": 14,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(42, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 42,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(43, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 43,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(44, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 44,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(45, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 45,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(46, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 46,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(47, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 47,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(48, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 48,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        }),
        new LegendTalentBase(49, <LegendTalentModel>{
            "bonusCurve": undefined,
            "name": new GameText("filler"),
            "maxLevel": 1,
            "bonusValue": undefined,
            "unreadColumn3": new GameText("filler"),
            "bonus": new GameText("filler"),
            "description": new GameText("I_have_not_yet_considered_this_talent..."),
            "position": 49,
            "menagerieUnlock": undefined,
            "dollarCurve": undefined
        })    
]
}
