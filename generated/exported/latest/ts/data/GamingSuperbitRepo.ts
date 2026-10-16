import { GameText } from '../model/gameText';
import { GamingSuperbitModel } from '../model/gamingSuperbitModel';

export class GamingSuperbitBase { constructor(public index: number, public data: GamingSuperbitModel) { } }



export const initGamingSuperbitRepo = () => {
    return [    
        new GamingSuperbitBase(0, <GamingSuperbitModel>{
            "description": new GameText("x1.03₣_per_Achievement_you've_unlocked_(}).___Total_bonus:_x{₣"),
            "costMantissa": 1,
            "costExponent": 9,
            "name": new GameText("Bits_Per|Achievement")
        }),
        new GamingSuperbitBase(1, <GamingSuperbitModel>{
            "description": new GameText("+1_Max_Evolution_for_all_plants._This_is_20x_rarer_than_normal_evolutions"),
            "costMantissa": 3,
            "costExponent": 10,
            "name": new GameText("Plant|evo")
        }),
        new GamingSuperbitBase(2, <GamingSuperbitModel>{
            "description": new GameText("All_obols_give_+40%_more_STR/AGI/WIS/LUK_than_what_they_say_they_do!"),
            "costMantissa": 2,
            "costExponent": 12,
            "name": new GameText("obol_stat|booster")
        }),
        new GamingSuperbitBase(3, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+1%_bonus_Sailing_Speed_per_10_total_Waves"),
            "costMantissa": 5,
            "costExponent": 16,
            "name": new GameText("MSA|Sailing")
        }),
        new GamingSuperbitBase(4, <GamingSuperbitModel>{
            "description": new GameText("+20%_chance_for_+1_more_bubble_boosted_by_No_Bubble_Left_Behind"),
            "costMantissa": 1,
            "costExponent": 22,
            "name": new GameText("Moar|Bubbles")
        }),
        new GamingSuperbitBase(5, <GamingSuperbitModel>{
            "description": new GameText("+1_Max_Evolution_for_all_plants._This_one_is_5000x_rarer_than_normal"),
            "costMantissa": 3,
            "costExponent": 44,
            "name": new GameText("Plant|evo")
        }),
        new GamingSuperbitBase(6, <GamingSuperbitModel>{
            "description": new GameText("+5_Max_HP_for_Worship_Totem_during_Tower_Defence_summon_battle"),
            "costMantissa": 2,
            "costExponent": 11,
            "name": new GameText("Worship|Totem_HP")
        }),
        new GamingSuperbitBase(7, <GamingSuperbitModel>{
            "description": new GameText("Unlock_the_Totalizer_for_the_Miniature_Soul_Apparatus_(MSA)_in_World_3"),
            "costMantissa": 5,
            "costExponent": 13,
            "name": new GameText("MSA|Totalizer")
        }),
        new GamingSuperbitBase(8, <GamingSuperbitModel>{
            "description": new GameText("All_shrines_level_up_+50%_faster_than_normal"),
            "costMantissa": 5,
            "costExponent": 14,
            "name": new GameText("Shrine|Speed")
        }),
        new GamingSuperbitBase(9, <GamingSuperbitModel>{
            "description": new GameText("If_no_Prayers_equipped,_get_1/5th_bonus_of_all_prayers,_and_no_curses"),
            "costMantissa": 3,
            "costExponent": 17,
            "name": new GameText("No_more|Praying")
        }),
        new GamingSuperbitBase(10, <GamingSuperbitModel>{
            "description": new GameText("+15%_chance_for_Double_Exp_whenever_claiming_AFK_gains"),
            "costMantissa": 2,
            "costExponent": 23,
            "name": new GameText("Double|Exp")
        }),
        new GamingSuperbitBase(11, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+1%_bonus_Class_EXP_per_10_total_Waves"),
            "costMantissa": 4,
            "costExponent": 38,
            "name": new GameText("MSA|Class_EXP")
        }),
        new GamingSuperbitBase(12, <GamingSuperbitModel>{
            "description": new GameText("+1%_Library_Checkout_Speed_per_Gaming_Lv.___Total_Bonus:_+{%_Spd"),
            "costMantissa": 4,
            "costExponent": 19,
            "name": new GameText("Library|Checkouts")
        }),
        new GamingSuperbitBase(13, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+10%_bonus_Meal_Cooking_speed_per_10_total_Waves"),
            "costMantissa": 2,
            "costExponent": 20,
            "name": new GameText("MSA|Mealing")
        }),
        new GamingSuperbitBase(14, <GamingSuperbitModel>{
            "description": new GameText("All_spice_claimed,_either_manually_or_automatically,_is_worth_1.5x_more."),
            "costMantissa": 4,
            "costExponent": 25,
            "name": new GameText("Spice|Is_Nice")
        }),
        new GamingSuperbitBase(15, <GamingSuperbitModel>{
            "description": new GameText("+10_Max_HP_for_Worship_Totem_during_Tower_Defence_summon_battle"),
            "costMantissa": 4,
            "costExponent": 31,
            "name": new GameText("Worship|Totem_HPr")
        }),
        new GamingSuperbitBase(16, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+1%_bonus_Skill_Exp_per_10_total_Waves"),
            "costMantissa": 4,
            "costExponent": 41,
            "name": new GameText("MSA|Skill_EXP")
        }),
        new GamingSuperbitBase(17, <GamingSuperbitModel>{
            "description": new GameText("All_spice_claimed,_either_manually_or_automatically,_is_worth_2x_more."),
            "costMantissa": 5,
            "costExponent": 47,
            "name": new GameText("Spice|Is_Nicer")
        }),
        new GamingSuperbitBase(18, <GamingSuperbitModel>{
            "description": new GameText("+1_Max_Evolution_for_all_plants._This_one_is_250x_rarer_than_normal"),
            "costMantissa": 2,
            "costExponent": 27,
            "name": new GameText("Plant|evo")
        }),
        new GamingSuperbitBase(19, <GamingSuperbitModel>{
            "description": new GameText("Your_lowest_Leveled_character_gets_1.5x_Class_EXP"),
            "costMantissa": 4,
            "costExponent": 29,
            "name": new GameText("Noobie|Gains")
        }),
        new GamingSuperbitBase(20, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+50%_Bits_for_Gaming_per_10_total_Waves"),
            "costMantissa": 5,
            "costExponent": 33,
            "name": new GameText("MSA|Big_Bits")
        }),
        new GamingSuperbitBase(21, <GamingSuperbitModel>{
            "description": new GameText("All_atom_upgrading_is_now_10%_cheaper"),
            "costMantissa": 2,
            "costExponent": 36,
            "name": new GameText("Atom|Redux")
        }),
        new GamingSuperbitBase(22, <GamingSuperbitModel>{
            "description": new GameText("+30%_chance_for_+1_more_bubble_boosted_by_No_Bubble_Left_Behind"),
            "costMantissa": 4,
            "costExponent": 45,
            "name": new GameText("Even_Moar|Bubbles")
        }),
        new GamingSuperbitBase(23, <GamingSuperbitModel>{
            "description": new GameText("All_atoms_now_have_+10_Max_LV"),
            "costMantissa": 2,
            "costExponent": 50,
            "name": new GameText("Isotope|Discovery")
        }),
        new GamingSuperbitBase(24, <GamingSuperbitModel>{
            "description": new GameText("1.01x_Class_EXP_per_Spelunk_Discovery.___________Total_Bonus:_{x_EXP"),
            "costMantissa": 5,
            "costExponent": 51,
            "name": new GameText("Classy|Discoveries")
        }),
        new GamingSuperbitBase(25, <GamingSuperbitModel>{
            "description": new GameText("Adds_a_new_bonus_to_The_Slab:_+%_Total_Spelunking_POW"),
            "costMantissa": 2,
            "costExponent": 53,
            "name": new GameText("Slabby|Spelunking")
        }),
        new GamingSuperbitBase(26, <GamingSuperbitModel>{
            "description": new GameText("1.02x_Artifact_chance_per_Spelunk_Discovery.__________Total_Bonus:_{x"),
            "costMantissa": 6,
            "costExponent": 55,
            "name": new GameText("Artifacto|Discoveries")
        }),
        new GamingSuperbitBase(27, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+2.5%_Spelunking_POW_per_10_Waves_over_300"),
            "costMantissa": 6,
            "costExponent": 58,
            "name": new GameText("MSA|Spelunking")
        }),
        new GamingSuperbitBase(28, <GamingSuperbitModel>{
            "description": new GameText("+20%_Palette_Luck_per_Snail_LV_over_25.________Total_Bonus:_+{%_Luck"),
            "costMantissa": 6,
            "costExponent": 65,
            "name": new GameText("Lucky|Snail")
        }),
        new GamingSuperbitBase(29, <GamingSuperbitModel>{
            "description": new GameText("The_Immortal_Snail_now_has_+10_Max_LV"),
            "costMantissa": 5,
            "costExponent": 71,
            "name": new GameText("Snail|Genesis")
        }),
        new GamingSuperbitBase(30, <GamingSuperbitModel>{
            "description": new GameText("The_Immortal_Snail_now_has_+5_Max_LV"),
            "costMantissa": 3,
            "costExponent": 52,
            "name": new GameText("Snail|Omega")
        }),
        new GamingSuperbitBase(31, <GamingSuperbitModel>{
            "description": new GameText("Monument_reward_multi_increases_normally_for_+10_more_days"),
            "costMantissa": 9,
            "costExponent": 54,
            "name": new GameText("Monument|Infimulti")
        }),
        new GamingSuperbitBase(32, <GamingSuperbitModel>{
            "description": new GameText("1.05x_Collectible_chance_per_Spelunk_Discovery._______Total_Bonus:_{x"),
            "costMantissa": 8,
            "costExponent": 57,
            "name": new GameText("Jar_Jar|Collectible")
        }),
        new GamingSuperbitBase(33, <GamingSuperbitModel>{
            "description": new GameText("Collect_Ultimate_Cogs_while_there_are_5+_left_to_get_a_Jewel_Cog_(1/day)"),
            "costMantissa": 2,
            "costExponent": 59,
            "name": new GameText("Jewel|Cogs")
        }),
        new GamingSuperbitBase(34, <GamingSuperbitModel>{
            "description": new GameText("Adds_a_new_bonus_to_The_Slab:_+%_Research_EXP_gain"),
            "costMantissa": 3,
            "costExponent": 67,
            "name": new GameText("Slabby|Research")
        }),
        new GamingSuperbitBase(35, <GamingSuperbitModel>{
            "description": new GameText("+10_Max_LV_for_Equinox_upgrades"),
            "costMantissa": 4,
            "costExponent": 73,
            "name": new GameText("Equinox|Unending")
        }),
        new GamingSuperbitBase(36, <GamingSuperbitModel>{
            "description": new GameText("Can_use_Spelunking_tools_you_don't_have_enough_stamina_for"),
            "costMantissa": 6,
            "costExponent": 58,
            "name": new GameText("Any_tool|Any_time")
        }),
        new GamingSuperbitBase(37, <GamingSuperbitModel>{
            "description": new GameText("The_Squirrel_now_has_a_new_3rd_upgrade_to_spend_acorns_on"),
            "costMantissa": 7,
            "costExponent": 61,
            "name": new GameText("Squirrel|Triad")
        }),
        new GamingSuperbitBase(38, <GamingSuperbitModel>{
            "description": new GameText("+1%_Palette_Luck_per_Total_Colour_LVs.________Total_Bonus:_+{%_Luck"),
            "costMantissa": 6,
            "costExponent": 64,
            "name": new GameText("Colourful|Luck")
        }),
        new GamingSuperbitBase(39, <GamingSuperbitModel>{
            "description": new GameText("If_no_Prayers_equipped,_get_2/5th_bonus_of_all_prayers,_and_no_curses"),
            "costMantissa": 2,
            "costExponent": 69,
            "name": new GameText("Prayers|Begone")
        }),
        new GamingSuperbitBase(40, <GamingSuperbitModel>{
            "description": new GameText("The_Immortal_Snail_now_has_+10_Max_LV"),
            "costMantissa": 5,
            "costExponent": 70,
            "name": new GameText("Snail|Zenith")
        }),
        new GamingSuperbitBase(41, <GamingSuperbitModel>{
            "description": new GameText("Adds_a_new_bonus_to_slab_when_W7_Skill_3_comes_out"),
            "costMantissa": 7,
            "costExponent": 76,
            "name": new GameText("Slabby|Something")
        }),
        new GamingSuperbitBase(42, <GamingSuperbitModel>{
            "description": new GameText("+1_Palette_Colour_Slot,_and_2x_total_Palette_Luck!"),
            "costMantissa": 3,
            "costExponent": 60,
            "name": new GameText("Bigger|Palette")
        }),
        new GamingSuperbitBase(43, <GamingSuperbitModel>{
            "description": new GameText("Bolaia_studies_ALSO_adjacent_caverns,_not_just_the_selected_one!"),
            "costMantissa": 6,
            "costExponent": 63,
            "name": new GameText("Peripheral|Vision")
        }),
        new GamingSuperbitBase(44, <GamingSuperbitModel>{
            "description": new GameText("MSA_now_gives_+0.3%_Research_EXP_per_10_Waves_over_300"),
            "costMantissa": 1,
            "costExponent": 68,
            "name": new GameText("MSA|Research")
        }),
        new GamingSuperbitBase(45, <GamingSuperbitModel>{
            "description": new GameText("+3%_Palette_Luck_per_Gaming_LV_over_200._______Total_Bonus:_+{%_Luck"),
            "costMantissa": 3,
            "costExponent": 72,
            "name": new GameText("Gamer|Luck")
        }),
        new GamingSuperbitBase(46, <GamingSuperbitModel>{
            "description": new GameText("MSA_will_give_a_bonus_for_W7_skill_3_when_released..."),
            "costMantissa": 6,
            "costExponent": 74,
            "name": new GameText("MSA|Something")
        }),
        new GamingSuperbitBase(47, <GamingSuperbitModel>{
            "description": new GameText("+1_LV_for_all_Talents_per_100_Class_LV_over_500.______Total_Bonus:_+{_LV"),
            "costMantissa": 8,
            "costExponent": 78,
            "name": new GameText("Timmy|Talented")
        }),
        new GamingSuperbitBase(48, <GamingSuperbitModel>{
            "description": new GameText("+1_Max_Evolution_for_all_plants._This_is_250Kx_rarer_than_normal_evolutions"),
            "costMantissa": 1,
            "costExponent": 70,
            "name": new GameText("Plant|evo")
        }),
        new GamingSuperbitBase(49, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Peachy_Pink'_is_2x_bigger_now"),
            "costMantissa": 3,
            "costExponent": 73,
            "name": new GameText("Peachier|Peach")
        }),
        new GamingSuperbitBase(50, <GamingSuperbitModel>{
            "description": new GameText("Earn_1.50x_more_King_Tokens_to_spend_on_King_Rat's_upgrades"),
            "costMantissa": 5,
            "costExponent": 76,
            "name": new GameText("A_Kings|Ransom")
        }),
        new GamingSuperbitBase(51, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Ocean_Blue'_is_2x_bigger_now"),
            "costMantissa": 6,
            "costExponent": 79,
            "name": new GameText("Bluer|Ocean")
        }),
        new GamingSuperbitBase(52, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Red_Orange'_is_2x_bigger_now"),
            "costMantissa": 8,
            "costExponent": 83,
            "name": new GameText("Redder|Orange")
        }),
        new GamingSuperbitBase(53, <GamingSuperbitModel>{
            "description": new GameText("If_no_Prayers_equipped,_get_3/5th_bonus_of_all_prayers,_and_no_curses"),
            "costMantissa": 4,
            "costExponent": 87,
            "name": new GameText("Prayers|Aint_Meta")
        }),
        new GamingSuperbitBase(54, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Offwhite'_is_2x_bigger_now"),
            "costMantissa": 2,
            "costExponent": 72,
            "name": new GameText("Further|Offcolour")
        }),
        new GamingSuperbitBase(55, <GamingSuperbitModel>{
            "description": new GameText("+2%_Megacrop_chance_per_Farming_LV_over_300__Total_Bonus:_{x_Chance"),
            "costMantissa": 6,
            "costExponent": 77,
            "name": new GameText("Mo_Stickers|Mo_Bonusers")
        }),
        new GamingSuperbitBase(56, <GamingSuperbitModel>{
            "description": new GameText("Adds_a_new_Bits_Gain_multi_based_on_best_Log_Minigame_highscore"),
            "costMantissa": 1,
            "costExponent": 84,
            "name": new GameText("Pro_Log|Flipper")
        }),
        new GamingSuperbitBase(57, <GamingSuperbitModel>{
            "description": new GameText("+1_Max_Evolution_for_all_plants._This_is_10Mx_rarer_than_normal_evolutions"),
            "costMantissa": 8,
            "costExponent": 86,
            "name": new GameText("Plant|evo")
        }),
        new GamingSuperbitBase(58, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Neon_Tree'_is_2x_bigger_now"),
            "costMantissa": 5,
            "costExponent": 90,
            "name": new GameText("Everybody|Talks")
        }),
        new GamingSuperbitBase(59, <GamingSuperbitModel>{
            "description": new GameText("All_the_'2x_Palette_bonus_from_specific_colours'_upgrades_now_give_2.5x"),
            "costMantissa": 4,
            "costExponent": 93,
            "name": new GameText("Colourier|Colours")
        }),
        new GamingSuperbitBase(60, <GamingSuperbitModel>{
            "description": new GameText("Boosts_odds_of_finding_one_of_King_Rat's_Crowns_by_1.50x"),
            "costMantissa": 9,
            "costExponent": 75,
            "name": new GameText("Royal|Flora")
        }),
        new GamingSuperbitBase(61, <GamingSuperbitModel>{
            "description": new GameText("The_Palette_bonus_from_'Babby_Blue'_is_2x_bigger_now"),
            "costMantissa": 1,
            "costExponent": 86,
            "name": new GameText("Babbiest|Blue")
        }),
        new GamingSuperbitBase(62, <GamingSuperbitModel>{
            "description": new GameText("All_Farming_Stickers_give_1.20x_higher_bonuses_now_and_forever"),
            "costMantissa": 1,
            "costExponent": 92,
            "name": new GameText("Bettah|Stickahs")
        }),
        new GamingSuperbitBase(63, <GamingSuperbitModel>{
            "description": new GameText("1.10x_Class_EXP_for_all_players"),
            "costMantissa": 3,
            "costExponent": 96,
            "name": new GameText("Experienced|Gamer")
        }),
        new GamingSuperbitBase(64, <GamingSuperbitModel>{
            "description": new GameText("1.10x_Damage_Multi_for_all_players,_unaffected_by_DMG_scaling"),
            "costMantissa": 7,
            "costExponent": 98,
            "name": new GameText("Destructive|Gamer")
        }),
        new GamingSuperbitBase(65, <GamingSuperbitModel>{
            "description": new GameText("1.30x_Palette_Luck,_straight_up_multiplier_for_your_colouring_needs"),
            "costMantissa": 1,
            "costExponent": 100,
            "name": new GameText("Artistic|Gamer")
        }),
        new GamingSuperbitBase(66, <GamingSuperbitModel>{
            "description": new GameText("Opponents_in_Mr._Minehead's_Depth_Charge_always_have_1_less_mine."),
            "costMantissa": 1,
            "costExponent": 80,
            "name": new GameText("Less|Charge")
        }),
        new GamingSuperbitBase(67, <GamingSuperbitModel>{
            "description": new GameText("Your_sushi_generate_+100%_more_Bucks_at_the_Sushi_Station!"),
            "costMantissa": 2,
            "costExponent": 89,
            "name": new GameText("Small|Gratuity")
        }),
        new GamingSuperbitBase(68, <GamingSuperbitModel>{
            "description": new GameText("Boosts_your_Cooking_Mastery_EXP_gain_rate_by_1.40x"),
            "costMantissa": 4,
            "costExponent": 100,
            "name": new GameText("Cooking|Master")
        }),
        new GamingSuperbitBase(69, <GamingSuperbitModel>{
            "description": new GameText("1.25x_hourly_Lumi_Gains_for_the_Menagerie"),
            "costMantissa": 5,
            "costExponent": 108,
            "name": new GameText("Lumi|Gainz")
        }),
        new GamingSuperbitBase(70, <GamingSuperbitModel>{
            "description": new GameText("Aint_no_way_I'm_lettin'_ya_buy_this_here_upgrade,_no_way_no_how."),
            "costMantissa": 2,
            "costExponent": 150,
            "name": new GameText("No|Way")
        }),
        new GamingSuperbitBase(71, <GamingSuperbitModel>{
            "description": new GameText("Yea,_what_he_said."),
            "costMantissa": 2,
            "costExponent": 150,
            "name": new GameText("No|How")
        })    
]
}
