import { EquinoxUpgradeModel } from '../model/equinoxUpgradeModel';
import { GameText } from '../model/gameText';

export class EquinoxUpgradeBase { constructor(public index: number, public data: EquinoxUpgradeModel) { } }



export const initEquinoxUpgradeRepo = () => {
    return [    
        new EquinoxUpgradeBase(0, <EquinoxUpgradeModel>{
            "name": new GameText("Equinox_Dreams"),
            "upgrade": new GameText("Unlocks_a_Dream_cloud_through_which_you_can_complete_challenges._@_More_clouds_allows_you_to_see_more_challenges_at_once"),
            "maxLevel": 5,
            "bonusPerLevel": 0,
            "maxClouds": [],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(1, <EquinoxUpgradeModel>{
            "name": new GameText("Equinox_Resources"),
            "upgrade": new GameText("Unlocks_a_new_resource_to_gather_right_here_in_the_equinox._@_Each_one_has_it's_own_Vial_in_Alchemy,_but_no_card"),
            "maxLevel": 4,
            "bonusPerLevel": 0,
            "maxClouds": [],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(2, <EquinoxUpgradeModel>{
            "name": new GameText("Shades_of_K"),
            "upgrade": new GameText("Adds_another_choice_at_the_end_of_each_Killroy_Run_to_invest_into"),
            "maxLevel": 3,
            "bonusPerLevel": 0,
            "maxClouds": [],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(3, <EquinoxUpgradeModel>{
            "name": new GameText("Liquidvestment"),
            "upgrade": new GameText("If_liquid_is_full,_{9%_of_excess_liquid_generated_will_be_invested_into_CAP/RATE_upgrades._@___@_Total_Bonus:_{}%_Excess_invested"),
            "maxLevel": 4,
            "bonusPerLevel": 9,
            "maxClouds": [
                [
                    7,
                    3
                ],
                [
                    16,
                    4
                ]
            ],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(4, <EquinoxUpgradeModel>{
            "name": new GameText("Matching_Scims"),
            "upgrade": new GameText("{10%_Damage._This_is_its_own_multiplier,_so_it's_EXTRA_powerful!_@___@_Total_Bonus:_{}%_DMG"),
            "maxLevel": 8,
            "bonusPerLevel": 10,
            "maxClouds": [
                [
                    13,
                    5
                ],
                [
                    19,
                    10
                ],
                [
                    35,
                    10
                ],
                [
                    40,
                    10
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(5, <EquinoxUpgradeModel>{
            "name": new GameText("Slow_Roast_Wiz"),
            "upgrade": new GameText("{1%_tower_dmg_every_second_for_all_towers_in_worship,_resets_when_a_new_wave_starts._Only_starts_working_after_10_seconds_@___@_Total_Bonus:_{}%_DMG"),
            "maxLevel": 5,
            "bonusPerLevel": 1,
            "maxClouds": [
                [
                    33,
                    6
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(6, <EquinoxUpgradeModel>{
            "name": new GameText("Laboratory_Fuse"),
            "upgrade": new GameText("{1_px_longer_connection_range_for_all_Lab_bonuses_and_jewels,_unless_they_state_otherwise_@___@_Total_Bonus:_{}_Px_range"),
            "maxLevel": 10,
            "bonusPerLevel": 1,
            "maxClouds": [],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(7, <EquinoxUpgradeModel>{
            "name": new GameText("Metal_Detector"),
            "upgrade": new GameText("{1%_nugget_size_for_each_nugget_you_dig_up_that_isn't_a_new_biggest_nug._Once_you_do_eventually_dig_up_a_new_best,_this_bonus_resets._@___@_Total_Bonus:_{}%_Nug_Size_per_small_nug"),
            "maxLevel": 6,
            "bonusPerLevel": 1,
            "maxClouds": [],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(8, <EquinoxUpgradeModel>{
            "name": new GameText("Faux_Jewels"),
            "upgrade": new GameText("{5%_Drop_Rate._This_is_additive,_so_it's_great_but_not_THAT_great._DR_is_DR_though_right?_@___@_Total_Bonus:_{}%_Drop"),
            "maxLevel": 6,
            "bonusPerLevel": 5,
            "maxClouds": [
                [
                    22,
                    5
                ],
                [
                    27,
                    10
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(9, <EquinoxUpgradeModel>{
            "name": new GameText("Food_Lust"),
            "upgrade": new GameText("Defeating_a_Random_Event_boss_lowers_Meal_upgrade_cost_by_-20%._Stacks_up_to_}_times._Resets_when_meal_is_upgraded._@___@_(For_the_number_ppl_out_there,_this_is_0.80x_cost_per_stack)"),
            "maxLevel": 10,
            "bonusPerLevel": 1,
            "maxClouds": [
                [
                    26,
                    4
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(10, <EquinoxUpgradeModel>{
            "name": new GameText("Equinox_Symbols"),
            "upgrade": new GameText("{1_all_talent_LVs,_as_long_as_they_have_a_single_point_invested_@___@_Total_Bonus:_{}_All_Talent_LVs"),
            "maxLevel": 5,
            "bonusPerLevel": 1,
            "maxClouds": [
                [
                    31,
                    4
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(11, <EquinoxUpgradeModel>{
            "name": new GameText("Voter_Rights"),
            "upgrade": new GameText("{1%_higher_Ballot_Bonus_from_the_voter_slime_in_World_2_town._This_boosts_the_bonus_that_players_vote_for_each_week!"),
            "maxLevel": 15,
            "bonusPerLevel": 1,
            "maxClouds": [
                [
                    36,
                    15
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": [
                35,
                10
            ]
        }),
        new EquinoxUpgradeBase(12, <EquinoxUpgradeModel>{
            "name": new GameText("Nonstop_Studies"),
            "upgrade": new GameText("{3%_Research_EXP._This_is_its_own_multiplier,_so_it's_EXTRA_powerful!_@___@_Total_Bonus:_{}%_Research_EXP_gain"),
            "maxLevel": 10,
            "bonusPerLevel": 3,
            "maxClouds": [
                [
                    38,
                    5
                ],
                [
                    43,
                    5
                ],
                [
                    44,
                    5
                ],
                [
                    48,
                    5
                ],
                [
                    51,
                    5
                ],
                [
                    56,
                    5
                ],
                [
                    59,
                    6
                ],
                [
                    62,
                    6
                ],
                [
                    65,
                    7
                ],
                [
                    76,
                    8
                ]
            ],
            "maxWinBonus": 24,
            "maxSuperBit": undefined
        }),
        new EquinoxUpgradeBase(13, <EquinoxUpgradeModel>{
            "name": new GameText("Hmm..."),
            "upgrade": new GameText("Huh..."),
            "maxLevel": 2,
            "bonusPerLevel": undefined,
            "maxClouds": [],
            "maxWinBonus": undefined,
            "maxSuperBit": undefined
        })    
]
}
