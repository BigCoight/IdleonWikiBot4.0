import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { MajikRowModel } from '../model/majikRowModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class MajikRowBase { constructor(public index: number, public data: MajikRowModel) { } }



export const initMajik = () => {
    return [    
        new MajikRowBase(0, <MajikRowModel>{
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
            "group": 0,
            "index": 0,
            "bonusPerLevel": 25,
            "name": new GameText("Monumental_Vibes"),
            "description": new GameText("All_of_your_Monument_Bonuses_are_}x_higher!_9_out_of_10_monument_enjoyers_recommend_this_bonus!"),
            "enhanceMaxLevel": 3,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(1, <MajikRowModel>{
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
            "group": 0,
            "index": 1,
            "bonusPerLevel": 1,
            "name": new GameText("String_is_Strung"),
            "description": new GameText("Adds_{_more_string_to_your_harp,_cluck_it_with_pride!_Err,_pluck_it._I'm_not_a_chicken_that_was_just_a_typo!!"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    0,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(2, <MajikRowModel>{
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
            "group": 0,
            "index": 2,
            "bonusPerLevel": 30,
            "name": new GameText("Wishy_Washy"),
            "description": new GameText("+{%_chance_to_get_an_additional_Wish_every_day_at_the_Lamp!"),
            "enhanceMaxLevel": 2,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    0,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(3, <MajikRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 35,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 3,
            "bonusPerLevel": 35,
            "name": new GameText("Rupies_Everywhere"),
            "description": new GameText("Increases_the_chance_for_jars_to_have_multiple_rupies_by_+{%"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    0,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(4, <MajikRowModel>{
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
            "group": 0,
            "index": 4,
            "bonusPerLevel": 1,
            "name": new GameText("Profoun-tain"),
            "description": new GameText("Each_level_gives_+1_Max_Coin_Stack_size,_1.25x_all_coins_value,_and_1.10x_Marble_rate_for_The_Fountain_cave!"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    0,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(5, <MajikRowModel>{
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
            "group": 0,
            "index": 5,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(6, <MajikRowModel>{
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
            "group": 0,
            "index": 6,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(7, <MajikRowModel>{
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
            "group": 0,
            "index": 7,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(8, <MajikRowModel>{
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
            "group": 0,
            "index": 8,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(9, <MajikRowModel>{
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
            "group": 1,
            "index": 0,
            "bonusPerLevel": 30,
            "name": new GameText("Opal_Enthusiasm"),
            "description": new GameText("Every_10th_opal_invested_in_a_villager_boosts_their_own_exp_gain_by_+{%"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(10, <MajikRowModel>{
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
            "group": 1,
            "index": 1,
            "bonusPerLevel": 1,
            "name": new GameText("Contented_Creator"),
            "description": new GameText("+{%_villager_exp_gain_per_schematic_created._@_Total_Bonus:_+|%"),
            "enhanceMaxLevel": 3,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(11, <MajikRowModel>{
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
            "group": 1,
            "index": 2,
            "bonusPerLevel": 10,
            "name": new GameText("Cosmo,_Enhance!"),
            "description": new GameText("You_can_now_enhance_conjuror_bonuses!_Also,_uh,_+{%_villager_exp_gain,_why_not?"),
            "enhanceMaxLevel": 2,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(12, <MajikRowModel>{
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
            "group": 1,
            "index": 3,
            "bonusPerLevel": 25,
            "name": new GameText("Lengthmeister"),
            "description": new GameText("All_measurement_bonuses_are_}x_higher!_Inchredible!_Meterrific!_Footastic!_Yards!!!!"),
            "enhanceMaxLevel": 3,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(13, <MajikRowModel>{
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
            "group": 1,
            "index": 4,
            "bonusPerLevel": 20,
            "name": new GameText("Study_All_Nighter"),
            "description": new GameText("+{%_Study_Rate_for_Bolaia!"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(14, <MajikRowModel>{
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
            "group": 1,
            "index": 5,
            "bonusPerLevel": 2,
            "name": new GameText("Equal_Spread"),
            "description": new GameText("+{%_villager_exp_per_5_opals_invested_in_the_villager_with_the_LEAST_opals!_@_Total_Bonus:_+$%"),
            "enhanceMaxLevel": 3,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    1,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(15, <MajikRowModel>{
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
            "group": 1,
            "index": 6,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Don't_conjure_this..._it_does_nothing_yet!_Wait_for_future_updates,_where_this_bonus_and_more_will_be_added!"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(16, <MajikRowModel>{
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
            "group": 1,
            "index": 7,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(17, <MajikRowModel>{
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
            "group": 1,
            "index": 8,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(18, <MajikRowModel>{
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
            "group": 1,
            "index": 9,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(19, <MajikRowModel>{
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
            "group": 1,
            "index": 10,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(20, <MajikRowModel>{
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
            "group": 1,
            "index": 11,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(21, <MajikRowModel>{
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
            "group": 2,
            "index": 0,
            "bonusPerLevel": 1,
            "name": new GameText("Pocket_Divinity"),
            "description": new GameText("Get_the_link_bonuses_from_this_god:_@_Y_@_Z"),
            "enhanceMaxLevel": 1,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(22, <MajikRowModel>{
            "bonusCurve": {
                "kind": "power",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 1,
            "bonusPerLevel": 2,
            "name": new GameText("Beeg_Beeg_Forge"),
            "description": new GameText("Increase_the_forge_capacity_by_{x"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(23, <MajikRowModel>{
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
            "group": 2,
            "index": 2,
            "bonusPerLevel": 100,
            "name": new GameText("Resource_Bursting"),
            "description": new GameText("Increase_the_max_Multi-Ore_by_{%_but_not_just_for_ore..._for_ALL_resources!_Multi-fish,_Multi-everything!"),
            "enhanceMaxLevel": 2,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(24, <MajikRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 3,
            "bonusPerLevel": 6,
            "name": new GameText("Voter_Integrity"),
            "description": new GameText("Get_+{%_Ballot_Box_bonus_multiplier!_This_way_you_can_be_even_MORE_emotionally_invested_in_the_vote_outcome!"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(25, <MajikRowModel>{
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
            "group": 2,
            "index": 4,
            "bonusPerLevel": 75,
            "name": new GameText("Weapon_Relevancy"),
            "description": new GameText("The_effect_Weapon_Power_has_on_DMG_is_{%_higher."),
            "enhanceMaxLevel": 3,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(26, <MajikRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 5,
            "bonusPerLevel": 12,
            "name": new GameText("Equinox_Maxim"),
            "description": new GameText("Increases_the_Equinox_Bar_Fill_Rate_by_a_multiplicative_+{%"),
            "enhanceMaxLevel": 4,
            "bonus": {
                "fact": "majik_rules",
                "rule": "CosmoBonusQTY",
                "arguments": [
                    2,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new MajikRowBase(27, <MajikRowModel>{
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
            "group": 2,
            "index": 6,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Don't_conjure_this..._it_does_nothing_yet!_Wait_for_future_updates,_where_this_bonus_and_more_will_be_added!"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(28, <MajikRowModel>{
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
            "group": 2,
            "index": 7,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(29, <MajikRowModel>{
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
            "group": 2,
            "index": 8,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(30, <MajikRowModel>{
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
            "group": 2,
            "index": 9,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(31, <MajikRowModel>{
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
            "group": 2,
            "index": 10,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        }),
        new MajikRowBase(32, <MajikRowModel>{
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
            "group": 2,
            "index": 11,
            "bonusPerLevel": 10,
            "name": new GameText("Confused_Bonus"),
            "description": new GameText("Who_am_I_to_tell_you_what_bonus_I_give?"),
            "enhanceMaxLevel": 1,
            "bonus": undefined
        })    
]
}
