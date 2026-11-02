import { ComponentKindEnum } from '../enum/componentKindEnum';
import { AlchemyBubbleModel } from '../model/alchemyBubbleModel';
import { ComponentModel } from '../model/componentModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class AlchemyBubbleBase { constructor(public index: number, public data: AlchemyBubbleModel) { } }



export const initAlchemyBubbleRepo = () => {
    return [    
        new AlchemyBubbleBase(0, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 0,
            "name": new GameText("ROID_RAGIN"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Total_STR_for_all_players,_always."),
            "bonusKey": "TotalSTR",
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(1, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 1,
            "name": new GameText("WARRIORS_RULE"),
            "scaling": {
                "func": "decayMulti",
                "x1": 2,
                "x2": 50
            },
            "description": new GameText("All_Orange_Passive_Bubbles,_which_are_the_smaller_sized_ones,_give_a_{x_higher_bonus_to_your_warrior-based_classes."),
            "bonusKey": "Opassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(2, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 2,
            "name": new GameText("HEARTY_DIGGY"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "description": new GameText("+{%_mining_efficiency_per_power_of_10_max_HP_that_your_character_has._The_perfect_bonus_for_miners_with_infinite_HP!"),
            "bonusKey": "MinEff",
            "requirements": [
                {
                    "item": "JungleTree",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(3, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 23.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 3,
            "name": new GameText("WYOMING_BLOOD"),
            "scaling": {
                "func": "bigBase",
                "x1": 23.5,
                "x2": 1.5
            },
            "description": new GameText("+{%_chance_for_Multiple_Ores_while_Mining,_and_the_max_is_now_300%,_not_100%._Big_bubbles_like_this_must_be_equipped_to_give_bonus."),
            "bonusKey": "MiningACTIVE",
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(4, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 4,
            "name": new GameText("REELY_SMART"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 80
            },
            "description": new GameText("+{%_Mining_and_Fishing_EXP_gain._Y'know_what,_I'll_even_DOUBLE_that_bonus_for_whichever_skill_has_the_lower_level!"),
            "bonusKey": "MinFishEXP",
            "requirements": [
                {
                    "item": "CraftMat6",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(5, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 5,
            "name": new GameText("BIG_MEATY_CLAWS"),
            "scaling": {
                "func": "addDECAY",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("Increases_base_damage_by_+$._This_bonus_increases_based_on_how_much_Max_HP_you_have_above_250."),
            "bonusKey": "bdmgHP",
            "requirements": [
                {
                    "item": "DesertB2",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(6, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 23.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 6,
            "name": new GameText("SPLOOSH_SPLOOSH"),
            "scaling": {
                "func": "bigBase",
                "x1": 23.5,
                "x2": 1.5
            },
            "description": new GameText("Multi-Fish_fishing_chance_is_increased_by_+{%,_and_your_max_Multi-Fish_chance_is_300%_instead_of_100%."),
            "bonusKey": "FishingACTIVE",
            "requirements": [
                {
                    "item": "Fish2",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(7, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 65,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 7,
            "name": new GameText("STRONK_TOOLS"),
            "scaling": {
                "func": "decay",
                "x1": 65,
                "x2": 70
            },
            "description": new GameText("The_following_tools_give_+{%_more_skilling_Power_than_normal:_$"),
            "bonusKey": "ToolW",
            "requirements": [
                {
                    "item": "Plat",
                    "quantity": 60,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(8, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 8,
            "name": new GameText("FMJ"),
            "scaling": {
                "func": "addDECAY",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{%_more_defence_from_Equipment._Also,_+1_base_Def_per_Class_LV,_up_to_+{."),
            "bonusKey": "DefPct",
            "requirements": [
                {
                    "item": "Bug4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(9, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 9,
            "name": new GameText("BAPPITY_BOOPITY"),
            "scaling": {
                "func": "decay",
                "x1": 35,
                "x2": 100
            },
            "description": new GameText("+{%_critical_Damage._Badabing,_badaboom!_Or_in_Italian,_Babadabinga,_babadaboomahh!"),
            "bonusKey": "critDMG",
            "requirements": [
                {
                    "item": "CraftMat8",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(10, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 10,
            "name": new GameText("BRITTLEY_SPEARS"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "description": new GameText("+{%_Total_damage._This_multiplies_with_other_damage_bonuses,_but_adds_with_the_other_'+%_Total_Damage'_bubbles."),
            "bonusKey": "pctDmg1",
            "requirements": [
                {
                    "item": "Critter1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(11, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 11,
            "name": new GameText("CALL_ME_BOB"),
            "scaling": {
                "func": "bigBase",
                "x1": 25,
                "x2": 2.5
            },
            "description": new GameText("+{%_Construction_EXP_Gain._Also_gives_+50%_Bug-Fixing_speed_if_your_username_is_LavaFlame2."),
            "bonusKey": "conEXPACTIVE",
            "requirements": [
                {
                    "item": "SnowA3",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(12, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 12,
            "name": new GameText("CARPENTER"),
            "scaling": {
                "func": "decay",
                "x1": 5,
                "x2": 50
            },
            "description": new GameText("+{%_Build_Speed_per_Construction_Level._Not_affected_by_'Warriors_Rule'_bubble."),
            "bonusKey": "Construction",
            "requirements": [
                {
                    "item": "Refinery2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(13, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 13,
            "name": new GameText("BUFF_BOI_TALENT"),
            "scaling": {
                "func": "bigBase",
                "x1": 5,
                "x2": 1
            },
            "description": new GameText("+{_Talent_Points_for_EACH_tab!_But_it's_just_for_warriors,_don't_tell_the_other_classes!!_NOTE:_Doesn't_affect_Master_Class"),
            "bonusKey": "TalWarrior",
            "requirements": [
                {
                    "item": "Critter4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(14, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 12,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 14,
            "name": new GameText("ORANGE_BARGAIN"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 12
            },
            "description": new GameText("The_material_costs_of_ALL_orange_bubbles_are_{%_lower"),
            "bonusKey": "BubbleCostOr",
            "requirements": [
                {
                    "item": "Soul4",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(15, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 18,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 15,
            "name": new GameText("PENNY_OF_STRENGTH"),
            "scaling": {
                "func": "decay",
                "x1": 18,
                "x2": 30
            },
            "description": new GameText("+{%_Cash_from_Monsters_for_every_250_STR._The_pennies_reflect_your_strength_in_themselves,_thus_making_them_more_valuable!"),
            "bonusKey": "CashSTR",
            "requirements": [
                {
                    "item": "Fish5",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(16, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.4,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 16,
            "name": new GameText("MULTORANGE"),
            "scaling": {
                "func": "decayMulti",
                "x1": 1.4,
                "x2": 30
            },
            "description": new GameText("The_following_orange_bubbles_give_{x_higher_bonus_than_displayed:_1st,_3rd,_5th,_8th,_15th"),
            "bonusKey": "MultiOr",
            "requirements": [
                {
                    "item": "GalaxyA3",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(17, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 17,
            "name": new GameText("DREAM_OF_IRONFISH"),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 30
            },
            "description": new GameText("+{%_Mining_and_Fishing_AFK_GAINS_rate._Wow,_how_bias_can_you_get..._giving_the_warrior's_bubble_TWO_afk_gain_bonuses."),
            "bonusKey": "MinFshAFK",
            "requirements": [
                {
                    "item": "CraftMat13",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(18, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 18,
            "name": new GameText("SHIMMERON"),
            "scaling": {
                "func": "decay",
                "x1": 80,
                "x2": 40
            },
            "description": new GameText("+{%_Gold_Food_Effect._Go_on,_its_ok,_I_won't_be_offended._No_seriously,_go_upgrade_something_else,_I_know_I'm_not_a_good_upgrade..."),
            "bonusKey": "GFoodz",
            "requirements": [
                {
                    "item": "CraftMat14",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(19, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 19,
            "name": new GameText("BITE_BUT_NOT_CHEW"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 40
            },
            "description": new GameText("+{%_Food_Non-Consume_chance._Also,_if_your_capped_Non-Consume_chance_happens_to_be_98%,_this_changes_it_to_99%!"),
            "bonusKey": "nonFoodACTIVE",
            "requirements": [
                {
                    "item": "GalaxyC4",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(20, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 20,
            "name": new GameText("SPEAR_POWAH"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "description": new GameText("+{%_more_Weapon_Power_from_your_weapon,_but_only_if_its_a_Spear!"),
            "bonusKey": "W1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(21, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 21,
            "name": new GameText("SLABI_OREFISH"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Mining_and_Fishing_Power_per_100_items_found,_shown_on_The_Slab!"),
            "bonusKey": "W2",
            "requirements": [
                {
                    "item": "Soul6",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(22, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 22,
            "name": new GameText("GAMER_AT_HEART"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 60
            },
            "description": new GameText("When_claiming_AFK_Gains,_+{%_chance_to_gain_an_equal_amount_of_time_for_Gaming_progress!"),
            "bonusKey": "W3ACTIVE",
            "requirements": [
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(23, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 23,
            "name": new GameText("SLABI_STRENGTH"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 60
            },
            "description": new GameText("+{_Base_STR_per_100_items_found,_shown_on_The_Slab!"),
            "bonusKey": "W4",
            "requirements": [
                {
                    "item": "LavaB3b",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(24, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 23,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 24,
            "name": new GameText("POWER_TRIONE"),
            "scaling": {
                "func": "decay",
                "x1": 23,
                "x2": 50
            },
            "description": new GameText("+{%_Total_Damage_per_250_STR,_but_only_for_warriors!_No_triple_dipping_into_AGI_and_WIS!_Also_this,_but_for_beginners_with_LUK!"),
            "bonusKey": "W5",
            "requirements": [
                {
                    "item": "20",
                    "quantity": 150,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(25, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 25,
            "name": new GameText("FARQUAD_FORCE"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 60
            },
            "description": new GameText("The_effect_STR_has_on_Damage_is_increased_by_+{%"),
            "bonusKey": "W6",
            "requirements": [
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(26, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 26,
            "name": new GameText("ENDGAME_EFF_I"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Mining_and_Fishing_Power._This_bonus_increases_based_on_every_10_Class_LVs_you_are_above_500."),
            "bonusKey": "W7",
            "requirements": [
                {
                    "item": "SpiA2b",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(27, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.5,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 27,
            "name": new GameText("TOME_STRENGTH"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            },
            "description": new GameText("+{%_STR_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "bonusKey": "W8",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(28, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 28,
            "name": new GameText("ESSENCE_BOOST"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 60
            },
            "description": new GameText("+{%_Red_Essence_Gain,_this_bonus_increases_based_on_the_total_level_of_ALL_your_warriors!"),
            "bonusKey": "W9AllCharz",
            "requirements": [
                {
                    "item": "Tree13",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(29, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 29,
            "name": new GameText("CROP_CHAPTER"),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 50
            },
            "description": new GameText("+{%_Crop_Evolution_chance_for_every_2000_Tome_Completion_Points_above_5000."),
            "bonusKey": "W10AllCharz",
            "requirements": [
                {
                    "item": "4",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(30, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 130,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 30,
            "name": new GameText("DOUBLE_PAGEY"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 130
            },
            "description": new GameText("+{%_Multi_Page_chance_for_active_Spelunking!_Now_you_can_not_read_things_TWICE_as_much!!_Who_am_I_even_talking_to!!!"),
            "bonusKey": "W11",
            "requirements": [
                {
                    "item": "w7A1",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(31, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4000,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 31,
            "name": new GameText("DMG_OF_THE_SUN"),
            "scaling": {
                "func": "decay",
                "x1": 4000,
                "x2": 300
            },
            "description": new GameText("+{%_Total_Damage._This_is_additive,_so_the_better_you_are_the_less_you'll_even_notice_this_bonus."),
            "bonusKey": "W12",
            "requirements": [
                {
                    "item": "W7item0",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(32, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 32,
            "name": new GameText("BONE_BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 200,
                "x2": 500
            },
            "description": new GameText("+{%_Extra_Dust_for_Deathbringers._Wait_I_meant_Bones,_since_Dust_is_for_Arcane_Cultists._Wait_I_meant_Windwalkers."),
            "bonusKey": "W13",
            "requirements": [
                {
                    "item": "Bug15",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(33, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 33,
            "name": new GameText("ROYAL_RICHES"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 40
            },
            "description": new GameText("+{%_Resource_Collection_Rate_for_all_of_your_Royal_Guardian's_Outposts"),
            "bonusKey": "W14",
            "requirements": [
                {
                    "item": "w7B2",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(34, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Power Cauldron",
            "index": 34,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "W15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 50000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(35, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 0,
            "name": new GameText("SWIFT_STEPPIN"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Total_AGI_for_all_players,_always."),
            "bonusKey": "TotalAGI",
            "requirements": [
                {
                    "item": "DesertA1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(36, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 1,
            "name": new GameText("ARCHER_OR_BUST"),
            "scaling": {
                "func": "decayMulti",
                "x1": 2,
                "x2": 50
            },
            "description": new GameText("All_Green_Passive_Bonuses,_which_are_the_smaller_sized_ones,_give_{x_more_bonuses_to_your_archer-based_characters."),
            "bonusKey": "Gpassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(37, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 23,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 2,
            "name": new GameText("HAMMER_HAMMER"),
            "scaling": {
                "func": "bigBase",
                "x1": 23,
                "x2": 2
            },
            "description": new GameText("Lets_you_produce_two_items_at_once_in_the_anvil,_and_gives_+{%_production_speed._Big_bubbles_like_this_must_be_equipped_to_give_bonus."),
            "bonusKey": "AnvilACTIVE",
            "requirements": [
                {
                    "item": "Iron",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(38, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 3,
            "name": new GameText("LIL_BIG_DAMAGE"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "description": new GameText("+{%_Mastery._Mastery_is_your_stat_that_boosts_minimum_damage._Just_like_in_Maplest..._err,_just_like_how_I_thought_it_up_myself!"),
            "bonusKey": "Mastery",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(39, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 4,
            "name": new GameText("ANVILNOMICS"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "description": new GameText("Costs_for_buying_Anvil_Production_Points_is_reduced_by_{%._This_is_just_like_a_tax_cut,_so_remember_me_as_a_hero!"),
            "bonusKey": "AnvilProdCost",
            "requirements": [
                {
                    "item": "ForestTree",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(40, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 5,
            "name": new GameText("QUICK_SLAP"),
            "scaling": {
                "func": "addDECAY",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("Increases_base_damage_by_+$._This_bonus_increases_based_on_how_much_Movement_Speed_you_have_above_110%."),
            "bonusKey": "bdmgSPD",
            "requirements": [
                {
                    "item": "DesertB1",
                    "quantity": 90,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(41, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 65,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 6,
            "name": new GameText("SANIC_TOOLS"),
            "scaling": {
                "func": "decay",
                "x1": 65,
                "x2": 70
            },
            "description": new GameText("The_following_tools_give_+{%_more_skilling_Power_than_normal:_$"),
            "bonusKey": "ToolA",
            "requirements": [
                {
                    "item": "Jungle1",
                    "quantity": 130,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(42, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 23.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 7,
            "name": new GameText("BUG]"),
            "scaling": {
                "func": "bigBase",
                "x1": 23.5,
                "x2": 1.5
            },
            "description": new GameText("Multi-Bug_catching_chance_is_increased_by_+{%,_and_your_max_Multi-Bug_chance_is_300%_instead_of_100%."),
            "bonusKey": "CatchingACTIVE",
            "requirements": [
                {
                    "item": "Bug3",
                    "quantity": 70,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(43, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 8,
            "name": new GameText("SHAQURACY"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Your_secondary_stat_(WIS_for_warrior,_STR_for_archer,_AGI_for_mage)_gives_+{%_more_Accuracy_than_normal."),
            "bonusKey": "AccPct",
            "requirements": [
                {
                    "item": "Fish4",
                    "quantity": 65,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(44, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 7,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 9,
            "name": new GameText("CHEAP_SHOT"),
            "scaling": {
                "func": "decay",
                "x1": 7,
                "x2": 100
            },
            "description": new GameText("+{%_critical_Chance,_as_it_increases_the_chance_for_your_attack_to_hit_the_monster's_privates,_and_for_the_monster_to_be_male."),
            "bonusKey": "CritChance",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 35,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(45, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 10,
            "name": new GameText("BOW_JACK"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "description": new GameText("+{%_Total_damage._This_multiplies_with_other_damage_bonuses,_but_adds_with_the_other_'+%_Total_Damage'_bubbles."),
            "bonusKey": "pctDmg2",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(46, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 11,
            "name": new GameText("CALL_ME_ASH"),
            "scaling": {
                "func": "bigBase",
                "x1": 25,
                "x2": 2
            },
            "description": new GameText("+{%_Trapping_Efficiency_when_this_bubble_is_equipped._Also,_+1_Placeable_Trap_ALWAYS,_even_when_this_isn't_equipped!"),
            "bonusKey": "TrapACTIVE",
            "requirements": [
                {
                    "item": "SaharanFoal",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(47, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 12,
            "name": new GameText("CUZ_I_CATCH_EM_ALL"),
            "scaling": {
                "func": "decayMulti",
                "x1": 3,
                "x2": 100
            },
            "description": new GameText("{x_more_likely_to_catch_shiny_critters_when_opening_a_trap."),
            "bonusKey": "CritShiny",
            "requirements": [
                {
                    "item": "Soul3",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(48, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 13,
            "name": new GameText("FAST_BOI_TALENT"),
            "scaling": {
                "func": "bigBase",
                "x1": 5,
                "x2": 1
            },
            "description": new GameText("+{_Talent_Points_for_EACH_tab,_but_just_for_Archers!_Oh,_and_also_for_the_SECRET_class..._NOTE:_Doesn't_affect_Master_Class"),
            "bonusKey": "TalArchers",
            "requirements": [
                {
                    "item": "Bug6",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(49, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 12,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 14,
            "name": new GameText("GREEN_BARGAIN"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 12
            },
            "description": new GameText("The_material_costs_of_ALL_green_bubbles_are_{%_lower"),
            "bonusKey": "BubbleCostGr",
            "requirements": [
                {
                    "item": "Critter5",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(50, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 18,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 15,
            "name": new GameText("DOLLAR_OF_AGILITY"),
            "scaling": {
                "func": "decay",
                "x1": 18,
                "x2": 30
            },
            "description": new GameText("+{%_Cash_from_Monsters_for_every_250_AGI._The_extra_agility_allows_the_dollars_to_stretch_in_size_and_increase_in_value!"),
            "bonusKey": "CashAGI",
            "requirements": [
                {
                    "item": "CraftMat11",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(51, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.4,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 16,
            "name": new GameText("PREMIGREEN"),
            "scaling": {
                "func": "decayMulti",
                "x1": 1.4,
                "x2": 30
            },
            "description": new GameText("The_following_green_bubbles_give_{x_higher_bonus_than_displayed:_1st,_7th,_10th,_13th,_15th"),
            "bonusKey": "MultiGr",
            "requirements": [
                {
                    "item": "Critter8",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(52, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 17,
            "name": new GameText("FLY_IN_MIND"),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 40
            },
            "description": new GameText("+{%_Catching_AFK_Gains_Rate._Now_you_too_can_dream_about_bugs_in_your_sleep,_just_like_I_do_all_the_time!!!!"),
            "bonusKey": "CatchinAFK",
            "requirements": [
                {
                    "item": "Bug7",
                    "quantity": 350,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(53, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 18,
            "name": new GameText("KILL_PER_KILL"),
            "scaling": {
                "func": "decay",
                "x1": 70,
                "x2": 40
            },
            "description": new GameText("+{%_extra_Kills_for_Deathnote_and_opening_portals_to_new_maps._Shoutout_to_my_Idle_Skilling_players_who_remember_'Kill_Per_Kill'!"),
            "bonusKey": "kpkACTIVE",
            "requirements": [
                {
                    "item": "Refinery4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(54, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 19,
            "name": new GameText("AFK_EXPEXP"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 40
            },
            "description": new GameText("+{%_chance_for_Double_EXP_when_claiming_AFK_gains._You'll_know_this_happens_because_it_literally_tells_you_it_happened!"),
            "bonusKey": "DubEXP",
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(55, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 20,
            "name": new GameText("BOW_POWER"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "description": new GameText("+{%_more_Weapon_Power_from_your_weapon,_but_only_if_its_a_Bow!"),
            "bonusKey": "A1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(56, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 21,
            "name": new GameText("SLABO_CRITTERBUG"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Catching_and_Trapping_Power_per_100_items_found,_shown_on_The_Slab!"),
            "bonusKey": "A2",
            "requirements": [
                {
                    "item": "Tree9",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(57, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 16,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 22,
            "name": new GameText("SAILOR_AT_HEART"),
            "scaling": {
                "func": "decay",
                "x1": 16,
                "x2": 60
            },
            "description": new GameText("When_claiming_AFK_Gains,_+{%_chance_to_gain_an_equal_amount_of_time_for_Sailing_progress!"),
            "bonusKey": "A3ACTIVE",
            "requirements": [
                {
                    "item": "11",
                    "quantity": 100,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(58, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 23,
            "name": new GameText("SLABO_AGILITY"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 60
            },
            "description": new GameText("+{_Base_AGI_and_LUK_per_100_items_found,_shown_on_The_Slab!_Woah_cool_this_is_like_a_Archer_Beginner_crossover_bubble!"),
            "bonusKey": "A4",
            "requirements": [
                {
                    "item": "LavaB6",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(59, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 23,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 24,
            "name": new GameText("POWER_TRITWO"),
            "scaling": {
                "func": "decay",
                "x1": 23,
                "x2": 50
            },
            "description": new GameText("+{%_Total_Damage_per_250_AGI,_but_only_for_archers!_No_triple_dipping_into_STR_and_WIS!"),
            "bonusKey": "A5",
            "requirements": [
                {
                    "item": "24",
                    "quantity": 150,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(60, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 25,
            "name": new GameText("QUICKDRAW_QUIVER"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "description": new GameText("The_effect_AGI_has_on_Damage_is_increased_by_+{%"),
            "bonusKey": "A6",
            "requirements": [
                {
                    "item": "",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Jade
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(61, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 26,
            "name": new GameText("ESSENCE_BOOST"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 60
            },
            "description": new GameText("+{%_Green_Essence_Gain,_this_bonus_increases_based_on_the_total_level_of_ALL_your_archers!"),
            "bonusKey": "A7AllCharz",
            "requirements": [
                {
                    "item": "Tree12",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(62, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 27,
            "name": new GameText("ENDGAME_EFF_II"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Catching_and_Trapping_Power._This_bonus_increases_based_on_every_10_Class_LVs_you_are_above_500."),
            "bonusKey": "A8",
            "requirements": [
                {
                    "item": "46",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(63, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.5,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 28,
            "name": new GameText("TOME_AGILITY"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            },
            "description": new GameText("+{%_AGI_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "bonusKey": "A9",
            "requirements": [
                {
                    "item": "Bug13",
                    "quantity": 750,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(64, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 29,
            "name": new GameText("STEALTH_CHAPTER"),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "description": new GameText("+{%_Stealth_(the_stat_that_lowers_detection_rate_in_Sneaking)_for_every_2000_Tome_Completion_Points_above_5000."),
            "bonusKey": "A10AllCharz",
            "requirements": [
                {
                    "item": "99",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(65, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 400,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 30,
            "name": new GameText("SPAPUNKIE"),
            "scaling": {
                "func": "decay",
                "x1": 400,
                "x2": 150
            },
            "description": new GameText("+{%_Spelunking_Efficiency._You_yearn_that_much_more_for_the_tiny_gaps_in_caverns_that_man_was_not_meant_to_venture..."),
            "bonusKey": "A11",
            "requirements": [
                {
                    "item": "w7A2",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(66, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4000,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 31,
            "name": new GameText("DMG_OF_THE_MOON"),
            "scaling": {
                "func": "decay",
                "x1": 4000,
                "x2": 300
            },
            "description": new GameText("+{%_Total_Damage._This_is_additive,_so_the_better_you_are_the_less_you'll_even_notice_this_bonus."),
            "bonusKey": "A12",
            "requirements": [
                {
                    "item": "Spelunking1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(67, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 32,
            "name": new GameText("DUST_BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 200,
                "x2": 500
            },
            "description": new GameText("+{%_Extra_Dust_for_Windwalkers."),
            "bonusKey": "A13",
            "requirements": [
                {
                    "item": "Soul8",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(68, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 33,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "A14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(69, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Quicc Cauldron",
            "index": 34,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "A15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(70, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 0,
            "name": new GameText("STABLE_JENIUS"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Total_WIS_for_all_players,_always."),
            "bonusKey": "TotalWIS",
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(71, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 1,
            "name": new GameText("MAGE_IS_BEST"),
            "scaling": {
                "func": "decayMulti",
                "x1": 2,
                "x2": 50
            },
            "description": new GameText("All_Purple_Passive_Bonuses,_which_are_the_smaller_sized_ones,_give_{x_more_bonuses_to_your_mage-based_characters."),
            "bonusKey": "Ppassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(72, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 2,
            "name": new GameText("HOCUS_CHOPPUS"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "description": new GameText("+{%_choppin_efficiency_per_power_of_10_max_MP_that_your_character_has._Super_diaper!_Err,_duper."),
            "bonusKey": "ChopEff",
            "requirements": [
                {
                    "item": "CraftMat5",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(73, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 23.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 3,
            "name": new GameText("MOLTO_LOGGO"),
            "scaling": {
                "func": "bigBase",
                "x1": 23.5,
                "x2": 1.5
            },
            "description": new GameText("+{%_chance_for_Multiple_Logs_while_Choppin,_and_the_max_is_now_300%,_not_100%._Big_bubbles_like_this_must_be_equipped_to_give_bonus."),
            "bonusKey": "MultiLogACTIVE",
            "requirements": [
                {
                    "item": "IronBar",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(74, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 4,
            "name": new GameText("NOODUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 60
            },
            "description": new GameText("+{%_Choppin'_and_Alchemy_EXP_gain._Y'know_what,_I'll_even..._actually,_never_mind."),
            "bonusKey": "ChopAlchEXP",
            "requirements": [
                {
                    "item": "CraftMat7",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(75, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 5,
            "name": new GameText("NAME_I_GUESS"),
            "scaling": {
                "func": "addDECAY",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("Increases_base_damage_by_+$._This_bonus_increases_based_on_how_much_Max_MP_you_have_above_150."),
            "bonusKey": "bdmgMP",
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": 40,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(76, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 65,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 6,
            "name": new GameText("LE_BRAIN_TOOLS"),
            "scaling": {
                "func": "decay",
                "x1": 65,
                "x2": 70
            },
            "description": new GameText("The_following_tools_give_+{%_more_skilling_Power_than_normal:_$"),
            "bonusKey": "ToolM",
            "requirements": [
                {
                    "item": "Bug3",
                    "quantity": 55,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(77, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 7,
            "name": new GameText("COOKIN_ROADKILL"),
            "scaling": {
                "func": "decay",
                "x1": 120,
                "x2": 70
            },
            "description": new GameText("Cranium_Cooking_lasts_{%_longer,_gives_{%_more_progress_per_kill,_and_has_a_{%_lower_cooldown._Also_+{%_Alchemy_EXP!"),
            "bonusKey": "AlchemyACTIVE",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": 75,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(78, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 8,
            "name": new GameText("BREWSTACHIO"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "description": new GameText("+{%_Brew_Speed._This_a_multiplicative_bonus,_which_means_its_ultra_powerful,_all_the_time!_Even_on_Mondays,_the_worst_day!"),
            "bonusKey": "BrewSpd",
            "requirements": [
                {
                    "item": "DesertC1",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(79, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 9,
            "name": new GameText("ALL_FOR_KILL"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "description": new GameText("Attack_Talents_give_+{%_higher_bonuses_to_Offline_Gains_than_they_normally_do._So_you_might_as_well_just_AFK_forever,_bye!"),
            "bonusKey": "AttackAfk",
            "requirements": [
                {
                    "item": "StumpTree",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(80, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 10,
            "name": new GameText("MATTY_STAFFORD"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "description": new GameText("+{%_Total_damage._This_multiplies_with_other_damage_bonuses,_but_adds_with_the_other_'+%_Total_Damage'_bubbles."),
            "bonusKey": "pctDmg3",
            "requirements": [
                {
                    "item": "Refinery1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(81, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.4,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 11,
            "name": new GameText("CALL_ME_POPE"),
            "scaling": {
                "func": "decayMulti",
                "x1": 2.4,
                "x2": 70
            },
            "description": new GameText("{x_Worship_Charge_rate_per_hour._Also,_{x_Max_Worship_Charge!_You_bouta_go_super_with_all_that_charge..._just_sayin'"),
            "bonusKey": "worshipACTIVE",
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(82, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 12,
            "name": new GameText("GOSPEL_LEADER"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 30
            },
            "description": new GameText("+{%_Max_Charge_per_10_Worship_levels._I_guess_you_could_say_this_upgrade_doesn't_come_Free_of_Charge!"),
            "bonusKey": "maxCharge",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(83, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 13,
            "name": new GameText("SMART_BOI_TALENT"),
            "scaling": {
                "func": "bigBase",
                "x1": 5,
                "x2": 1
            },
            "description": new GameText("Sorry,_mages_don't_get_anything..._Ok_fine,_you_can_have_+{_Talent_Points_for_each_tab._NOTE:_Doesn't_affect_Master_Class"),
            "bonusKey": "TalWiz",
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(84, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 12,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 14,
            "name": new GameText("PURPLE_BARGAIN"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 12
            },
            "description": new GameText("The_material_costs_of_ALL_purple_bubbles_are_{%_lower"),
            "bonusKey": "BubbleCostPu",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(85, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 18,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 15,
            "name": new GameText("NICKEL_OF_WISDOM"),
            "scaling": {
                "func": "decay",
                "x1": 18,
                "x2": 30
            },
            "description": new GameText("+{%_Cash_from_Monsters_for_every_250_WIS._Wisdom_allows_the_nickel_to_trick_others_into_thinking_its_a_Dime,_increasing_its_value!"),
            "bonusKey": "CashWIS",
            "requirements": [
                {
                    "item": "AlienTree",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(86, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.4,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 16,
            "name": new GameText("SEVERAPURPLE"),
            "scaling": {
                "func": "decayMulti",
                "x1": 1.4,
                "x2": 30
            },
            "description": new GameText("The_following_purple_bubbles_give_{x_higher_bonus_than_displayed:_1st,_3rd,_5th,_13th,_15th"),
            "bonusKey": "MultiPu",
            "requirements": [
                {
                    "item": "Void",
                    "quantity": 175,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(87, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 17,
            "name": new GameText("TREE_SLEEPER"),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 40
            },
            "description": new GameText("+{%_Choppin'_AFK_Gains_Rate._Ain't_nothin'_like_sittin'_down_at_the_ol'_tree_and_havin'_a_snooze_n'_a_sleep!"),
            "bonusKey": "ChoppinAFK",
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": 60,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(88, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 18,
            "name": new GameText("HYPERSWIFT"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 30
            },
            "description": new GameText("+{%_Basic_Attack_Speed._Just_like_all_other_Basic_Attack_Speed_bonuses,_this_boosts_AFK_kills/hr_if_you_do_enough_dmg!"),
            "bonusKey": "BAspd",
            "requirements": [
                {
                    "item": "Fish7",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(89, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 19,
            "name": new GameText("MATRIX_EVOLVED"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 40
            },
            "description": new GameText("+{%_Lab_EXP_Gain._Also_+{%_ineptitude_to_face_the_reality_of_what's_REALLY_going_on_behind_the_scenes..."),
            "bonusKey": "LabXpACTIVE",
            "requirements": [
                {
                    "item": "Tree8",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(90, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 20,
            "name": new GameText("WAND_PAWUR"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "description": new GameText("+{%_more_Weapon_Power_from_your_weapon,_but_only_if_its_a_Wand!_Or_a_fisticuff_I_guess..."),
            "bonusKey": "M1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(91, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 21,
            "name": new GameText("SLABE_LOGSOUL"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Choppin_and_Worship_Power_per_100_items_found,_shown_on_The_Slab!"),
            "bonusKey": "M2",
            "requirements": [
                {
                    "item": "Bug9",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(92, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 22,
            "name": new GameText("PIOUS_AT_HEART"),
            "scaling": {
                "func": "decay",
                "x1": 300,
                "x2": 100
            },
            "description": new GameText("+{%_Divinity_EXP_Gain"),
            "bonusKey": "M3ACTIVE",
            "requirements": [
                {
                    "item": "13",
                    "quantity": 15,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(93, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 23,
            "name": new GameText("SLABE_WISDOM"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 60
            },
            "description": new GameText("+{_Base_WIS_per_100_items_found,_shown_on_The_Slab!"),
            "bonusKey": "M4",
            "requirements": [
                {
                    "item": "LavaC1",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(94, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 23,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 24,
            "name": new GameText("POWER_TRITHREE"),
            "scaling": {
                "func": "decay",
                "x1": 23,
                "x2": 50
            },
            "description": new GameText("+{%_Total_Damage_per_250_WIS,_but_only_for_mages!_No_triple_dipping_into_STR_and_AGI!"),
            "bonusKey": "M5",
            "requirements": [
                {
                    "item": "28",
                    "quantity": 200,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(95, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 25,
            "name": new GameText("SMARTER_SPELLS"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 60
            },
            "description": new GameText("The_effect_WIS_has_on_Damage_is_increased_by_+{%"),
            "bonusKey": "M6",
            "requirements": [
                {
                    "item": "0",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(96, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 26,
            "name": new GameText("ENDGAME_EFF_III"),
            "scaling": {
                "func": "decay",
                "x1": 3,
                "x2": 60
            },
            "description": new GameText("+{_Choppin_and_Worship_Power._This_bonus_increases_based_on_every_10_Class_LVs_you_are_above_500."),
            "bonusKey": "M7",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 950,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(97, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 27,
            "name": new GameText("ESSENCE_BOOST"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "description": new GameText("+{%_Purple_Essence_Gain,_this_bonus_increases_based_on_the_total_level_of_ALL_your_mages!"),
            "bonusKey": "M8AllCharz",
            "requirements": [
                {
                    "item": "Soul7",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(98, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.5,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 28,
            "name": new GameText("TOME_WISDOM"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            },
            "description": new GameText("+{%_WIS_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "bonusKey": "M9",
            "requirements": [
                {
                    "item": "72",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(99, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 29,
            "name": new GameText("ESSENCE_CHAPTER"),
            "scaling": {
                "func": "decay",
                "x1": 15,
                "x2": 50
            },
            "description": new GameText("+{%_All_Essence_Gain_for_every_2000_Tome_Completion_Points_above_5000."),
            "bonusKey": "M10AllCharz",
            "requirements": [
                {
                    "item": "",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Jade
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(100, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 30,
            "name": new GameText("DEEP_DEPTH"),
            "scaling": {
                "func": "decay",
                "x1": 8,
                "x2": 200
            },
            "description": new GameText("+{%_chance_to_find_the_rope_'n_hole_to_the_next_Depth_in_Speluking_Delves."),
            "bonusKey": "M11",
            "requirements": [
                {
                    "item": "Prehistrium",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(101, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4000,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 31,
            "name": new GameText("DMG_OF_THE_SOUL"),
            "scaling": {
                "func": "decay",
                "x1": 4000,
                "x2": 300
            },
            "description": new GameText("+{%_Total_Damage._This_is_additive,_so_the_better_you_are_the_less_you'll_even_notice_this_bonus."),
            "bonusKey": "M12",
            "requirements": [
                {
                    "item": "w7A4",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(102, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 32,
            "name": new GameText("TACHYON_BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 250,
                "x2": 500
            },
            "description": new GameText("+{%_Extra_Tachyons_for_Arcane_Cultist."),
            "bonusKey": "M13",
            "requirements": [
                {
                    "item": "w7A8",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(103, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 33,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "M14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(104, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "High-IQ Cauldron",
            "index": 34,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "M14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(105, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 0,
            "name": new GameText("LOTTO_SKILLS"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_LUK_for_all_players,_always."),
            "bonusKey": "TotalLUK",
            "requirements": [
                {
                    "item": "CraftMat1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(106, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 1,
            "name": new GameText("DROPPIN_LOADS"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 70
            },
            "description": new GameText("+{%_Drop_Rate._Thanks_to_this_upgrade,_you_can_get_even_MORE_angry_when_you_keep_not_getting_that_rare_item_you're_grinding_for!"),
            "bonusKey": "DropRate",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(107, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 2,
            "name": new GameText("STARTUE_EXP"),
            "scaling": {
                "func": "decay",
                "x1": 25,
                "x2": 60
            },
            "description": new GameText("Leveling_up_a_statue_resets_it's_exp_bar_down_to_{%,_instead_of_0%._Staturrific!_Yea..._the_jokes_are_only_gonna_go_downhill_from_here_lol"),
            "bonusKey": "StatueStartEXP",
            "requirements": [
                {
                    "item": "BirchTree",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(108, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 3,
            "name": new GameText("LEVEL_UP_GIFT"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 30
            },
            "description": new GameText("{%_chance_for_a_gift_to_drop_when_leveling_up,_like_a_gem_or_an_EXP_Balloon!_Big_bubbles_like_this_must_be_equipped_to_give_bonus."),
            "bonusKey": "LevelUpACTIVE",
            "requirements": [
                {
                    "item": "DesertA3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(109, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.5,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 4,
            "name": new GameText("PROWESESSARY"),
            "scaling": {
                "func": "decayMulti",
                "x1": 1.5,
                "x2": 60
            },
            "description": new GameText("The_Prowess_Bonus_for_every_skill_is_multiplied_by_{._Prowess_lowers_the_Efficiency_needed_to_get_multiple_QTY_per_drop_from_resources."),
            "bonusKey": "ProwessMulti",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(110, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 5,
            "name": new GameText("STAMP_TRAMP"),
            "scaling": {
                "func": "addDECAY",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Increases_the_Max_Lv_of_the_'Toilet_Paper_Postage'_Talent_to_{._You_unlock_this_talent_by_typing_'More_like_Poopy_Pete'_near_Pete."),
            "bonusKey": "TPpostage",
            "requirements": [
                {
                    "item": "Bug2",
                    "quantity": 45,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(111, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 6,
            "name": new GameText("UNDEVELOPED_COSTS"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 70
            },
            "description": new GameText("Reduces_the_material_costs_of_all_Alchemy_Bubbles_by_{%._They_are_just_bubbles_though,_how_much_could_they_even_cost?_10_dollars?"),
            "bonusKey": "BubbleCost",
            "requirements": [
                {
                    "item": "Fish3",
                    "quantity": 65,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(112, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 7,
            "name": new GameText("DA_DAILY_DRIP"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "description": new GameText("Increases_the_Max_Cap_for_every_liquid_by_+$._This_bonus_increases_based_on_the_combined_Alchemy_LV_of_all_your_characters!"),
            "bonusKey": "LqdCap",
            "requirements": [
                {
                    "item": "CraftMat9",
                    "quantity": 125,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(113, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 9.7,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 8,
            "name": new GameText("GRIND_TIME"),
            "scaling": {
                "func": "bigBase",
                "x1": 9.7,
                "x2": 0.3
            },
            "description": new GameText("+{%_Class_EXP._The_go-to_active_bubble_for_anyone_who_wants_to_reach_max_level_faster_and_finally_start_playing_the_game!"),
            "bonusKey": "expACTIVE",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(114, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 9,
            "name": new GameText("LAAARRRRYYYY"),
            "scaling": {
                "func": "decay",
                "x1": 120,
                "x2": 100
            },
            "description": new GameText("Every_time_you_upgrade_an_Alchemy_bubble,_there's_a_{%_chance_it'll_upgrade_2_times,_for_no_extra_cost!_Two_fer_one,_getter_dun!"),
            "bonusKey": "DoubleBubbleUpg",
            "requirements": [
                {
                    "item": "Dementia",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(115, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "addDecay",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 10,
            "name": new GameText("COGS_FOR_HANDS"),
            "scaling": {
                "func": "addDECAY",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_Cog_Production_speed._Cogs_are_great._I_really_really_like_cogs._I_guess_you_could_say_I_think_they're_pretty_Coggers..."),
            "bonusKey": "CogMakeSpd",
            "requirements": [
                {
                    "item": "SnowA2",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(116, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 11,
            "name": new GameText("SAMPLE_IT"),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 40
            },
            "description": new GameText("+{%_Sample_Size_when_taking_samples_for_the_3d_printer._Finally,_your_statisitcal_analysis_will_be_accurate!"),
            "bonusKey": "SampleSize",
            "requirements": [
                {
                    "item": "Soul2",
                    "quantity": 15,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(117, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 12,
            "name": new GameText("BIG_GAME_HUNTER"),
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 30
            },
            "description": new GameText("Killing_a_Giant_Monster_has_a_{%_chance_to_not_decrease_the_Giant_Mob_Spawn_Odds,_which_reset_at_the_end_of_each_week."),
            "bonusKey": "GiantsACTIVE",
            "requirements": [
                {
                    "item": "Critter3",
                    "quantity": 40,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(118, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 13,
            "name": new GameText("IGNORE_OVERDUES"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 60
            },
            "description": new GameText("+{%_Book_Checkout_speed,_all_thanks_to_this_one_little_bubble_that_librarians_do_NOT_want_you_to_know_about!"),
            "bonusKey": "booksSpeed",
            "requirements": [
                {
                    "item": "Tree7",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(119, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 12,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 14,
            "name": new GameText("YELLOW_BARGAIN"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 12
            },
            "description": new GameText("The_material_costs_of_ALL_yellow_bubbles_are_{%_lower."),
            "bonusKey": "BubbleCostYe",
            "requirements": [
                {
                    "item": "Critter6",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(120, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 90,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 15,
            "name": new GameText("MR_MASSACRE"),
            "scaling": {
                "func": "decay",
                "x1": 90,
                "x2": 50
            },
            "description": new GameText("+{%_Multikill_per_damage_tier._Remember,_damage_tier_is_shown_by_the_Purple_Bar_in_AFK_info,_and_multikill_is_bigtime_for_resources"),
            "bonusKey": "MKtierACTIVE",
            "requirements": [
                {
                    "item": "Refinery3",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(121, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 16,
            "name": new GameText("EGG_INK"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 40
            },
            "description": new GameText("+{%_faster_Egg_Incubation_Time_in_the_Mob_Nest._This_will_be_an_absolutely_VITAL_upgrade_once_you_unlock_mob_egg_rarity!"),
            "bonusKey": "EggInc",
            "requirements": [
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(122, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.3,
                "x2": 13,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 17,
            "name": new GameText("DIAMOND_CHEF"),
            "scaling": {
                "func": "decayMulti",
                "x1": 0.3,
                "x2": 13
            },
            "description": new GameText("{x_faster_Meal_and_Fire_Kitchen_Speeds_for_every_Meal_at_Lv_11+._This_is_when_the_meal_plate_becomes_Diamond_Blue,_just_so_you_know!"),
            "bonusKey": "MealSpdz",
            "requirements": [
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(123, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 18,
            "name": new GameText("CARD_CHAMP"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 40
            },
            "description": new GameText("+{%_Card_Drop_Chance_for_all_card_types,_even_Party_Dungeon_cards!"),
            "bonusKey": "CardDropz",
            "requirements": [
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(124, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 19,
            "name": new GameText("PETTING_THE_RIFT"),
            "scaling": {
                "func": "decay",
                "x1": 15,
                "x2": 50
            },
            "description": new GameText("+{%_Shiny_Mob_Chance_for_every_new_Rift_level_you_reach._Go_find_the_Rift_Ripper,_above_the_Octodars_in_World_4."),
            "bonusKey": "NewPetRift",
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(125, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 135,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 20,
            "name": new GameText("BOATY_BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 135,
                "x2": 70
            },
            "description": new GameText("+{%_Sailing_Speed_for_all_boats"),
            "bonusKey": "Y1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(126, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.5,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 21,
            "name": new GameText("BIG_P"),
            "scaling": {
                "func": "decayMulti",
                "x1": 0.5,
                "x2": 60
            },
            "description": new GameText("{x_higher_bonus_than_displayed_from_the_Minor_Link_bonus_of_the_deity_you're_linked_to_in_Divinity._AKA_bigger_god_passive!"),
            "bonusKey": "Y2ACTIVE",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(127, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 22,
            "name": new GameText("BIT_BY_BIT"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 70
            },
            "description": new GameText("+{%_more_bits_earned_in_gaming_per_plant_found,_as_shown_in_the_Log_Book_found_in_the_top_right_of_the_gaming_garden!"),
            "bonusKey": "Y3",
            "requirements": [
                {
                    "item": "Tree10",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(128, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 23,
            "name": new GameText("GIFTS_ABOUND"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "description": new GameText("+{%_chance_to_not_use_up_Divinity_points_when_offering_a_gift!"),
            "bonusKey": "Y4",
            "requirements": [
                {
                    "item": "Bug10",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(129, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 14,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 24,
            "name": new GameText("ATOM_SPLIT"),
            "scaling": {
                "func": "decay",
                "x1": 14,
                "x2": 40
            },
            "description": new GameText("+{%_lower_particle_cost_for_upgrading_all_atoms_"),
            "bonusKey": "Y5",
            "requirements": [
                {
                    "item": "LavaC2",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(130, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 25,
            "name": new GameText("CROPIUS_MAPPER"),
            "scaling": {
                "func": "decay",
                "x1": 5,
                "x2": 70
            },
            "description": new GameText("+{%_Crop_Evolution_chance_for_EVERY_map_you_unlock_in_world_6,_across_all_characters!_Total_bonus:_$"),
            "bonusKey": "Y6",
            "requirements": [
                {
                    "item": "SpiA5",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(131, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 26,
            "name": new GameText("ESSENCE_BOOST"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 60
            },
            "description": new GameText("+{%_Yellow_Essence_Gain._This_bonus_doesn't_increase_based_on_anything!"),
            "bonusKey": "Y7",
            "requirements": [
                {
                    "item": "Bug12",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(132, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 27,
            "name": new GameText("HINGE_BUSTER"),
            "scaling": {
                "func": "decay",
                "x1": 100,
                "x2": 70
            },
            "description": new GameText("Your_ninja_twins_do_+{%_more_damage_to_doors!_Knock_knock,_let_'em_in,_let_'em_in!"),
            "bonusKey": "Y8",
            "requirements": [
                {
                    "item": "30",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(133, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.3,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 28,
            "name": new GameText("NINJA_LOOTER"),
            "scaling": {
                "func": "decayMulti",
                "x1": 0.3,
                "x2": 60
            },
            "description": new GameText("{x_Item_Find_chance_for_your_ninja_twin_while_sneaking!"),
            "bonusKey": "Y9ACTIVE",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1200,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(134, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 29,
            "name": new GameText("LO_COST_MO_JADE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("The_Jade_Cost_of_'Currency_Conduit'_scales_{%_slower,_making_it_cheaper,_allowing_you_to_buy_it_more_and_get_more_JADE!"),
            "bonusKey": "Y10",
            "requirements": [
                {
                    "item": "SpiD1",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(135, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 30,
            "name": new GameText("FASTER_NRG"),
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "description": new GameText("+{%_faster_Stamina_Regeneration_for_Spelunking._Delve_fast,_delve_often."),
            "bonusKey": "Y11",
            "requirements": [
                {
                    "item": "Tree14",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(136, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 31,
            "name": new GameText("KATTLE_DA_GOAT"),
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 300
            },
            "description": new GameText("Kattlekruk,_who_took_literally_2.5yrs_after_being_released_to_let_you_have_his_bonus,_now_gives_+{%_more_Bubble_LVs_per_day."),
            "bonusKey": "Y12",
            "requirements": [
                {
                    "item": "W7item1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(137, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 32,
            "name": new GameText("CODFREY_RULZ_OK"),
            "scaling": {
                "func": "decay",
                "x1": 5,
                "x2": 500
            },
            "description": new GameText("+{%_higher_Gallery_Bonus_Multi._This_boosts_the_bonuses_from_both_Trophies_and_Nametags,_incase_you_didn't_know."),
            "bonusKey": "Y13",
            "requirements": [
                {
                    "item": "W7item2",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(138, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 33,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "Y14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(139, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "cauldron": "Kazam Cauldron",
            "index": 34,
            "name": new GameText("BUBBLE"),
            "scaling": {
                "func": "decay",
                "x1": 99,
                "x2": 40
            },
            "description": new GameText("It's_just_a_normal_bubble._It_doesn't_have_a_bonus_yet,_it_just_floats_and_is_round."),
            "bonusKey": "Y15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(140, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 0,
            "name": new GameText("COPPER_CORONA"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Orange_bubble_cauldron_brew_speed_is_increased_by_+{%"),
            "bonusKey": "OrangeBrew",
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 99,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(141, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 1,
            "name": new GameText("SIPPY_SPLINTERS"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Green_bubble_cauldron_brew_speed_is_increased_by_+{%"),
            "bonusKey": "GreenBrew",
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 90,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(142, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 2,
            "name": new GameText("MUSHROOM_SOUP"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Yellow_cauldron_brew_speed_is_increased_by_+{%"),
            "bonusKey": "YellowBrew",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 80,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(143, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 3,
            "name": new GameText("SPOOL_SPRITE"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Purple_cauldron_brew_speed_is_increased_by_+{%"),
            "bonusKey": "PurpleBrew",
            "requirements": [
                {
                    "item": "CraftMat1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 70,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(144, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 4,
            "name": new GameText("BARIUM_MIXTURE"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("+{_Water_Droplet_max_capacity._Thats_the_1st_liquid_type_in_Alchemy,_btw."),
            "bonusKey": "Liquid1Cap",
            "requirements": [
                {
                    "item": "CopperBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 60,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(145, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 5,
            "name": new GameText("DIETER_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Monsters_drop_+{%_more_money."),
            "bonusKey": "MonsterCash",
            "requirements": [
                {
                    "item": "Grasslands3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 60,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(146, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 6,
            "name": new GameText("SKINNY_0_CAL"),
            "scaling": {
                "func": "add",
                "x1": 2.5,
                "x2": 0
            },
            "description": new GameText("+{%_chance_to_get_double_points_when_depositing_statues._So_like..._if_you_deposit_one_statue,_it_might_count_as_one!_Or_two."),
            "bonusKey": "StatueDouble",
            "requirements": [
                {
                    "item": "Jungle2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 40,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(147, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 7,
            "name": new GameText("THUMB_POW"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("When_converting_Skill_EXP_into_Class_EXP_using_the_'EXP_CONVERTER'_star_talent,_you'll_get_{%_more_Class_EXP_than_you_usually_do."),
            "bonusKey": "ClassEXPconvert",
            "requirements": [
                {
                    "item": "CraftMat5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 50,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(148, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 8,
            "name": new GameText("JUNGLE_JUICE"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_liquid_regen_rate_for_all_liquid_cauldrons._Yes,_even_the_secret_one!"),
            "bonusKey": "LiquidRegen",
            "requirements": [
                {
                    "item": "JungleTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 40,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(149, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 9,
            "name": new GameText("BARLEY_BREW"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Alchemy_bubble_upgrade_costs_are_{%_lower_for_all_bubbles!_Even_the_giraffe_bubbles_that_look_strangely_like_elephants!"),
            "bonusKey": "AlchBubbleCost",
            "requirements": [
                {
                    "item": "IronBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 35,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(150, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 10,
            "name": new GameText("ANEARFUL"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Card_drop_rate._Even_works_offline,_just_like_it_always_has!_What_do_you_mean_this_used_to_say_something_different...?"),
            "bonusKey": "CardDrop",
            "requirements": [
                {
                    "item": "Forest1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 30,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(151, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 11,
            "name": new GameText("TEA_WITH_PEA"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("+{_Liquid_Nitrogen_max_capacity._Thats_the_2nd_liquid_type_in_Alchemy,_btw."),
            "bonusKey": "Liquid2Cap",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 25,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(152, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 12,
            "name": new GameText("GOLD_GUZZLE"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Shop_sell_price."),
            "bonusKey": "ShopSell",
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 17,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(153, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 13,
            "name": new GameText("RAMIFICOCTION"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Talent_Points_for_Tab_1._Shout_out_to_that_1_person_who'll_make_it_this_far_without_knowing_what_talents_are,_you're_my_hero!"),
            "bonusKey": "Tab1Pts",
            "requirements": [
                {
                    "item": "Forest3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 16,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(154, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 14,
            "name": new GameText("SEAWATER"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_chance_for_1_kill_to_count_for_2_when_trying_to_open_new_portals,_but_only_while_actively_playing._One,_two,_buckle_my_shoe."),
            "bonusKey": "MultiKillPlay",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 13,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(155, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 15,
            "name": new GameText("TAIL_TIME"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{_Weapon_Power._This_is_gonna_be_OP_in_later_worlds_I_can_already_tell."),
            "bonusKey": "WeaponPOW",
            "requirements": [
                {
                    "item": "Sewers2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 9,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(156, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 16,
            "name": new GameText("FLY_IN_MY_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Eww_go_get_me_another_one,_I_can't_drink_this!_...what,_why_are_you_looking_at_me_like_that?_OH_right,_uh,_this_gives_+{_base_Accuracy."),
            "bonusKey": "baseACC",
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 13,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(157, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 17,
            "name": new GameText("MIMICRAUGHT"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_EXP_from_monsters._Sorry,_I_know_this_is_a_lame_bonus._Send_me_an_email_if_you_want_me_change_it_to_+{%_NPC_dialogue_talking_speed."),
            "bonusKey": "MonsterEXP",
            "requirements": [
                {
                    "item": "DesertA2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 10,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(158, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 7,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 18,
            "name": new GameText("BLUE_FLAV"),
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 7
            },
            "description": new GameText("-{%_material_cost_for_stamps._You_know_how_it's_hard_to_increase_stamps_max_levels?_Well_this_kinda_makes_that_a_bit_less_factual!"),
            "bonusKey": "MatCostStamp",
            "requirements": [
                {
                    "item": "Plat",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 7,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(159, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 19,
            "name": new GameText("SLUG_SLURP"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{_Post_Office_Box_Points_for_every_character,_and_easily_the_best_bonus_in_the_game._A_box_will_never_abandon_you!"),
            "bonusKey": "BoxPoints",
            "requirements": [
                {
                    "item": "Fish2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 11,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(160, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 20,
            "name": new GameText("PICKLE_JAR"),
            "scaling": {
                "func": "add",
                "x1": 50,
                "x2": 0
            },
            "description": new GameText("+{%_Nothing._Absolutely_nothing,_now_and_forever._It's_a_darn_pickle,_what_were_you_expecting?"),
            "bonusKey": "Nothing",
            "requirements": [
                {
                    "item": "BobJoePickle",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(161, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 21,
            "name": new GameText("FUR_REFRESHER"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_higher_Shiny_Critter_chance._This_is_a_multiplier,_so_+1%_from_this_vial_means_1.01x,_so_5%_shiny_chance_would_go_to_5.05%."),
            "bonusKey": "Shiny1",
            "requirements": [
                {
                    "item": "SnowA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 25,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(162, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 22,
            "name": new GameText("SIPPY_SOUL"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Talent_Points_for_Tab_2."),
            "bonusKey": "Tab2Pts",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 25,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(163, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 23,
            "name": new GameText("CRAB_JUICE"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{_Starting_points_in_Worship_Tower_Defence._Of_course,_a_true_balloon_monkey_wouldn't_accept_handouts_like_this."),
            "bonusKey": "TDpts",
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 20,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(164, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 24,
            "name": new GameText("VOID_VIAL"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Mining_Efficiency."),
            "bonusKey": "MinEff",
            "requirements": [
                {
                    "item": "Void",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 20,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(165, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 25,
            "name": new GameText("RED_MALT"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Refinery_Cycle_Speed._I_just_want_to_see_you_squirm_a_bit_more_as_you_decide_where_to_spend_your_precious_salts_hahahaha!!"),
            "bonusKey": "RefSpd",
            "requirements": [
                {
                    "item": "Refinery1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 15,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(166, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 26,
            "name": new GameText("EW_GROSS_GROSS"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Catching_Efficiency."),
            "bonusKey": "CatchEff",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 14,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(167, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 27,
            "name": new GameText("THE_SPANISH_SAHARA"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Choppin_Efficiency."),
            "bonusKey": "ChopEff",
            "requirements": [
                {
                    "item": "SaharanFoal",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 13,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(168, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 28,
            "name": new GameText("POISON_TINCTURE"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("Eagle_Eye_Trap-O-Vision_gives_+{%_more_critters."),
            "bonusKey": "TrapOvision",
            "requirements": [
                {
                    "item": "Critter1A",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 5,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(169, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 29,
            "name": new GameText("ETRUSCAN_LAGER"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Fishing_Efficiency."),
            "bonusKey": "FishEff",
            "requirements": [
                {
                    "item": "SnowB2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 12,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(170, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 30,
            "name": new GameText("CHONKER_CHUG"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Talent_Book_Library_checkout_speed."),
            "bonusKey": "TalBookSpd",
            "requirements": [
                {
                    "item": "Soul2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 10,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(171, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 31,
            "name": new GameText("BUBONIC_BURP"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Cog_Inventory_spaces._DONT_PANIC!!!_I_KNOW_ITS_ALARMING_THAT_A_VIAL_FINALLY_GIVES_A_USEFUL_BONUS,_BUT_STAY_CALM!"),
            "bonusKey": "CogInv",
            "requirements": [
                {
                    "item": "Critter4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 9,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(172, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 32,
            "name": new GameText("VISIBLE_INK"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Construction_Exp_gain."),
            "bonusKey": "ConsExp",
            "requirements": [
                {
                    "item": "SnowB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 7,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(173, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 33,
            "name": new GameText("ORANGE_MALT"),
            "scaling": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "description": new GameText("+{%_higher_Shiny_Critter_chance._This_stacks_with_the_shiny_chance_from_the_Fur_Refresher_vial._You_see,_they_have_the_same_shaped_vial."),
            "bonusKey": "Shiny2",
            "requirements": [
                {
                    "item": "Refinery2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 5,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(174, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 34,
            "name": new GameText("SNOW_SLURRY"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{%_Printer_sample_size._My_my_there_are_a_lot_of_these_'sample_size'_bonuses_in_the_game..._too_many..."),
            "bonusKey": "SampleSize",
            "requirements": [
                {
                    "item": "SnowB5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 4,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(175, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 35,
            "name": new GameText("SLOWERGY_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Base_Multikill_per_Multikill_Tier_for_all_worlds._Stack_them_skulls!"),
            "bonusKey": "Overkill",
            "requirements": [
                {
                    "item": "Soul4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 3,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(176, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 36,
            "name": new GameText("SIPPY_CUP"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Cog_production_speed."),
            "bonusKey": "CogSpd",
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 3,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(177, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 37,
            "name": new GameText("BUNNY_BREW"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Talent_Points_for_Tab_3."),
            "bonusKey": "Tab3Pts",
            "requirements": [
                {
                    "item": "Critter7",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 2,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(178, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 38,
            "name": new GameText("40-40_PURITY"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Trench_Seawater_max_capacity._Thats_the_3rd_liquid_type_in_Alchemy,_btw."),
            "bonusKey": "Liquid3Cap",
            "requirements": [
                {
                    "item": "SnowC4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 2,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(179, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 39,
            "name": new GameText("SHAVED_ICE"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_base_Giant_Monster_spawn_rate."),
            "bonusKey": "GiantMob",
            "requirements": [
                {
                    "item": "Refinery5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(180, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 40,
            "name": new GameText("GOOSEY_GLUG"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_base_critter_per_trap._This_is_a_sHONKingly_good_bonus,_the_aren't_many_others_of_its_kind!"),
            "bonusKey": "CritterBASED",
            "requirements": [
                {
                    "item": "Critter9",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(181, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 41,
            "name": new GameText("BALL_PICKLE_JAR"),
            "scaling": {
                "func": "add",
                "x1": 25,
                "x2": 0
            },
            "description": new GameText("+{%_arcade_ball_gain_rate,_and_those_are_balls_blessed_by_Balljoepickle_himself,_so_you_know_they're_extra_lucky!"),
            "bonusKey": "arcadeBALLZ",
            "requirements": [
                {
                    "item": "BallJoePickle",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(182, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 42,
            "name": new GameText("CAPACHINO"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_Breeding_EXP_gain"),
            "bonusKey": "BreedXP",
            "requirements": [
                {
                    "item": "GalaxyA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(183, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 43,
            "name": new GameText("DONUT_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "description": new GameText("+{%_Chance_to_breed_a_new_pet._Multiplicative,_so_+5%_here_would_change_a_1_in_100_to_1_in_95_chance."),
            "bonusKey": "NewPet",
            "requirements": [
                {
                    "item": "GalaxyA3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(184, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 44,
            "name": new GameText("LONG_ISLAND_TEA"),
            "scaling": {
                "func": "add",
                "x1": 6,
                "x2": 0
            },
            "description": new GameText("+{%_Meal_Cooking_Speed"),
            "bonusKey": "MealCook",
            "requirements": [
                {
                    "item": "Fish6",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(185, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 45,
            "name": new GameText("SPOOK_PINT"),
            "scaling": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "description": new GameText("+{%_New_Recipe_Cooking_Speed"),
            "bonusKey": "RecCook",
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(186, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 11,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 46,
            "name": new GameText("CALCIUM_CARBONATE"),
            "scaling": {
                "func": "add",
                "x1": 11,
                "x2": 0
            },
            "description": new GameText("+{_Starting_Worship_Pts."),
            "bonusKey": "TDpts",
            "requirements": [
                {
                    "item": "GalaxyB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(187, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 47,
            "name": new GameText("BLOAT_DRAFT"),
            "scaling": {
                "func": "add",
                "x1": 3,
                "x2": 0
            },
            "description": new GameText("+{%_Lab_EXP_gain._Strange,_you'd_think_someone_dumb_enough_to_drink_a_bloated_blobfish_drink_wouldn't_get_bonus_lab_exp_at_all..."),
            "bonusKey": "LabXP",
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(188, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 7,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 48,
            "name": new GameText("CHOCO_MILKSHAKE"),
            "scaling": {
                "func": "decay",
                "x1": 50,
                "x2": 7
            },
            "description": new GameText("-{%_Kitchen_Upgrading_Cost."),
            "bonusKey": "Kcosts",
            "requirements": [
                {
                    "item": "GalaxyB4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(189, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 49,
            "name": new GameText("PEARL_SELTZER"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{%_All_Stats._If_you_don't_know_what_all_stats_means_by_now,_you've_prolly_got_bigger_problems_than_not_knowing_what_all_stats_means."),
            "bonusKey": "AllStatPCT",
            "requirements": [
                {
                    "item": "GalaxyC1b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(190, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 50,
            "name": new GameText("KRAKENADE"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{_Weapon_Power._Unleash_the_kraken..."),
            "bonusKey": "WeaponPOW",
            "requirements": [
                {
                    "item": "Fish8",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(191, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 51,
            "name": new GameText("ELECTROLYTE"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Mob_Team_Damage"),
            "bonusKey": "PetDmg",
            "requirements": [
                {
                    "item": "GalaxyC4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(192, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 52,
            "name": new GameText("ASH_AGUA"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{_Talent_Points_for_Tab_4"),
            "bonusKey": "Tab4Pts",
            "requirements": [
                {
                    "item": "LavaA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(193, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 53,
            "name": new GameText("MAPLE_SYRUP"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Divinity_EXP._Maple_syrup_helps_you_keep_calm_and_meditate_with_the_divine..._No_wonder_those_Canadians_are_so_nice!"),
            "bonusKey": "DivXP",
            "requirements": [
                {
                    "item": "Tree9",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(194, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 54,
            "name": new GameText("HAMPTER_DRIPPY"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Sailing_EXP_gain._Doesn't_help_level_up_captains,_only_yourself._So_yea,_I'm_basically_saying_you're_a_crappy_captain_lol"),
            "bonusKey": "SailXP",
            "requirements": [
                {
                    "item": "LavaA5b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(195, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 55,
            "name": new GameText("DREADNOG"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Cooking_Speed_for_meals._No,_MEALS,_not_meel,_dont_cook_him!!_Stop!!_STOP!!!!"),
            "bonusKey": "MealCook",
            "requirements": [
                {
                    "item": "DreadloBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(196, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 56,
            "name": new GameText("DUSTED_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Gaming_EXP._Cool."),
            "bonusKey": "GameXP",
            "requirements": [
                {
                    "item": "Bug10",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(197, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 57,
            "name": new GameText("OJ_JOOCE"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Sailing_Speed._If_only_there_was_a_way_to_also_lower_the_minimum_sailing_time..._I'm_sure_you'll_find_it_eventually..."),
            "bonusKey": "SailSpd",
            "requirements": [
                {
                    "item": "LavaB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(198, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 58,
            "name": new GameText("OOZIE_OOBLEK"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Bits_gained_in_Gaming._Cool."),
            "bonusKey": "GameBits",
            "requirements": [
                {
                    "item": "Soul6",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(199, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 59,
            "name": new GameText("VENISON_MALT"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("-{%_material_cost_for_stamps._Have_at_it_endgamers!"),
            "bonusKey": "MatCostStamp",
            "requirements": [
                {
                    "item": "LavaC2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(200, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 60,
            "name": new GameText("MARBLE_MOCHA"),
            "scaling": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "description": new GameText("+{%_Faster_Equinox_Bar_Fill_Rate"),
            "bonusKey": "EqBar",
            "requirements": [
                {
                    "item": "Marble",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(201, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 61,
            "name": new GameText("WILLOW_SIPPY"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_Faster_Sigil_Charge_Rate"),
            "bonusKey": "SigSpd",
            "requirements": [
                {
                    "item": "Tree11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(202, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 62,
            "name": new GameText("SHINYFIN_STEW"),
            "scaling": {
                "func": "add",
                "x1": 7,
                "x2": 0
            },
            "description": new GameText("+{%_Construction_Build_Rate,_so_you_can_hit_all_those_boosted_max_levels_you_keep_unlocking"),
            "bonusKey": "Contspd",
            "requirements": [
                {
                    "item": "Fish13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(203, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 63,
            "name": new GameText("DREAMY_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 3.5,
                "x2": 0
            },
            "description": new GameText("Shrines_charge_+{%_faster,_so_this_way_they_charge_faster,_compared_to_like_if_bonus_this_wasn't_oven_you_of_out_hot_eat_the_food."),
            "bonusKey": "ShrineSpd",
            "requirements": [
                {
                    "item": "Bug11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(204, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 64,
            "name": new GameText("RICECAKORADE"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Farming_Speed,_so_the_plants_grow_faster._Makes_sense,_plants_do_get_energy_from_the_dumbest_things..."),
            "bonusKey": "6FarmSpd",
            "requirements": [
                {
                    "item": "SpiA2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(205, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 65,
            "name": new GameText("LADYBUG_SERUM"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_White_Essence_gain,_and_before_you_make_an_angry_rant,_male_ladybugs_were_also_used_to_flavor_this_vial!"),
            "bonusKey": "6WhiteEss",
            "requirements": [
                {
                    "item": "Bug12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(206, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 66,
            "name": new GameText("FLAVORGIL"),
            "scaling": {
                "func": "add",
                "x1": 7,
                "x2": 0
            },
            "description": new GameText("+{%_Farming_Crop_Evolution_chance._I_guess_like,_the_fishbits_mutate_with_the_crops?_Idk_I'm_not_a_planterman."),
            "bonusKey": "6FarmEvo",
            "requirements": [
                {
                    "item": "Fish12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(207, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 67,
            "name": new GameText("GREENLEAF_TEA"),
            "scaling": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "description": new GameText("+{%_Ninja_Untying_rate._I_wonder_if_bomb_diffusers_drink_tea_before_going_to_work?"),
            "bonusKey": "6Untie",
            "requirements": [
                {
                    "item": "SpiB1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(208, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 68,
            "name": new GameText("FIREFLY_GROG"),
            "scaling": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "description": new GameText("+{%_Cooking_Speed,_but_multiplicative_so_it_stacks_big_time_with_the_other_892,314_cooking_bonuses_you_have!"),
            "bonusKey": "6CookSpd",
            "requirements": [
                {
                    "item": "Bug13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(209, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 69,
            "name": new GameText("DABAR_SPECIAL"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_Total_Skill_efficiency,_but_not_multiplicative_so_that_it_drowns_in_the_sea_of_bonuses_you_already_have."),
            "bonusKey": "6SkillEff",
            "requirements": [
                {
                    "item": "GodshardBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(210, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 70,
            "name": new GameText("REFRESHMENT"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Sneaking_EXP_gain._Something_about_it_makes_you_feel_light_on_your_feet,_as_if_u_just_wanna_fly..."),
            "bonusKey": "6SneakEXP",
            "requirements": [
                {
                    "item": "Soul7",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(211, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 71,
            "name": new GameText("GIBBED_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 3.5,
                "x2": 0
            },
            "description": new GameText("+{%_Summoning_EXP_gain._No,_the_horn_doesn't_contribute_to_the_flavor,_just_the_fleshy_bits_inside."),
            "bonusKey": "6SummEXP",
            "requirements": [
                {
                    "item": "SpiC2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(212, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 72,
            "name": new GameText("DED_SAP"),
            "scaling": {
                "func": "add",
                "x1": 3.5,
                "x2": 0
            },
            "description": new GameText("+{%_Farming_EXP_gain,_but_dont_drink_too_much_since_Eucalyptus_oil_is_toxic_IRL_no_joke_fr_fr_search_it_or_just_take_my_word."),
            "bonusKey": "6FarmEXP",
            "requirements": [
                {
                    "item": "Tree13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(213, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 73,
            "name": new GameText("ROYALE_COLA"),
            "scaling": {
                "func": "add",
                "x1": 3.5,
                "x2": 0
            },
            "description": new GameText("+{%_Jade_Gain_in_Sneaking._Congratulations_btw_on_trekking_through_World_6_like_that,_what_a_journey!"),
            "bonusKey": "6Jade",
            "requirements": [
                {
                    "item": "SpiD3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(214, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 74,
            "name": new GameText("TURTLE_TISANE"),
            "scaling": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "description": new GameText("+{%_Artifact_find_chance,_Sigil_SPD,_Cooking_SPD,_and_Construction_Build_rate._All_MULTIPLICATIVE!_A_very_special_vial_indeed..."),
            "bonusKey": "6turtle",
            "requirements": [
                {
                    "item": "Critter11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(215, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 75,
            "name": new GameText("CHAPTER_CHUG"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Total_Damage_MULTIPLIER!_Yesss_multi_yeeeesss_I_know_how_it_is_I'm_chill_with_it"),
            "bonusKey": "7dmg",
            "requirements": [
                {
                    "item": "Spelunking0",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(216, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 76,
            "name": new GameText("SIPPY_SEAWEED"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{%_faster_Spelunking_Speed..._like,_for_finding_chapter_pages_and_leveling_up!"),
            "bonusKey": "7spelunkspd",
            "requirements": [
                {
                    "item": "Tree14",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(217, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 77,
            "name": new GameText("WRIGGLE_WATER"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_Spelunking_Amber_gain"),
            "bonusKey": "7amber",
            "requirements": [
                {
                    "item": "w7A3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(218, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 78,
            "name": new GameText("ROCKY_BOBA"),
            "scaling": {
                "func": "add",
                "x1": 10,
                "x2": 0
            },
            "description": new GameText("+{%_Gaming_Bits_multiplier!_Wait,_bits?_Gaming??_That's_not_very_World_7_of_you_mister_Prehistrium,_not_very_W7_of_you_at_all..."),
            "bonusKey": "7bits",
            "requirements": [
                {
                    "item": "Prehistrium",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(219, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 79,
            "name": new GameText("OCTOSODA"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "description": new GameText("+{%_AFK_Gains_rate_for_Spelunking"),
            "bonusKey": "7skillw7afk",
            "requirements": [
                {
                    "item": "Soul8",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(220, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 80,
            "name": new GameText("PAPER_PINT"),
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("+{%_extra_Masterclass_drops,_specifically_DB's_Bones,_WW's_Dust,_and_AC's_Tachyons!_We_love_our_acronyms_don't_we!"),
            "bonusKey": "7masta",
            "requirements": [
                {
                    "item": "Spelunking2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(221, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 81,
            "name": new GameText("SCALE_ON_ICE"),
            "scaling": {
                "func": "add",
                "x1": 0.1,
                "x2": 0
            },
            "description": new GameText("+{%_daily_Coral_for_the_Coral_Reef!_I'm_a_bit_of_a_miserly_vial,_so_you'll_be_lucky_to_get_even_a_few_percent_from_me!"),
            "bonusKey": "7corale",
            "requirements": [
                {
                    "item": "w7A5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(222, <AlchemyBubbleModel>{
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
            "cauldron": "Vials",
            "index": 82,
            "name": new GameText("TRASH_DRANK"),
            "scaling": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "description": new GameText("+{%_Spelunking_Efficiency,_so_you_can_find_more_chapter_pages_and_help_solve_the_illiteracy_problem_that_plagues_our_community!"),
            "bonusKey": "7spelunkeff",
            "requirements": [
                {
                    "item": "Bug15",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(223, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 83,
            "name": new GameText("CRABOMAYSE"),
            "scaling": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "description": new GameText("+{%_Class_EXP_gain_MULTIPLIER!_What?_No,_don't_thank_Lava,_thank_ME!!!_I'm_the_one_giving_you_my_bonus!"),
            "bonusKey": "7classexp",
            "requirements": [
                {
                    "item": "w7A12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(224, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 84,
            "name": new GameText("SHIPINABOTTLE"),
            "scaling": {
                "func": "add",
                "x1": 0.1,
                "x2": 0
            },
            "description": new GameText("+{%_Drop_Rate_MULTIPLIER!_It's_golden_and_pirate_themed,_of_course_it_gives_DR!"),
            "bonusKey": "7drMulto",
            "requirements": [
                {
                    "item": "w7B12b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(225, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 85,
            "name": new GameText("CANTEEN_READ"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "description": new GameText("+{%_extra_Cooking_Mastery_EXP_gain!"),
            "bonusKey": "7cookmastery",
            "requirements": [
                {
                    "item": "Spelunking5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(226, <AlchemyBubbleModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "cauldron": "Vials",
            "index": 86,
            "name": new GameText("SPIKED_DRINK"),
            "scaling": {
                "func": "add",
                "x1": 0.2,
                "x2": 0
            },
            "description": new GameText("+{%_Hourly_Lumi_Gains_at_the_Menagerie!"),
            "bonusKey": "7lumiadd",
            "requirements": [
                {
                    "item": "w7B10",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": 1,
            "costGrowth": undefined
        }),
        new AlchemyBubbleBase(227, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 0,
            "name": new GameText("MEDIOCRE_OBOLS"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("1_random_low-quality_Obol._Sure,_it'll_probably_be_a_crappy_bronze_Obol,_but_that's_not_bad_considering_youre_paying_with_water!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2.2
        }),
        new AlchemyBubbleBase(228, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 1,
            "name": new GameText("WEAK_UPG_STONE"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("`Slaps_roof_of_car`_This_bad_boy_can_upgrade_so_many_equipm..._wait,_how'd_a_car_get_in_here?_Gives_1_random_low-quality_Upgrade_Stone."),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2.1
        }),
        new AlchemyBubbleBase(229, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 2,
            "name": new GameText("DISTILLED_WATER"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("This_distilled_water_was_double-purified_by_running_it_through_thousands_of_diamonds!_So_yea,_it's_just_regular_water,_but_more_expensive."),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.37
        }),
        new AlchemyBubbleBase(230, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 3,
            "name": new GameText("ONE_MEASLY_GEM"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("1_Gem._Perfect_for_buying_things_in_the_Gem_Shop!_Sponsored_by_LavaFlame2's_Gem_Shop!'"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 7.5
        }),
        new AlchemyBubbleBase(231, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 4,
            "name": new GameText("STAR_BOOK"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("Gives_you_a_Star-Book!_It's_always_the_same_one,_but_it_comes_with_a_random_Max_Lv,_so_keep_buying_it_until_you_get_one_with_a_100_Lv_Max!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.3
        }),
        new AlchemyBubbleBase(232, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 5,
            "name": new GameText("EXP_BALLOON"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("A_small_exp_balloon._They_give_you_exp_in_whatever_skill_you're_currently_training!_Using_them_in_town_will_give_EXP_in_the_town_skill!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 15,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2.8
        }),
        new AlchemyBubbleBase(233, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 6,
            "name": new GameText("SMALL_DONATION"),
            "scaling": {
                "func": "1",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Your_donation_helps_starving_orphan_monsters._They_asked_for_food,_but_beggars_can't_be_choosers!_You_wont_get_anything_for_doing_this."),
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2
        }),
        new AlchemyBubbleBase(234, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 7,
            "name": new GameText("DECENT_OBOLS"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("1_random_low-quality_Obol,_except_this_time_the_'low'_was_rated_by_someone_with_higher_standards,_so_it's_more_like_medium_quality!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2.5
        }),
        new AlchemyBubbleBase(235, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 8,
            "name": new GameText("TALENT_POINT"),
            "scaling": {
                "func": "1",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("Gives_a_redeemable_talent_point_for_the_2nd_Talent Tab._Applies_to_all_characters._Also,_this_item's_cost_will_never_reset,_never_ever_ever!"),
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.3
        }),
        new AlchemyBubbleBase(236, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 9,
            "name": new GameText("GRAND_OBOLS"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("1_random_Obol._It_could_be_a_super_rare_gold_obol,_but_it's_most_likely_gonna_be_a_bronze_obol."),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 2.2
        }),
        new AlchemyBubbleBase(237, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 10,
            "name": new GameText("BARGAIN_TAG"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("Lowers_the_cost_of_the_next_bubble_you_upgrade_by_25%!_Can_stack_multiple_times,_but_max_is_90%_off."),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.19
        }),
        new AlchemyBubbleBase(238, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 11,
            "name": new GameText("DENSE_WATER"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("Sourced_from_the_bottom_of_the_Great_Trench,_dont_drink_this_or_you'll_become_dummy_thicc_or_whatever!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.37
        }),
        new AlchemyBubbleBase(239, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 12,
            "name": new GameText("A_PAIR_OF_GEMS"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 2
            },
            "description": new GameText("2_Gems._Thats_two_steps_closer_to_buying_everything_in_Gem_Shop!_Sure_are_a_lot_of_steps_for_that_one_though..."),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 10.5
        }),
        new AlchemyBubbleBase(240, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 13,
            "name": new GameText("EMPTY_SPACE"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("There's_nothing_here_buddy,_but_that_ain't_gon_stop_me_from_selling_it_to_ya!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1
        }),
        new AlchemyBubbleBase(241, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 14,
            "name": new GameText("EMPTY_SPACE"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("This_is_EXTRA_rare_nothing,_sure_ain't_going_for_cheap!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1
        }),
        new AlchemyBubbleBase(242, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 15,
            "name": new GameText("EMPTY_SPACE"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("There's_nothing_here_buddy,_but_that_ain't_gon_stop_me_from_selling_it_to_ya!"),
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1
        }),
        new AlchemyBubbleBase(243, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 16,
            "name": new GameText("LUMINOUS_SHELL"),
            "scaling": {
                "func": "0",
                "x1": 1,
                "x2": 0
            },
            "description": new GameText("Gives_+1_Shell_for_the_Luminous_Menagerie._That_cost_isn't_a_glitch,_this_is_some_late_game_stuff..._this_item's_cost_will_never_reset!"),
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "4",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 3.7
        }),
        new AlchemyBubbleBase(244, <AlchemyBubbleModel>{
            "bonusCurve": undefined,
            "cauldron": "Liquid Shop",
            "index": 17,
            "name": new GameText("TALENT_POINT"),
            "scaling": {
                "func": "1",
                "x1": 1,
                "x2": 1
            },
            "description": new GameText("Gives_a_redeemable_talent_point_for_the_3rd_Talent Tab._Applies_to_all_characters._This_item's_cost_will_reset_every_50,000,000_years."),
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ],
            "chance": undefined,
            "costGrowth": 1.27
        })    
]
}
