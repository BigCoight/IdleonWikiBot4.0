import { DreamUpgradeModel } from '../model/dreamUpgradeModel';
import { GameText } from '../model/gameText';

export class DreamUpgradeBase { constructor(public index: number, public data: DreamUpgradeModel) { } }



export const initDreamUpgradeRepo = () => {
    return [    
        new DreamUpgradeBase(0, <DreamUpgradeModel>{
            "name": new GameText("Equinox_Dreams"),
            "upgrade": new GameText("Unlocks_a_Dream_cloud_through_which_you_can_complete_challenges._@_More_clouds_allows_you_to_see_more_challenges_at_once"),
            "x1": 5,
            "x2": 0
        }),
        new DreamUpgradeBase(1, <DreamUpgradeModel>{
            "name": new GameText("Equinox_Resources"),
            "upgrade": new GameText("Unlocks_a_new_resource_to_gather_right_here_in_the_equinox._@_Each_one_has_it's_own_Vial_in_Alchemy,_but_no_card"),
            "x1": 4,
            "x2": 0
        }),
        new DreamUpgradeBase(2, <DreamUpgradeModel>{
            "name": new GameText("Shades_of_K"),
            "upgrade": new GameText("Adds_another_choice_at_the_end_of_each_Killroy_Run_to_invest_into"),
            "x1": 3,
            "x2": 0
        }),
        new DreamUpgradeBase(3, <DreamUpgradeModel>{
            "name": new GameText("Liquidvestment"),
            "upgrade": new GameText("If_liquid_is_full,_{9%_of_excess_liquid_generated_will_be_invested_into_CAP/RATE_upgrades._@___@_Total_Bonus:_{}%_Excess_invested"),
            "x1": 4,
            "x2": 9
        }),
        new DreamUpgradeBase(4, <DreamUpgradeModel>{
            "name": new GameText("Matching_Scims"),
            "upgrade": new GameText("{10%_Damage._This_is_its_own_multiplier,_so_it's_EXTRA_powerful!_@___@_Total_Bonus:_{}%_DMG"),
            "x1": 8,
            "x2": 10
        }),
        new DreamUpgradeBase(5, <DreamUpgradeModel>{
            "name": new GameText("Slow_Roast_Wiz"),
            "upgrade": new GameText("{1%_tower_dmg_every_second_for_all_towers_in_worship,_resets_when_a_new_wave_starts._Only_starts_working_after_10_seconds_@___@_Total_Bonus:_{}%_DMG"),
            "x1": 5,
            "x2": 1
        }),
        new DreamUpgradeBase(6, <DreamUpgradeModel>{
            "name": new GameText("Laboratory_Fuse"),
            "upgrade": new GameText("{1_px_longer_connection_range_for_all_Lab_bonuses_and_jewels,_unless_they_state_otherwise_@___@_Total_Bonus:_{}_Px_range"),
            "x1": 10,
            "x2": 1
        }),
        new DreamUpgradeBase(7, <DreamUpgradeModel>{
            "name": new GameText("Metal_Detector"),
            "upgrade": new GameText("{1%_nugget_size_for_each_nugget_you_dig_up_that_isn't_a_new_biggest_nug._Once_you_do_eventually_dig_up_a_new_best,_this_bonus_resets._@___@_Total_Bonus:_{}%_Nug_Size_per_small_nug"),
            "x1": 6,
            "x2": 1
        }),
        new DreamUpgradeBase(8, <DreamUpgradeModel>{
            "name": new GameText("Faux_Jewels"),
            "upgrade": new GameText("{5%_Drop_Rate._This_is_additive,_so_it's_great_but_not_THAT_great._DR_is_DR_though_right?_@___@_Total_Bonus:_{}%_Drop"),
            "x1": 6,
            "x2": 5
        }),
        new DreamUpgradeBase(9, <DreamUpgradeModel>{
            "name": new GameText("Food_Lust"),
            "upgrade": new GameText("Defeating_a_Random_Event_boss_lowers_Meal_upgrade_cost_by_-20%._Stacks_up_to_}_times._Resets_when_meal_is_upgraded._@___@_(For_the_number_ppl_out_there,_this_is_0.80x_cost_per_stack)"),
            "x1": 10,
            "x2": 1
        }),
        new DreamUpgradeBase(10, <DreamUpgradeModel>{
            "name": new GameText("Equinox_Symbols"),
            "upgrade": new GameText("{1_all_talent_LVs,_as_long_as_they_have_a_single_point_invested_@___@_Total_Bonus:_{}_All_Talent_LVs"),
            "x1": 5,
            "x2": 1
        }),
        new DreamUpgradeBase(11, <DreamUpgradeModel>{
            "name": new GameText("Voter_Rights"),
            "upgrade": new GameText("{1%_higher_Ballot_Bonus_from_the_voter_slime_in_World_2_town._This_boosts_the_bonus_that_players_vote_for_each_week!"),
            "x1": 15,
            "x2": 1
        }),
        new DreamUpgradeBase(12, <DreamUpgradeModel>{
            "name": new GameText("Nonstop_Studies"),
            "upgrade": new GameText("{3%_Research_EXP._This_is_its_own_multiplier,_so_it's_EXTRA_powerful!_@___@_Total_Bonus:_{}%_Research_EXP_gain"),
            "x1": 10,
            "x2": 3
        }),
        new DreamUpgradeBase(13, <DreamUpgradeModel>{
            "name": new GameText("Hmm..."),
            "upgrade": new GameText("Huh..."),
            "x1": 2,
            "x2": undefined
        })    
]
}
