import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';
import { TalentDetailModel } from '../model/talentDetailModel';

export class TalentDetailBase { constructor(public index: number, public data: TalentDetailModel) { } }



export const initTalentDetailRepo = () => {
    return [    
        new TalentDetailBase(0, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.15,
                "round": "",
                "formula": ""
            },
            "id": 0,
            "name": "Health Booster",
            "description": new GameText("Increases_Max_HP_by_{"),
            "bonus": new GameText("+{_HP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(1, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.1,
                "round": "",
                "formula": ""
            },
            "id": 1,
            "name": "Mana Booster",
            "description": new GameText("Increases_Max_MP_by_{,_which_is_used_to_cast_Class_Attacks"),
            "bonus": new GameText("+{_MP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.1
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(2, <TalentDetailModel>{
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
            "id": 2,
            "name": "Experience Booster",
            "description": new GameText("Boosts_EXP_gain_by_{%|(Only_affects_exp_gained|from_defeating_monsters)"),
            "bonus": new GameText("+{%_Exp"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(3, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.8,
                "x2": 0.2,
                "round": "",
                "formula": ""
            },
            "id": 3,
            "name": "Spare Change",
            "description": new GameText("All_Regular_Monsters_drop|{%_more_money|"),
            "bonus": new GameText("+{%_Money"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.8,
                "x2": 0.2
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(4, <TalentDetailModel>{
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
            "id": 4,
            "name": "Beginners Luck",
            "description": new GameText("Boosts_Rare_Drop_Chance|by_{%"),
            "bonus": new GameText("+{%_Rare_Drop_Chance"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": 0,
                "x2": 0
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(5, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 5,
            "name": "Sharpened Axe",
            "description": new GameText("Increases_Base_Weapon_Power_by_{._This_increases_damage!!"),
            "bonus": new GameText("+{_Base_Weapon_Power"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.4,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(6, <TalentDetailModel>{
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
            "id": 6,
            "name": "Gilded Sword",
            "description": new GameText("Boosts_Damage_dealt|to_all_monsters_by_{%"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(7, <TalentDetailModel>{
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
            "id": 7,
            "name": "Kapow!",
            "description": new GameText("Increases_Crit_Damage|by_{%"),
            "bonus": new GameText("+{%_Crit_Dmg"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(8, <TalentDetailModel>{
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
            "id": 8,
            "name": "Star Player",
            "description": new GameText("Gives_{_Star_Talent_Points._Star_Talents_are_found_later_in_the_game"),
            "bonus": new GameText("+1_Star_Talent_Point"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(9, <TalentDetailModel>{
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
            "id": 9,
            "name": "Bucklered Up",
            "description": new GameText("Increases_Total_Defense_by_+{%"),
            "bonus": new GameText("+{%_Total_DEF"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(10, <TalentDetailModel>{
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
            "id": 10,
            "name": "Fist of Rage",
            "description": new GameText("Increases_your_Base_STR_by_{"),
            "bonus": new GameText("+{_STR"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(11, <TalentDetailModel>{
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
            "id": 11,
            "name": "Quickness Boots",
            "description": new GameText("Increases_your_Base_AGI_by_{"),
            "bonus": new GameText("+{_AGI"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(12, <TalentDetailModel>{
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
            "id": 12,
            "name": "Book of the Wise",
            "description": new GameText("Increases_your_Base_WIS_by_{"),
            "bonus": new GameText("+{_WIS"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(13, <TalentDetailModel>{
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
            "id": 13,
            "name": "Lucky Clover",
            "description": new GameText("Increases_your_Base_LUK_by_{"),
            "bonus": new GameText("+{_LUK"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(14, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 14,
            "name": "Blah",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(15, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 15,
            "name": "Indiana Attack",
            "description": new GameText("Whip_forward,_dealing_{%_dmg_and_pulling_in_up_to_}_monsters."),
            "bonus": new GameText("+{%_Dmg_&_+}_Mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 50,
                "x2": 1
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 30
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 30,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(16, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.6,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 16,
            "name": "Breakin' The Bank",
            "description": new GameText("Multiplies_value_of_all_coins_on_ground_by_{x."),
            "bonus": new GameText("+{x_Multi"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 0.6,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(17, <TalentDetailModel>{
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
            "id": 17,
            "name": "Supernova Player",
            "description": new GameText("Gives_{_Star_Talent_Points."),
            "bonus": new GameText("+1_Star_Talent_Point"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(18, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 18,
            "name": "Two Punch Man",
            "description": new GameText("Regular_punches_do_+{%_more_damage_and_also_hit_a_2nd_time_for_}%_damage"),
            "bonus": new GameText("+{%_Dmg_&_+}%_2nd_Dmg"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.6,
                "x2": 0
            },
            "second": {
                "func": "intervalAdd",
                "x1": 25,
                "x2": 3
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 3,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(19, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 19,
            "name": "Gimme Gimme",
            "description": new GameText("Monsters_have_a_{%_chance_to_drop_2x_loot_for_}_Minutes"),
            "bonus": new GameText("+{%_Chance_&_+}_Minutes"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 80,
                "x2": 60
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(20, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 20,
            "name": "Lucky Hit",
            "description": new GameText("LUK's_effect_on_Damage_is_increased_by_{%"),
            "bonus": new GameText("+{%_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.4,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(21, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 220,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 21,
            "name": "F'luk'ey Fabrics",
            "description": new GameText("All_Equipment_gives_{%_more_LUK_than_what's_listed"),
            "bonus": new GameText("+{%_more_LUK_from_equips"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 220,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(22, <TalentDetailModel>{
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
            "id": 22,
            "name": "Chaching!",
            "description": new GameText("Straight_up_cash,_yo._+{%_more_to_be_exact."),
            "bonus": new GameText("+{%_Mo_Money"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(23, <TalentDetailModel>{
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
            "id": 23,
            "name": "Lucky Horseshoe",
            "description": new GameText("+{_base_LUK"),
            "bonus": new GameText("+{_LUK"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(24, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 24,
            "name": "Curse Of Mr Looty Booty",
            "description": new GameText("+{%_Drop_rate,_and_-}%_Total_Damage._Cmon,_do_it!_Or_are_u_too_scared?"),
            "bonus": new GameText("+{%_Drop_&_-}%_Dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 70,
                "x2": 100
            },
            "second": {
                "func": "decay",
                "x1": 120,
                "x2": 100
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 100,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(25, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 25,
            "name": "Its Your Birthday!",
            "description": new GameText("Drops_some_random_reward._Has_a_{%_chance_to_have_no_cooldown!"),
            "bonus": new GameText("+{%_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 35,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(26, <TalentDetailModel>{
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
            "id": 26,
            "name": "Cmon Out Crystals",
            "description": new GameText("+{%_Crystal_Mob_spawn_chance"),
            "bonus": new GameText("+{%_Spawn_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 300,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(27, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 36,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 27,
            "name": "Reroll Pls",
            "description": new GameText("{%_Chance_to_get_a_reroll_on_AFK_rewards._Can_trigger_multiple_times!"),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 36,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(28, <TalentDetailModel>{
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
            "id": 28,
            "name": "Cards Galore",
            "description": new GameText("+{%_Card_Drop_Chance._As_with_all_card_drop_bonuses,_this_affects_AFK_too."),
            "bonus": new GameText("+{%_Card_Drop_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(29, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 29,
            "name": "Rares Everywhere!",
            "description": new GameText("Items_in_all_Rare_Drop_Tables_are_{%_more_likely_to_drop!"),
            "bonus": new GameText("+{%_Rare_Drop_Table_Items"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(30, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 100,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 30,
            "name": "Coin Toss",
            "description": new GameText("Throws_a_coin_which_deals_{%_Dmg._Damage_also_increases_the_more_money_you_have"),
            "bonus": new GameText("+{%_Dmg"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 100,
                "x2": 1
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(31, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 31,
            "name": "Skillage Damage",
            "description": new GameText("+{%_DMG_for_every_5_levels_of_your_lowest_LV_Skill"),
            "bonus": new GameText("+{%_DMG"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(32, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 32,
            "name": "Printer Go Brrr",
            "description": new GameText("Print_{_Hours_of_printer_samples_instantly._}%_chance_to_have_no_cooldown!"),
            "bonus": new GameText("{_Hours_&_+}%_No_CD_chance"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 40
            },
            "second": {
                "func": "decay",
                "x1": 95,
                "x2": 60
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 95,
                "x2": 60,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(33, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 4,
                "round": "",
                "formula": ""
            },
            "id": 33,
            "name": "Triple Jab",
            "description": new GameText("Punches_now_hit_a_3rd_time_for_{%_dmg._The_other_hits_do_+}%_more_Dmg"),
            "bonus": new GameText("+{%_3rd_Dmg_&_+}_other_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 20,
                "x2": 4
            },
            "second": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(34, <TalentDetailModel>{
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
            "id": 34,
            "name": "One Step Ahead",
            "description": new GameText("Check-Mate!_+{_Points_for_the_Vee_Man!"),
            "bonus": new GameText("Pawn_to_B{"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(35, <TalentDetailModel>{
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
            "id": 35,
            "name": "Lucky Charms",
            "description": new GameText("LUK's_effect_on_Class_EXP_Gain_is_increased_by_{%"),
            "bonus": new GameText("+{%_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(36, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 36,
            "name": "Clever Clover Obols",
            "description": new GameText("Obols_give_+{%_more_LUK_than_what's_listed"),
            "bonus": new GameText("+{%_more_LUK_from_Obols"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(37, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 37,
            "name": "Skilliest Statue",
            "description": new GameText("'EhExPee',_'Kachow',_and_'Feasty'_statues_give_{%_higher_bonuses"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(38, <TalentDetailModel>{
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
            "id": 38,
            "name": "Bliss N Chips",
            "description": new GameText("+{_Max_LV_to_'Happy_Dude',_and_+}_Max_LV_to_Lucky_Horseshoe"),
            "bonus": new GameText("+{_Max_LV_&_+}_Max_LV"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(39, <TalentDetailModel>{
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
            "id": 39,
            "name": "Colloquial Containers",
            "description": new GameText("Each_Lv_of_'Lotto_Skills'_Bubble_raises_max_Lv_of_'Sleepin_On_The_Job'_Talent,_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_for_Sleep_On_Job"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(40, <TalentDetailModel>{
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
            "id": 40,
            "name": "Maestro Transfusion",
            "description": new GameText("+{%_Skill_EXP_Gain,_and_-}%_Skill_Efficiency._Affects_all_Skills."),
            "bonus": new GameText("+{%_EXP_gain_&_-}%_Efficiency"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2.5,
                "x2": 0
            },
            "second": {
                "func": "decay",
                "x1": 120,
                "x2": 100
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 100,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(41, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 99,
                "x2": 72,
                "round": "",
                "formula": ""
            },
            "id": 41,
            "name": "Crystal Countdown",
            "description": new GameText("Killing_a_Crystal_or_Giant_lowers_REQ_Exp_of_a_random_skill_by_2%._Stacks_up_to_{%."),
            "bonus": new GameText("+{%_max_exp_reduction"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 99,
                "x2": 72
            },
            "second": {
                "func": "add",
                "x1": 10,
                "x2": 1
            },
            "secondCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 1,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(42, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 42,
            "name": "Left Hand of Learning",
            "description": new GameText("+{%_Skill_EXP_Gain_for_your_other_characters,_if_their_Skill_LV_is_lower_than_Maestro's."),
            "bonus": new GameText("+{%_Skill_EXP_to_family"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(43, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 43,
            "name": "Right Hand of Action",
            "description": new GameText("+{%_Skill_Efficiency_for_your_other_characters,_if_their_Skill_LV_is_lower_than_Maestro's."),
            "bonus": new GameText("+{%_Skill_Eff_to_family"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(44, <TalentDetailModel>{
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
            "id": 44,
            "name": "Jman Was Better",
            "description": new GameText("+{_Talent_Points_for_the_'Journeyman'_tab._Maestro_not_worth_the_wait,_eh?"),
            "bonus": new GameText("+1_Journeyman_Point"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(45, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 45,
            "name": "Void Trial Rerun",
            "description": new GameText("Begin_a_Speedrun,_lasts_for_{s._Gives_}_Void_Talent_Pts_per_portal_unlocked_from_kills."),
            "bonus": new GameText("+{s_Speedrun_Total_Time"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 150,
                "x2": 1.5
            },
            "second": {
                "func": "bigBase",
                "x1": 30,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 0,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(46, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 250,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 46,
            "name": "Void Radius",
            "description": new GameText("Hits_every_mob_within_{px._Also_gives_+}%_Multikill_Per_Tier_for_20_sec_if_speedrunning."),
            "bonus": new GameText("+{px_hit_range"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 250,
                "x2": 2
            },
            "second": {
                "func": "bigBase",
                "x1": 400,
                "x2": 5
            },
            "secondCurve": {
                "kind": "add",
                "per": 5,
                "base": 400,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(47, <TalentDetailModel>{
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
            "id": 47,
            "name": "Bossing Vain",
            "description": new GameText("Boss_kills_count_as_portals._Also,_each_unique_boss_kill_during_the_speedrun_makes_mobs_respawn_+}%_faster"),
            "bonus": new GameText("+}%_Bonus_per_Boss_Kill"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 100,
                "x2": 0
            },
            "second": {
                "func": "decay",
                "x1": 80,
                "x2": 200
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 200,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(48, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 3,
                "round": "",
                "formula": ""
            },
            "id": 48,
            "name": "Quad Jab",
            "description": new GameText("Punches_now_hit_a_4th_time_for_{%_dmg._The_other_hits_do_+}%_more_Dmg"),
            "bonus": new GameText("+{%_4th_Dmg_&_+}_other_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 15,
                "x2": 3
            },
            "second": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(49, <TalentDetailModel>{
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
            "id": 49,
            "name": "Enhancement Eclipse",
            "description": new GameText("Enhances_a_new_Talent_for_another_class_every_25_points_invested,_up_to_250."),
            "bonus": new GameText("New_Enhancement_every_25_Pts"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(50, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 50,
            "name": "Power Orb",
            "description": new GameText("+{%_DMG_for_all_characters,_for_every_50_Class_LV_they_are_over_200."),
            "bonus": new GameText("+{%_DMG_per_50_Class_LV"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(51, <TalentDetailModel>{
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
            "id": 51,
            "name": "Eternal Str",
            "description": new GameText("+{_base_STR_for_all_characters._Also_+}_max_LV_to_'Fist_of_Rage'"),
            "bonus": new GameText("+{_base_STR_and_Max_LV"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(52, <TalentDetailModel>{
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
            "id": 52,
            "name": "Eternal Agi",
            "description": new GameText("+{_base_AGI_for_all_characters._Also_+}_max_LV_to_'Quickness_Boots'"),
            "bonus": new GameText("+{_base_AGI_and_Max_LV"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(53, <TalentDetailModel>{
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
            "id": 53,
            "name": "Eternal Wis",
            "description": new GameText("+{_base_WIS_for_all_characters._Also_+}_max_LV_to_'Book_of_the_Wise'"),
            "bonus": new GameText("+{_base_WIS_and_Max_LV"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(54, <TalentDetailModel>{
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
            "id": 54,
            "name": "Eternal Luk",
            "description": new GameText("+{_base_LUK_for_all_characters._Also_+}_max_LV_to_'Lucky_Horseshoe'"),
            "bonus": new GameText("+{_base_LUK_and_Max_LV"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(55, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 400,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 55,
            "name": "Exp Cultivation",
            "description": new GameText("+{%_Class_EXP_for_all_characters."),
            "bonus": new GameText("+{%_Class_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 400,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(56, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 56,
            "name": "Voodoo Statufication",
            "description": new GameText("All_statues_give_{%_higher_Bonuses_to_all_characters"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(57, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 57,
            "name": "Species Epoch",
            "description": new GameText("+{%_Critters_and_Souls_per_combined_Trapping_and_Worship_LV_above_100"),
            "bonus": new GameText("+{%_Critters_and_Souls"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 10,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(58, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 58,
            "name": "Master Of The System",
            "description": new GameText("+{%_Multikill_per_tier_per_5_maps_of_Speedrun_highscore._Applies_to_all_characters."),
            "bonus": new GameText("+{%_Multikill_per_Tier"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(59, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.1,
                "x2": 220,
                "round": "",
                "formula": ""
            },
            "id": 59,
            "name": "Blood Marrow",
            "description": new GameText("+{%_Multiplicative_Meal_Cooking_Spd_per_total_LV_of_all_Meals_upgraded_on_the_Dinner_Table_Menu"),
            "bonus": new GameText("+{%_Meal_Spd_per_Upg_LV"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 2.1,
                "x2": 220
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(60, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 60,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(61, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 61,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(62, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 62,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(63, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 63,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(64, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 64,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(65, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 65,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(66, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 66,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(67, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 67,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(68, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 68,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(69, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 69,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(70, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 70,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(71, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 71,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(72, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 72,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(73, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 73,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(74, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 74,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(75, <TalentDetailModel>{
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
            "id": 75,
            "name": "Happy Dude",
            "description": new GameText("Increases_Exp_Gain_for_all_Skills_by_{%"),
            "bonus": new GameText("+{%_Exp_Gain"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(76, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 76,
            "name": "Knucklebuster",
            "description": new GameText("Increases_Critical_Hit_Damage_by_{%"),
            "bonus": new GameText("+{%_Critical_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(77, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 77,
            "name": "Feather Flight",
            "description": new GameText("Increases_Movement_Speed_by_{%"),
            "bonus": new GameText("+{%_Move_Speed"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(78, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 78,
            "name": "Extra Bags",
            "description": new GameText("Carry_Capacity_for_materials_is_increased_by_{%"),
            "bonus": new GameText("+{%_Mat_Carry_Cap"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(79, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 21,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 79,
            "name": "Sleepin' On The Job",
            "description": new GameText("AFK_Gains_Rate_for_Fighting_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 21,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(80, <TalentDetailModel>{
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
            "id": 80,
            "name": "Bullseye",
            "description": new GameText("Increases_base_Accuracy|when_attacking_all_monsters|by_{"),
            "bonus": new GameText("+{_Accuracy"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "_",
                "x1": undefined,
                "x2": undefined
            },
            "secondCurve": undefined
        }),
        new TalentDetailBase(81, <TalentDetailModel>{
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
            "id": 81,
            "name": "STR Summore",
            "description": new GameText("+{_Max_Talent_Level_for_'Fist_of_Rage'"),
            "bonus": new GameText("+{_Max_Lv"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(82, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 82,
            "name": "Kapow!",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(83, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 83,
            "name": "Bullseye",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(84, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 84,
            "name": "Filler",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(85, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.02,
                "round": "",
                "formula": ""
            },
            "id": 85,
            "name": "Brute Efficiency",
            "description": new GameText("Increases_the_total_efficiency_of_all_specialized_skills_by_{%"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.02
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(86, <TalentDetailModel>{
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
            "id": 86,
            "name": "Meat Shank",
            "description": new GameText("Damage_dealt_is_increased_by_{%_for_every_power_of_10_Max_HP_you_have"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(87, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 52,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 87,
            "name": "Critikill",
            "description": new GameText("Increases_Critical_Hit_Damage_by_{%"),
            "bonus": new GameText("+{%_Critical_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 52,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(88, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 88,
            "name": "Idle Brawling",
            "description": new GameText("AFK_Gains_Rate_for_Fighting_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(89, <TalentDetailModel>{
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
            "id": 89,
            "name": "Idle Skilling",
            "description": new GameText("AFK_Gains_Rate_for_all_Specialized_Skills_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(90, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 130,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 90,
            "name": "Power Strike",
            "description": new GameText("Slash_forward_dealing_{%|damage_to_up_to|2_monsters"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 130,
                "x2": 3
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(91, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 60,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 91,
            "name": "Whirl",
            "description": new GameText("Swing_your_weapon_around_you|dealing_{%_damage_to_up_to|}_monsters"),
            "bonus": new GameText("+{%_Damage_&_+}_Mobs_Hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 60,
                "x2": 1.5
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 40
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 40,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(92, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.5,
                "x2": 0.02,
                "round": "",
                "formula": ""
            },
            "id": 92,
            "name": "Health Overdrive",
            "description": new GameText("Increase_max_HP_by_{%"),
            "bonus": new GameText("+{%_HP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.5,
                "x2": 0.02
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(93, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 110,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 93,
            "name": "Double Strike",
            "description": new GameText("Basic_Attacks_with_Warrior_Weapons_have_a_{%_chance_to_hit_twice"),
            "bonus": new GameText("{%_Double_Hit_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 110,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(94, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 15,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 94,
            "name": "Firmly Grasp It",
            "description": new GameText("Temporarily_boosts_base_STR_by_{_for_}_minutes"),
            "bonus": new GameText("+{_STR_&_+}_Mins"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 15,
                "x2": 1
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 4
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 4,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(95, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 95,
            "name": "Strength In Numbers",
            "description": new GameText("STR's_effect_on_both_Damage_and_HP_is_increased_by_{%"),
            "bonus": new GameText("+{%_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.75,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(96, <TalentDetailModel>{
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
            "id": 96,
            "name": "'str'ess Tested Garb",
            "description": new GameText("All_Equipment_gives_{%_more_STR_than_what's_listed"),
            "bonus": new GameText("+{%_more_STR_from_equips"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(97, <TalentDetailModel>{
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
            "id": 97,
            "name": "Carry A Big Stick",
            "description": new GameText("The_effect_Weapon_Power_has_on_Damage_Dealt_is_increased_by_{%"),
            "bonus": new GameText("+{%_Weapon_Power_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(98, <TalentDetailModel>{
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
            "id": 98,
            "name": "Absolute Unit",
            "description": new GameText("+{_base_STR"),
            "bonus": new GameText("+{_STR"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(99, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 55,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 99,
            "name": "Haungry For Gold",
            "description": new GameText("Golden_Food_bonuses_are_increased_by_{%"),
            "bonus": new GameText("+{%_Bonus"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 55,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(100, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 100,
            "name": "Big Pick",
            "description": new GameText("Swings_forward_and_mines_the_rock_with_+{%_bonus_Mining_Efficiency"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 150,
                "x2": 15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(101, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 101,
            "name": "Copper Collector",
            "description": new GameText("Mining_Efficiency_is_increased_by_+{%_for_every_power_of_10_Copper_Ore_in_Storage_Chest."),
            "bonus": new GameText("+{%_efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(102, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 102,
            "name": "Motherlode Miner",
            "description": new GameText("+{%_base_multi-ore_drop_chance._This_can_trigger_up_to_4_times_in_a_row_per_swing."),
            "bonus": new GameText("+{%_Multi-Ore_Base_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(103, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 16,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 103,
            "name": "Tool Proficiency",
            "description": new GameText("Pickaxes_give_+{%_more_Mining_Power_than_whats_listed_for_every_10_Mining_Lv_you_have"),
            "bonus": new GameText("+{%_POW_per_10_Mining_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 16,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(104, <TalentDetailModel>{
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
            "id": 104,
            "name": "Tempestuous Emotions",
            "description": new GameText("Increases_Exp_Gain_for_all_Specialized_Skills_by_{%"),
            "bonus": new GameText("+{%_Exp_Gain"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(105, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "id": 105,
            "name": "Bear Swipe",
            "description": new GameText("A_big_ol'_bear_claw_swipes_up_to_5_monsters_in_front_of_you,_dealing_}%_damage"),
            "bonus": new GameText("+}%_dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 30
            },
            "second": {
                "func": "bigBase",
                "x1": 160,
                "x2": 1
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 160,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(106, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 106,
            "name": "Axe Hurl",
            "description": new GameText("Throws_axe_in_a_downward_arc,_which_deals_{%_dmg_to_up_to_}_monsters."),
            "bonus": new GameText("+{%_dmg_&_+}_mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 150,
                "x2": 1
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(107, <TalentDetailModel>{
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
            "id": 107,
            "name": "Mocking Shout",
            "description": new GameText("Every_0.5_sec,_monsters_move_toward_you_and_heal_for_{%_HP._Lasts_for_}_seconds"),
            "bonus": new GameText("+1%_heal,_+}_sec"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "bigBase",
                "x1": 20,
                "x2": 0.2
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(108, <TalentDetailModel>{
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
            "id": 108,
            "name": "No Pain No Gain",
            "description": new GameText("Reduces_max_HP_by_{%,_increases_damage_by_}%._Also,_you_take_double_damage."),
            "bonus": new GameText("-{%_HP_&_+}%_damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 30
            },
            "second": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(109, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 109,
            "name": "Monster Decimator",
            "description": new GameText("There_is_a_{%_chance_for_a_monster_kill_to_be_counted_as_double_for_opening_portals_and_killcount."),
            "bonus": new GameText("+{%_double_count_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(110, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 33,
                "round": "",
                "formula": ""
            },
            "id": 110,
            "name": "Apocalypse Zow",
            "description": new GameText("+{%_Dmg_for_every_monster_you_kill_over_100,000_times._Counts_}_monster_types"),
            "bonus": new GameText("+{%_Dmg_&_+1_mob_type"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 33
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(111, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 111,
            "name": "Fistful Of Obol",
            "description": new GameText("Obols_give_+{%_more_STR_than_what's_listed"),
            "bonus": new GameText("+{%_more_STR_from_Obols"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(112, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 112,
            "name": "Strongest Statues",
            "description": new GameText("'Power',_'Mining',_and_'Oceanman'_statues_give_{%_higher_bonuses"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(113, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 113,
            "name": "Blind Adrenaline",
            "description": new GameText("+}%_Damage._-}%_Mastery._Mastery_is_how_big_your_min_damage_is_compared_to_max."),
            "bonus": new GameText("+{%_Dmg_&_-}%_Mastery"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 50
            },
            "second": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(114, <TalentDetailModel>{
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
            "id": 114,
            "name": "Beefy Bottles",
            "description": new GameText("Each_Lv_of_'Warriors_Rule'_Bubble_raises_max_Lv_of_'CritiKill'_Talent,_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_for_Critikill_Talent"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(115, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.7,
                "base": 9.3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 115,
            "name": "Worming Undercover",
            "description": new GameText("{%_chance to wake_the_sleeper_agent_worm_within_the_fish,_letting_you_instantly_catch"),
            "bonus": new GameText("+1%_Chance"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 9.3,
                "x2": 0.7
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(116, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 12,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 116,
            "name": "Bobbin' Bobbers",
            "description": new GameText("+{%_Minigame_reward,_and_+1_Fishing_Power_per_pt_of_your_Highscore,_up_to_+}"),
            "bonus": new GameText("+{%_reward_&_+}_Cap"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 12,
                "x2": 3
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 3
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 3,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(117, <TalentDetailModel>{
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
            "id": 117,
            "name": "All Fish Diet",
            "description": new GameText("+{%_Fishing_EXP,_since_like,_fish_is_brain_food_and_so_it_makes_sense_that..._eh_forget_it."),
            "bonus": new GameText("+1.5%_Fishing_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(118, <TalentDetailModel>{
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
            "id": 118,
            "name": "Catching Some Zzz's",
            "description": new GameText("+{%_Away_Gains_for_Fishing_only._Just_fishing._It_totally_doesn't_boost_anything_else!"),
            "bonus": new GameText("+{%_Fishing_Away_Gains"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(119, <TalentDetailModel>{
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
            "id": 119,
            "name": "Back To Basics",
            "description": new GameText("+{_Talent_Points_for_the_'Warrior'_talent_tab,_and_+10_dmg_to_these_Talents'_feelings!"),
            "bonus": new GameText("+1_Talent_Pt"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(120, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 175,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 120,
            "name": "Shockwave Slash",
            "description": new GameText("Slash_forward,_causing_a_shockwave_which_deals_{%_dmg_to_up_to_}_enemies"),
            "bonus": new GameText("+{%_DMG_&_+}_Mobs_hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 175,
                "x2": 2
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 30
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 30,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(121, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 200,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 121,
            "name": "Daggerang",
            "description": new GameText("Throw_a_dagger_which_comes_right_back_to_you,_dealing_{%_Dmg_to_up_to_}_mobs"),
            "bonus": new GameText("+{%_DMG_&_+}_Mobs_hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 200,
                "x2": 1.5
            },
            "second": {
                "func": "intervalAdd",
                "x1": 4,
                "x2": 30
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 30,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(122, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 122,
            "name": "Bricky Skin",
            "description": new GameText("Block_{%_of_all_damage._Also,_passively_gives_+}_base_DEF_at_all_times,_even_when_not_in_use!"),
            "bonus": new GameText("+{%_Block,_+}_Base_DEF"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 20,
                "x2": 0.4
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 3
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 3,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(123, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 18,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 123,
            "name": "Mastery Up",
            "description": new GameText("+{%_Mastery._This_affects_how_big_your_minimum_damage_is_compared_to_max_damage!"),
            "bonus": new GameText("+{%_Mastery"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 18,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(124, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 124,
            "name": "Balanced Spirit",
            "description": new GameText("Boosts_Accuracy_and_DEF_by_+{%,_but_lowers_damage_by_-}%"),
            "bonus": new GameText("+{%_Acc/DEF,_-}%_Dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 50
            },
            "second": {
                "func": "decay",
                "x1": 39,
                "x2": 40
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 39,
                "x2": 40,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(125, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 11,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 125,
            "name": "Precision Power",
            "description": new GameText("+{%_Dmg_per_Refinery_Rank_if_accuracy_is_1.5x_higher_than_needed_for_100%_hit_chance"),
            "bonus": new GameText("+{%_Dmg_if_ACC_big"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 11,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(126, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 126,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(127, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 127,
            "name": "Shieldiest Statues",
            "description": new GameText("'Power',_'Mining',_and_'Defence'_statues_give_{%_higher_bonuses"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(128, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 128,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(129, <TalentDetailModel>{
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
            "id": 129,
            "name": "Blocky Bottles",
            "description": new GameText("Each_Lv_of_'Warriors_Rule'_Bubble_raises_max_Lv_of_'Meat_Shank'_Talent,_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_for_Meat_Shank"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(130, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 8,
                "round": "",
                "formula": ""
            },
            "id": 130,
            "name": "Refinery Throttle",
            "description": new GameText("Automatically_trigger_{_Refinery_Cycles._Still_costs_materials,_though."),
            "bonus": new GameText("+1_Cycle_Every_8_Lvs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 8
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(131, <TalentDetailModel>{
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
            "id": 131,
            "name": "Redox Rates",
            "description": new GameText("+{%_Build_Speed_per_power_of_10_Redox_Salts_in_your_Storage_Chest"),
            "bonus": new GameText("+{%_Build_Spd"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(132, <TalentDetailModel>{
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
            "id": 132,
            "name": "Sharper Saws",
            "description": new GameText("+{%_Construction_EXP_gain._More_like_Cogstruction_am_I_right_fellas?"),
            "bonus": new GameText("+{%_Construction_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(133, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 9,
                "x2": 75,
                "round": "",
                "formula": ""
            },
            "id": 133,
            "name": "Super Samples",
            "description": new GameText("+{%_Sample_Size_when_taking_Samples_for_the_3d_printer."),
            "bonus": new GameText("+{%_Sample_Size"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 9,
                "x2": 75
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(134, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 134,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(135, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 7,
                "x2": 15,
                "round": "",
                "formula": ""
            },
            "id": 135,
            "name": "Fired Up",
            "description": new GameText("Inflame_yourself_for_{s,_boosting_attack_spd._Basic_attacks_refresh_time_you_are_inflamed."),
            "bonus": new GameText("+{s_Inflame_Timer"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 7,
                "x2": 15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(136, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 300,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 136,
            "name": "Combustion",
            "description": new GameText("If_inflamed,_set_off_a_combustion_explosion_which_deals_{%_dmg_to_up_to_}_mobs_near_you"),
            "bonus": new GameText("+{%_DMG_&_+}_Mobs_hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 300,
                "x2": 1.5
            },
            "second": {
                "func": "intervalAdd",
                "x1": 13,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 13,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(137, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 40,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 137,
            "name": "Serrated Swipe",
            "description": new GameText("Slashes_repeatedly_if_you're_inflamed,_dealing_{%_dmg_to_a_max_of_}_mobs"),
            "bonus": new GameText("+{%_dmg_&_+}_Mob"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 40,
                "x2": 0.4
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(138, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 138,
            "name": "Ember Bear",
            "description": new GameText("Ignites_the_bear_claw,_boosting_max_mobs_hit_to_12_and_multihit_by_{%"),
            "bonus": new GameText("+{%_Claw_Multihit_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 250,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(139, <TalentDetailModel>{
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
            "id": 139,
            "name": "Ferocity Strike",
            "description": new GameText("Basic_Attacks_with_Warrior_Weapons_have_a_{%_chance_to_hit_again"),
            "bonus": new GameText("{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(140, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 140,
            "name": "Tough Steaks",
            "description": new GameText("+{_Weapon_Power_for_every_10_Cooking_Lvs_of_this_character."),
            "bonus": new GameText("+{_Wep_Power_per_10_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 10,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(141, <TalentDetailModel>{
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
            "id": 141,
            "name": "Charred Skulls",
            "description": new GameText("+{%_Kill_per_Kill_per_1000_STR._Each_kill_is_worth_more_for_opening_portals_and_Deathnote!"),
            "bonus": new GameText("+{%_Kill_Per_Kill_Per_1000"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(142, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 142,
            "name": "Skill Strengthen",
            "description": new GameText("STR_has_a_{%_larger_impact_on_Skill_Efficiency._Also,_+}_STR."),
            "bonus": new GameText("+{%_impact_&_}_STR"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 80
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 2
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 2,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(143, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 143,
            "name": "Overblown Testosterone",
            "description": new GameText("+{%_STR,_and_+}_Max_Talent_Lv_for_'Fist_of_Rage'"),
            "bonus": new GameText("+{%_STR_&_+}_Max_LV"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(144, <TalentDetailModel>{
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
            "id": 144,
            "name": "The Family Guy",
            "description": new GameText("+{%_larger_Family_Bonuses_than_what_is_displayed_from_bonuses_given_by_this_player"),
            "bonus": new GameText("+{%_Bonus"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(145, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 145,
            "name": "Taste Test",
            "description": new GameText("Finishes_all_recipes,_but_the_kitchens_keep_{%_of_the_fire."),
            "bonus": new GameText("+{%_of_the_Fire_Kept"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(146, <TalentDetailModel>{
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
            "id": 146,
            "name": "Apocalypse Chow",
            "description": new GameText("+{%_Cooking_EXP_and_Eff_for_every_mob_you_kill_over_1m_times_up_to_}_mobs"),
            "bonus": new GameText("+{%_Bonus_&_+}_Mob"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(147, <TalentDetailModel>{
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
            "id": 147,
            "name": "Waiting To Cool",
            "description": new GameText("+{%_Cooking_AFK_Gains_rate._Gotta_wait_for_things_to_cool_by_the_window_sill!"),
            "bonus": new GameText("+{%_AFK_Gains_rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(148, <TalentDetailModel>{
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
            "id": 148,
            "name": "Overflowing Ladle",
            "description": new GameText("Ladles_used_on_this_character_give_+{%_more_AFK_time_than_normal"),
            "bonus": new GameText("+{%_Better_Ladles"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(149, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "id": 149,
            "name": "Symbols Of Beyond ~r",
            "description": new GameText("+{_Lv_for_all_talents_higher_than_Lv_1._This_bonus_goes_up_every_20_lvs"),
            "bonus": new GameText("+1_all_LVs_every_20_LVs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 20
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(150, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 150,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(151, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 151,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(152, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 152,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(153, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 153,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(154, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 154,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(155, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 155,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(156, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 156,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(157, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 157,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(158, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 158,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(159, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 159,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(160, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 160,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(161, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 161,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(162, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 162,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(163, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 163,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(164, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 164,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(165, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.15,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 165,
            "name": "Knightly Disciple",
            "description": new GameText("Spawn_a_knight_disciple_who_generates_shockwaves_for_{_sec."),
            "bonus": new GameText("+0.15_sec_duration"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 10,
                "x2": 0.15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(166, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 100,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 166,
            "name": "Mega Mongorang",
            "description": new GameText("Your_daggerang_is_now_+{%_larger_in_size,_and_hits_up_to_}_more_mobs."),
            "bonus": new GameText("+{%_Size_&_+}_Mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 100,
                "x2": 2
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 25
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 25,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(167, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 167,
            "name": "Divine Intervention",
            "description": new GameText("While_active_if_all_mobs_on_screen_are_dead,_instantly_revive_all._Also_+{%_crit_dmg"),
            "bonus": new GameText("+{%_crit_dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(168, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 168,
            "name": "Orb Of Remembrance",
            "description": new GameText("+1%_active_EXP_and_Drop_Rate_per_mob_kill_shown_above_Orb._Orb_lasts_for_{_sec"),
            "bonus": new GameText("+0.4_sec_Duration"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 30,
                "x2": 0.4
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(169, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 169,
            "name": "Imbued Shockwaves",
            "description": new GameText("Every_basic_attack_with_a_spear_has_a_{%_chance_of_sending_out_a_shockwave."),
            "bonus": new GameText("+{%_shockwave_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(170, <TalentDetailModel>{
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
            "id": 170,
            "name": "Gamer Strength",
            "description": new GameText("+{_Weapon_Power_for_every_10_Gaming_Lvs_of_this_character."),
            "bonus": new GameText("+{_Wep_Power_per_10_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(171, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 171,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(172, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 172,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(173, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 173,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(174, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 174,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(175, <TalentDetailModel>{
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
            "id": 175,
            "name": "Undying Passion",
            "description": new GameText("+{%_Chance_to_get_Gaming_AFK_progress_when_claiming_AFK_gains,_but_not_from_candy."),
            "bonus": new GameText("+{%_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(176, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 176,
            "name": "1000 Hours Played",
            "description": new GameText("+{%_Gaming_EXP_gain_for_all_characters!"),
            "bonus": new GameText("+{%_Gaming_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(177, <TalentDetailModel>{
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
            "id": 177,
            "name": "Bitty Litty",
            "description": new GameText("+{%_Bits_gained_per_Gaming_LV,_no_matter_which_character_you're_on!"),
            "bonus": new GameText("+{%_bits_per_gaming_lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(178, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "id": 178,
            "name": "King Of The Remembered",
            "description": new GameText("+{%_printer_output_for_every_POW_10_kills_ever_done_with_the_rememberance_orb."),
            "bonus": new GameText("+{%_printer_output"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 5,
                "x2": 150
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(179, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 179,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(180, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 180,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(181, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 181,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(182, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 182,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(183, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 183,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(184, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 184,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(185, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 185,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(186, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 186,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(187, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 187,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(188, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 188,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(189, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 189,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(190, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 190,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(191, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 191,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(192, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 192,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(193, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 193,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(194, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 194,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(195, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 195,
            "name": "Wraith Form",
            "description": new GameText("Enter/Exit_Wraith_Form_to_collect_Bones_from_mobs,_while_coping_with_new_combat_stats._Also_gives_+{%_Wraith_DMG"),
            "bonus": new GameText("+{%_Wraith_Form_DMG"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 250,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(196, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 196,
            "name": "Grimoire",
            "description": new GameText("Opens_the_Grimoire,_which_upgrades_Wraith_Form_and_much_more._Also_gives_a_passive_+{%_boost_to_Bones_found."),
            "bonus": new GameText("+{%_Bones_Found"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(197, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 197,
            "name": "Sentinel Axes",
            "description": new GameText("All_axes_are_now_+{%_bigger_and_hits_}_more_mobs._You_also_throw_axes_every_basic_attack."),
            "bonus": new GameText("+{%_Size_&_+}_Mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 30,
                "x2": 0.4
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(198, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 198,
            "name": "Graveyard Shift",
            "description": new GameText("Spawns_a_Horde._When_killed,_respawns_and_boosts_Bones_found_by_+{%._Also_normal_mobs_respawn_+}%_faster."),
            "bonus": new GameText("+{%_Bones_+}%_Respawn"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 3,
                "x2": 200
            },
            "second": {
                "func": "decay",
                "x1": 600,
                "x2": 120
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 600,
                "x2": 120,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(199, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 199,
            "name": "Detonation",
            "description": new GameText("{%_chance_to_trigger_a_combustion_explosion_when_defeating_a_horde._Also,_+}%_larger_combustion_range"),
            "bonus": new GameText("+{%_chance_&_+}%_range"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 300
            },
            "second": {
                "func": "decay",
                "x1": 200,
                "x2": 200
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 200,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(200, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 200,
            "name": "Marauder Style",
            "description": new GameText("+{%_Wraith_DMG_and_Accuracy_per_100_Grimoire_Upgrades_total"),
            "bonus": new GameText("+{%_DMG_&_Acc"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(201, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 201,
            "name": "Bulwark Style",
            "description": new GameText("+{%_Wraith_Defence_and_HP_per_100_Grimoire_Upgrades_total"),
            "bonus": new GameText("+{%_Defence_and_HP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(202, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 202,
            "name": "Famine O' Fish",
            "description": new GameText("+{%_Wraith_Crit_Chance,_and_+}%_Wraith_Crit_DMG,_per_POW_10_Fishing_Efficiency"),
            "bonus": new GameText("+{%_crit,_+}%_dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 4,
                "x2": 200
            },
            "second": {
                "func": "decay",
                "x1": 14,
                "x2": 170
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 14,
                "x2": 170,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(203, <TalentDetailModel>{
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
            "id": 203,
            "name": "Built Different",
            "description": new GameText("+{_base_STR"),
            "bonus": new GameText("+{_STR"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(204, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 204,
            "name": "Ribbon Winning",
            "description": new GameText("There's_a_{%_chance_to_get_an_extra_ribbon_every_day!_Works_for_all_players_of_course."),
            "bonus": new GameText("+{%_Xtra_Ribbon_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 300,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(205, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 205,
            "name": "Mass Irrigation",
            "description": new GameText("{x_Crop_Evo_chance._Also,_instagrows_give_2x_more_growth_for_selected_crop,_and_also_grow_all_crops_above_and_below!"),
            "bonus": new GameText("+{x_Crop_Evo_Chance"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 50,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(206, <TalentDetailModel>{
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
            "id": 206,
            "name": "Agricultural 'preciation",
            "description": new GameText("+{%_Farming_EXP_and_+{%_Land_Rank_EXP_gain._Works_on_all_characters!"),
            "bonus": new GameText("+{%_Farming_&_Rank_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(207, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 207,
            "name": "Dank Ranks",
            "description": new GameText("All_bonuses_in_Land_Rank_Database_gives_a_{x_higher_bonus!"),
            "bonus": new GameText("+{x_bonus"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 2,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(208, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 208,
            "name": "Wraith Overlord",
            "description": new GameText("+{%_DMG_MULTI_for_all_characters_per_POW_10_wraith_bones_ever_collected."),
            "bonus": new GameText("+{%_DMG_per_POW_10"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 2,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(209, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 209,
            "name": "Apocalypse Wow",
            "description": new GameText("+{%_Gold_Food_Effect_for_every_monster_you_kill_1_billion_times_on_this_class._Bonus_works_for_all_players!"),
            "bonus": new GameText("+{%_Gold_Food_effect"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 2,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(210, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 210,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(211, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 211,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(212, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 212,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(213, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 213,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(214, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 214,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(215, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 215,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(216, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 216,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(217, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 217,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(218, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 218,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(219, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 219,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(220, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 220,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(221, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 221,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(222, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 222,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(223, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 223,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(224, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 224,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(225, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 225,
            "name": "Castle Convene",
            "description": new GameText("Teleports_you_to_the_Royal_Castle._Also,_+{%_Resource_Collection_Rate_for_all_outposts!"),
            "bonus": new GameText("+{%_Resource_Collection"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 120,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(226, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 226,
            "name": "Royal Armory",
            "description": new GameText("Opens_the_Royal_Armory,_letting_you_spend_Royal_Resources_to_expand_your_Kingdom._Also,_+{%_Resource_Collection!"),
            "bonus": new GameText("+{%_Resource_Collection"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(227, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 15,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 227,
            "name": "Guardian Disciple",
            "description": new GameText("Spawn_a_Guardian_Disciple_for_{_sec,_who_throw_daggerangs_and_make_mobs_who_respawn_nearby_Regal_Mobs."),
            "bonus": new GameText("+0.1_sec_duration"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 15,
                "x2": 0.1
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(228, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 228,
            "name": "Orb Of Verisimilitude",
            "description": new GameText("The_Orb_lasts_+{_seconds_longer,_and_now_gets_+2_kills_from_Regal_Mobs."),
            "bonus": new GameText("+{s_Orb_Duration"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(229, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "id": 229,
            "name": "Regal Intervention",
            "description": new GameText("When_D.I._respawns_all_monsters,_there's_a_{%_chance_that_}_Regal_mobs_are_spawned_too!"),
            "bonus": new GameText("+{%_chance_&_+}_mobs"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 5,
                "x2": 150
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(230, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 230,
            "name": "Industrial Politics",
            "description": new GameText("All_outposts_get_a_{x_boost_to_their_Resource_Collection_Rate"),
            "bonus": new GameText("+{x_Resource_Collection"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 6,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(231, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 400,
                "round": "",
                "formula": ""
            },
            "id": 231,
            "name": "Warbound Politics",
            "description": new GameText("All_forms_of_clearing_mobs_to_build_outposts,_via_Militia_or_Yourself,_is_{x_more_effective"),
            "bonus": new GameText("+{x_Mob_Clearing"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 5,
                "x2": 400
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(232, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.6,
                "x2": 400,
                "round": "",
                "formula": ""
            },
            "id": 232,
            "name": "Aesthetic Politics",
            "description": new GameText("Monsters_in_outposts_drop_Marble_{x_more_often"),
            "bonus": new GameText("+{x_Marble_Drop_Rate"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 1.6,
                "x2": 400
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(233, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 233,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(234, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 110,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 234,
            "name": "Lil' Orblets",
            "description": new GameText("The_Orb_drops_1_orblet_every_1000_kills,_with_a_{%_chance_to_drop_two._Use_this_talent_to_open_the_Orblet_shop!"),
            "bonus": new GameText("+{%_chance_for_2x_Orblets"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 110,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(235, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 235,
            "name": "Amber Hoard",
            "description": new GameText("All_Spelunking_Shop_upgrades_are_{%_cheaper_for_every_total_Royal_Statue_LV_you_have."),
            "bonus": new GameText("{%_Cheaper_Upg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(236, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 236,
            "name": "Spelunking Specialty",
            "description": new GameText("+{%_Max_Stamina_and_}x_Spelunking_EXP_gain._This_works_on_all_characters!"),
            "bonus": new GameText("+{%_Max_&_}x_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 250
            },
            "second": {
                "func": "decayMulti",
                "x1": 15,
                "x2": 250
            },
            "secondCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 250,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(237, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 237,
            "name": "Pit O' Pages",
            "description": new GameText("{x_Spelunking_Efficiency_and_+}%_Spelunking_Speed_for_finding_Spelunky_Pages!_Works_on_all_chars."),
            "bonus": new GameText("{x_Eff_&_}%_Speed"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 5,
                "x2": 300
            },
            "second": {
                "func": "bigBase",
                "x1": 30,
                "x2": 2
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(238, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 400,
                "round": "",
                "formula": ""
            },
            "id": 238,
            "name": "Grand Vein",
            "description": new GameText("{x_higher_Grand_Discovery_Chance_in_Spelunking._Works_on_all_characters!"),
            "bonus": new GameText("{x_G.D._chance"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 20,
                "x2": 400
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(239, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "id": 239,
            "name": "Graded Rate",
            "description": new GameText("+{%_Drop_Rate_per_Resource_Grade_across_all_worlds."),
            "bonus": new GameText("+{%_DR_per_Grade"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 3,
                "x2": 500
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(240, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 240,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(241, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 241,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(242, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 242,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(243, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 243,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(244, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 244,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(245, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 245,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(246, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 246,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(247, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 247,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(248, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 248,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(249, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 249,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(250, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 250,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(251, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 251,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(252, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 252,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(253, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 253,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(254, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 254,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(255, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 255,
            "name": "Health Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(256, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 256,
            "name": "Mana Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(257, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 257,
            "name": "Knowledge Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(258, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 258,
            "name": "Spare Change",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(259, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 259,
            "name": "Beginners Luck",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(260, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 260,
            "name": "Sharpened Axe",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(261, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 261,
            "name": "Gilded Sword",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(262, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 262,
            "name": "Kapow!",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(263, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.02,
                "round": "",
                "formula": ""
            },
            "id": 263,
            "name": "Elusive Efficiency",
            "description": new GameText("Increases_the_total_efficiency_of_all_specialized_skills_by_{%"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.02
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(264, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 264,
            "name": "Bucklered Up",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(265, <TalentDetailModel>{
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
            "id": 265,
            "name": "Focused Soul",
            "description": new GameText("EXP_Gain_for_all_Specialized_Skills_is_increased_by_{%"),
            "bonus": new GameText("+{%_EXP_gain_in_Spec_Skills"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(266, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 266,
            "name": "Featherweight",
            "description": new GameText("Increases_Movement_Speed_by_{%_so_you_can_outrun_those_slowpoke_Warriors_and_Mages"),
            "bonus": new GameText("+{%_Move_Speed"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(267, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 27,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 267,
            "name": "I See You",
            "description": new GameText("Increases_Critical_Hit_Chance_by_{%"),
            "bonus": new GameText("+{%_Crit_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 27,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(268, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 268,
            "name": "Idle Shooting",
            "description": new GameText("AFK_Gains_Rate_for_Fighting_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(269, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 75,
                "round": "",
                "formula": ""
            },
            "id": 269,
            "name": "Broken Time",
            "description": new GameText("Production_Speed_in_all_Town_Skills_is_increased_by_{%"),
            "bonus": new GameText("+{%_Production_Speed"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 75
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(270, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 125,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 270,
            "name": "Piercing Arrow",
            "description": new GameText("Shoots_an_arrow_that_deals_{%_damage_to_up_to_}_monsters"),
            "bonus": new GameText("+{%_Damage_&_+}_Mobs_Hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 125,
                "x2": 2
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(271, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 271,
            "name": "Kung Fu Kick",
            "description": new GameText("Pushes_back_nearby_monsters_by_{_pixels_while_dealing_}%_damage"),
            "bonus": new GameText("+{_pixels_&_+}%_DMG"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 25,
                "x2": 1
            },
            "second": {
                "func": "bigBase",
                "x1": 60,
                "x2": 2
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 60,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(272, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.4,
                "x2": 0.01,
                "round": "",
                "formula": ""
            },
            "id": 272,
            "name": "Hema Overdrive",
            "description": new GameText("Increase_max_HP_and_max_MP_by_{%"),
            "bonus": new GameText("+{%_HP_and_MP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.4,
                "x2": 0.01
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(273, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 273,
            "name": "Strafe",
            "description": new GameText("Temporarily_boosts_Movement_Speed_by_{%_for_}_minutes"),
            "bonus": new GameText("+{%_Speed_&_+}_Mins"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 5,
                "x2": 0.3
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 15
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 15,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(274, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 274,
            "name": "Have Another!",
            "description": new GameText("Basic_Attacks_have_a_{%_chance_to_fire_1_additional_arrow"),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 120,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(275, <TalentDetailModel>{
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
            "id": 275,
            "name": "Talented Reinvestor",
            "description": new GameText("Gives_{_extra_Talent_Point_in_the_'Calm_Basics'_Talent_Tab"),
            "bonus": new GameText("+{_more_Pts_per_}_AGI"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(276, <TalentDetailModel>{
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
            "id": 276,
            "name": "Garb Of Un'agi'ng Quality",
            "description": new GameText("All_Equipment_gives_{%_more_AGI_than_what's_listed"),
            "bonus": new GameText("+{%_more_AGI_from_equips"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(277, <TalentDetailModel>{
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
            "id": 277,
            "name": "High Polymer Limbs",
            "description": new GameText("The_effect_Weapon_Power_has_on_Damage_Dealt_is_increased_by_{%"),
            "bonus": new GameText("+{%_Weapon_Power_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(278, <TalentDetailModel>{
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
            "id": 278,
            "name": "Sanic Speed",
            "description": new GameText("+{_base_AGI"),
            "bonus": new GameText("+{_AGI"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(279, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 65,
                "round": "",
                "formula": ""
            },
            "id": 279,
            "name": "Robbinghood",
            "description": new GameText("Monster_drop_rate_increased_by_{%"),
            "bonus": new GameText("+{%_rarity"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 65
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(280, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 280,
            "name": "Smeltin' Erryday",
            "description": new GameText("Every_kill_has_a_{%_chance_to_give_}_seconds_of_instant_forge_progress"),
            "bonus": new GameText("+{%_for_}_forge_secs"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 80
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 60
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 60,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(281, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 15,
                "round": "",
                "formula": ""
            },
            "id": 281,
            "name": "Acme Anvil",
            "description": new GameText("Get_1_Anvil_Production_Point,_and_also_gain_+{_extra_pts_every_10_Smithing_Lvs"),
            "bonus": new GameText("+{_extra_pts"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(282, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 90,
                "round": "",
                "formula": ""
            },
            "id": 282,
            "name": "Yea I Already Know",
            "description": new GameText("Start_with_{%_exp_per_250_AGI_when_you_lv_up_any_Specialized_Skill._Caps_at_}%."),
            "bonus": new GameText("+{%_Exp,_and_+}%_Cap"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 5,
                "x2": 90
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 10
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 10,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(283, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 75,
                "round": "",
                "formula": ""
            },
            "id": 283,
            "name": "Godly Creation",
            "description": new GameText("{%_chance_to_apply_a_special_bonus_to_any_equip_crafted_at_the_anvil._"),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 75
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(284, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 284,
            "name": "Veins Of The Infernal",
            "description": new GameText("Increases_Damage_Dealt_by_{%_every_10_Smithing_Levels_(Capped_at_Smithing_Lv_100)"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 35,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(285, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 15,
                "round": "",
                "formula": ""
            },
            "id": 285,
            "name": "Homing Arrows",
            "description": new GameText("Fires_{_arrows_into_the_air,_which_seek_out_nearby_monsters_and_deal_}%_damage"),
            "bonus": new GameText("+{_arrow_&_+}%_damage"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 15
            },
            "second": {
                "func": "bigBase",
                "x1": 27,
                "x2": 3
            },
            "secondCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(286, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "id": 286,
            "name": "Magic Shortbow",
            "description": new GameText("Magic_shortbows_fire_at_your_target,_and_up_to_{_nearby_monsters,_for_}%_damage"),
            "bonus": new GameText("+{_monsters_&_+}%_dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 20
            },
            "second": {
                "func": "bigBase",
                "x1": 47,
                "x2": 3
            },
            "secondCurve": {
                "kind": "add",
                "per": 3,
                "base": 47,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(287, <TalentDetailModel>{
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
            "id": 287,
            "name": "Flax Instastring",
            "description": new GameText("Basic_attacks_have_a_{%_chance_to_spawn_a_Magic_Shortbow."),
            "bonus": new GameText("+{%_trigger_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(288, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 19.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 288,
            "name": "Extendo Rangeo",
            "description": new GameText("Attack_range_is_increased_by_+{_Pixels,_and_+}%_accuracy,_for_a_few_minutes"),
            "bonus": new GameText("+{px_Range_&_+}_mins"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 19.5,
                "x2": 0.5
            },
            "second": {
                "func": "decay",
                "x1": 40,
                "x2": 60
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 60,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(289, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 289,
            "name": "Woah, That Was Fast!",
            "description": new GameText("All_attack_talent_cooldowns_are_{%_lower._No,_not_regular_attacks_lol"),
            "bonus": new GameText("+{%_lower_cooldowns"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(290, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 45,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 290,
            "name": "Speedna",
            "description": new GameText("+{%_Damage_for_every_15%_movement_spd_you_have_above_100%_(Capped_at_1000%_Spd)"),
            "bonus": new GameText("+{%_damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 45,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(291, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 135,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 291,
            "name": "Shoeful Of Obol",
            "description": new GameText("Obols_give_+{%_more_AGI_than_what_is_listed"),
            "bonus": new GameText("+{%_more_AGI"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 135,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(292, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 292,
            "name": "Shwifty Statues",
            "description": new GameText("'Speed',_'Anvil',_and_'Ol_Reliable'_statues_give_+{%_more_bonus"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(293, <TalentDetailModel>{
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
            "id": 293,
            "name": "Agi Again",
            "description": new GameText("+{_Max_Talent_Level_for_'Quickness_Boots'"),
            "bonus": new GameText("+{_Max_Lv"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(294, <TalentDetailModel>{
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
            "id": 294,
            "name": "Velocity Vessels",
            "description": new GameText("Each_Lv_of_'Archer_or_Bust'_Bubble_raises_max_Lv_of_'Featherweight',_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(295, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 295,
            "name": "Teleki'net'ic Logs",
            "description": new GameText("+{%_Catching_Efficiency_for_every_power_of_10_Oak_Logs_in_the_storage_chest"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(296, <TalentDetailModel>{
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
            "id": 296,
            "name": "Briar Patch Runner",
            "description": new GameText("AGI_has_a_+{%_larger_effect_on_Catching_Efficiency_than_normal"),
            "bonus": new GameText("+{%_effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(297, <TalentDetailModel>{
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
            "id": 297,
            "name": "Bug Enthusiast",
            "description": new GameText("+{%_Catching_EXP._You're_one_step_closer_to_figuring_out_how_butter_can_fly!"),
            "bonus": new GameText("+{%_Catching_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(298, <TalentDetailModel>{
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
            "id": 298,
            "name": "Sunset On The Hives",
            "description": new GameText("+{%_Away_Gain_for_Catching_Hint:Useful_for_when_you_idle_on_catching!"),
            "bonus": new GameText("+{%_Away_Gains"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(299, <TalentDetailModel>{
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
            "id": 299,
            "name": "Previous Points",
            "description": new GameText("+{_Talent_Points_for_the_'Archer'_talent_tab._But,what's_wrong_with_these_talents?"),
            "bonus": new GameText("+1_Talent_Pt"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(300, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 225,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 300,
            "name": "360 Noscope",
            "description": new GameText("Deal_{%_DMG_split_between_all_hit_monsters._The_more_mobs_hit,_the_less_dmg_done"),
            "bonus": new GameText("+{%_damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 225,
                "x2": 3
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(301, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 30,
                "round": "",
                "formula": ""
            },
            "id": 301,
            "name": "Bear Trap",
            "description": new GameText("Lay_down_{_bear_traps_that_deal_}%_dmg_when_a_monster_triggers_it"),
            "bonus": new GameText("+{_Traps_&_+}%_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 30
            },
            "second": {
                "func": "bigBase",
                "x1": 150,
                "x2": 2
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(302, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 55,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 302,
            "name": "Uwu Rawrrr",
            "description": new GameText("When_mobs_die,_their_respawn_time_is_{_seconds_faster!"),
            "bonus": new GameText("+{_seconds_faster"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 55,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(303, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 303,
            "name": "Stop Right There",
            "description": new GameText("Immobilizes_monsters_within_a_{_pixel_radius_of_you_for_}_seconds."),
            "bonus": new GameText("+{_pixels_&_+}_sec"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 150,
                "x2": 1.5
            },
            "second": {
                "func": "intervalAdd",
                "x1": 4,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(304, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 304,
            "name": "Have Another... Again!",
            "description": new GameText("Basic_Attacks_have_a_{%_chance_to_fire_1_more_arrow._Stacks_with_'Have_Another!'"),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 120,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(305, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 36,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 305,
            "name": "Looty Mc Shooty",
            "description": new GameText("+{%_Damage_for_every_50_items_you've_ever_found_on_any_of_your_players."),
            "bonus": new GameText("+{%_damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 36,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(306, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 306,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(307, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 307,
            "name": "Straightshot Statues",
            "description": new GameText("'Speed',_'Anvil',_and_'Bullseye'_statues_give_+{%_more_bonus"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(308, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 308,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(309, <TalentDetailModel>{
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
            "id": 309,
            "name": "Visibility Vessels",
            "description": new GameText("Each_Lv_of_'Archer_or_Bust'_Bubble_raises_max_Lv_of_'I_See_You',_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_for_ICU"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(310, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.25,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 310,
            "name": "Eagle Eye",
            "description": new GameText("Collect_&_set_all_traps,_but_only_get_{%_critters._}%_Exp_is_given_to_each_player."),
            "bonus": new GameText("+{%_Critters_&_+}%_XP"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 50,
                "x2": 0.25
            },
            "second": {
                "func": "bigBase",
                "x1": 40,
                "x2": 0.2
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 40,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(311, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 311,
            "name": "Invasive Species",
            "description": new GameText("+{%_Trapping_Efficiency_per_power_of_10_Froge_Critters_in_Storage"),
            "bonus": new GameText("+{%_Trap_Efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(312, <TalentDetailModel>{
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
            "id": 312,
            "name": "Shroom Bait",
            "description": new GameText("+{%_Trapping_Exp_Gain._Doesn't_affect_EXP_given_to_other_players_when_in_Eagle_Eye."),
            "bonus": new GameText("+{%_Trapping_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(313, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 313,
            "name": "Reflective Eyesight",
            "description": new GameText("{x_Shiny_Critter_chance._Triggers_again_every_10_Trapping_LVs"),
            "bonus": new GameText("+{x_Shiny_Chance"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 2,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(314, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 314,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(315, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.25,
                "base": 75,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 315,
            "name": "Ballista",
            "description": new GameText("Summons_a_giant_ballista,_which_fires_arrows_dealing_{%_dmg_to_up_to_}_mobs"),
            "bonus": new GameText("+{%_Dmg_&_+}_Mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 75,
                "x2": 1.25
            },
            "second": {
                "func": "intervalAdd",
                "x1": 4,
                "x2": 30
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 30,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(316, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 316,
            "name": "Suppressing Fire",
            "description": new GameText("Fire_off_a_spread_of_}_mini_cannonballs_that_deal_{%_Damage_each."),
            "bonus": new GameText("+{%_dmg_&_+}_balls_fired"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 20,
                "x2": 1
            },
            "second": {
                "func": "intervalAdd",
                "x1": 4,
                "x2": 33
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 33,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(317, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 200,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 317,
            "name": "Firebomb",
            "description": new GameText("Recklessly_throw_bombs_around_you,_which_explode_and_hit_up_to_}_mobs_for_{%_dmg"),
            "bonus": new GameText("+{%_dmg_&_+}_mobs_hit"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 200,
                "x2": 2
            },
            "second": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(318, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "id": 318,
            "name": "Pirate Flag",
            "description": new GameText("Kills_can_spawn_Plunderous_mobs,_with_x{_HP_and_+}%_EXP_and_Drop_reward"),
            "bonus": new GameText("+{%_active_EXP_and_Drop_Rate"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 10,
                "x2": 5
            },
            "second": {
                "func": "bigBase",
                "x1": 800,
                "x2": 20
            },
            "secondCurve": {
                "kind": "add",
                "per": 20,
                "base": 800,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(319, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 7,
                "round": "",
                "formula": ""
            },
            "id": 319,
            "name": "Plunder Ye Deceased",
            "description": new GameText("Kill_Plunderous_mob_to_enable_Coin_drops_for_{_sec,_which_respawn_mobs_and_auto_loot"),
            "bonus": new GameText("+1_sec_every_8_lvs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 20,
                "x2": 7
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(320, <TalentDetailModel>{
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
            "id": 320,
            "name": "Crew Rowing Strength",
            "description": new GameText("+{_Weapon_Power_for_every_10_Sailing_Lvs_of_this_character."),
            "bonus": new GameText("+{_Wep_Power_per_10_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(321, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 321,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(322, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 322,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(323, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 323,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(324, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 324,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(325, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 85,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "id": 325,
            "name": "Unending Loot Search",
            "description": new GameText("When_Loot_Pile_is_almost_full,_ships_can_upgrade_previous_chests_instead_of_filling_Pile."),
            "bonus": new GameText("+{%_chest_loot_(passive)"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 85,
                "x2": 150
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(326, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 326,
            "name": "Expertly Sailed",
            "description": new GameText("+{%_Sailing_EXP_gain_for_all_characters!"),
            "bonus": new GameText("+{%_Sailing_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(327, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 327,
            "name": "Captain Peptalk",
            "description": new GameText("All_captains_gain_+{%_more_exp_from_their_awesome_sailing_adventures!"),
            "bonus": new GameText("+{%_Captain_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 80,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(328, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "id": 328,
            "name": "Archlord Of The Pirates",
            "description": new GameText("+{%_EXP_and_Drop_Rate_per_POW_10_kills_of_Plunderous_Mobs._Applies_to_all_characters!"),
            "bonus": new GameText("+{%_EXP_and_Drop_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 6,
                "x2": 150
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(329, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 329,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(330, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 330,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(331, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 331,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(332, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 332,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(333, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 333,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(334, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 334,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(335, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 335,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(336, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 336,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(337, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 337,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(338, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 338,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(339, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 339,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(340, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 340,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(341, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 341,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(342, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 342,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(343, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 343,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(344, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 344,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(345, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 345,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(346, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 346,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(347, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 347,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(348, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 348,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(349, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 349,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(350, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 350,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(351, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 351,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(352, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 352,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(353, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 353,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(354, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 354,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(355, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 355,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(356, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 356,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(357, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 357,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(358, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 358,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(359, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 359,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(360, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 600,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 360,
            "name": "Cannonball",
            "description": new GameText("Fire_a_large_cannonball_forward,_dealing_{%_damage._It_also_explodes_for_100%_dmg"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 600,
                "x2": 6
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(361, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "id": 361,
            "name": "Boar Rush",
            "description": new GameText("Summons_a_boar_to_run_wildly_on_your_platform._Has_{_HP_and_deals_}%_DMG"),
            "bonus": new GameText("+{_HP_&_+}%_DMG"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 6,
                "x2": 20
            },
            "second": {
                "func": "bigBase",
                "x1": 75,
                "x2": 1.5
            },
            "secondCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 75,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(362, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 7,
                "x2": 17,
                "round": "",
                "formula": ""
            },
            "id": 362,
            "name": "Whale Wallop",
            "description": new GameText("Summon_up_to_{_whales_on_nearby_monsters,_who_mega_splash_for_}%_Dmg"),
            "bonus": new GameText("+{_Mobs_&_+}%_DMG"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 7,
                "x2": 17
            },
            "second": {
                "func": "bigBase",
                "x1": 30,
                "x2": 1
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(363, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 13,
                "round": "",
                "formula": ""
            },
            "id": 363,
            "name": "Nacho Party",
            "description": new GameText("Summon_a_nacho_box,_who_launches_{_cheesy_chips_per_minute,_dealing_}%_Dmg"),
            "bonus": new GameText("+{_CPM_&_+}%_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 15,
                "x2": 13
            },
            "second": {
                "func": "bigBase",
                "x1": 50,
                "x2": 1
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(364, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 364,
            "name": "Have Yet Anotha One",
            "description": new GameText("Basic_Attacks_have_a_{%_chance_to_fire_1_more_arrow._Stacks_with_others."),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 120,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(365, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 365,
            "name": "Animalistic Ferocity",
            "description": new GameText("+{_Weapon_Power_per_power_of_10_Mob_Power_of_mob_in_1st_slot_of_Stored_Mobs."),
            "bonus": new GameText("+{_Wep_Pow_Based_on_Mob_Pow"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 8,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(366, <TalentDetailModel>{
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
            "id": 366,
            "name": "Stacked Skulls",
            "description": new GameText("+{%_Kill_per_Kill_per_1000_AGI._Each_kill_is_worth_more_for_opening_portals_and_Deathnote!"),
            "bonus": new GameText("+{%_Kill_Per_Kill_Per_1000"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(367, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 367,
            "name": "Skill Ambidexterity",
            "description": new GameText("AGI_has_a_{%_larger_impact_on_Skill_Efficiency._Also,_+}_AGI."),
            "bonus": new GameText("+{%_impact_&_}_AGI"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 80
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 2
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 2,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(368, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 368,
            "name": "Adaptation Revelation",
            "description": new GameText("+{%_AGI,_and_+}_Max_Talent_Lv_for_'Quickness_Boots'"),
            "bonus": new GameText("+{%_AGI_&_+}_Max_LV"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(369, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 369,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(370, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 17,
                "round": "",
                "formula": ""
            },
            "id": 370,
            "name": "Arena Spirit",
            "description": new GameText("Get_unlimited_entries_to_the_Mob_Arena_for_{_mins._PASSIVE:_+}%_Mob_DMG"),
            "bonus": new GameText("+{_Min_&_+}%_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 5,
                "x2": 17
            },
            "second": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(371, <TalentDetailModel>{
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
            "id": 371,
            "name": "I Dream Of Peace And Egg",
            "description": new GameText("{%_Chance_to_get_3_eggs_per_10_hrs_of_AFK_claims,_up_to_100_hrs._Candy_wont_work_here."),
            "bonus": new GameText("+{%_Chance_for_Egg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(372, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 372,
            "name": "Shining Beacon Of Egg",
            "description": new GameText("+{%_Breeding_EXP_gain,_no_matter_which_player_you_hatch_eggs_on!"),
            "bonus": new GameText("+{%_Breeding_EXP"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(373, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.2,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 373,
            "name": "Curviture Of The Paw",
            "description": new GameText("{x_Higher_Mob_Power,_no_matter_which_player_you_hatch_eggs_on!"),
            "bonus": new GameText("+{x_Mob_Power_when_hatched"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 1.2,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(374, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "id": 374,
            "name": "Symbols Of Beyond ~g",
            "description": new GameText("+{_Lv_for_all_talents_higher_than_Lv_1._This_bonus_goes_up_every_20_lvs"),
            "bonus": new GameText("+1_all_LVs_every_20_LVs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 20
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(375, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 375,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(376, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 376,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(377, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 377,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(378, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 378,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(379, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 379,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(380, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 380,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(381, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 381,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(382, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 382,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(383, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 383,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(384, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 384,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(385, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 385,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(386, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 386,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(387, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 387,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(388, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 388,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(389, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 389,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(390, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 390,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(391, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 391,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(392, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 392,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(393, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 393,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(394, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 394,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(395, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 395,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(396, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 396,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(397, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 397,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(398, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 398,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(399, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 399,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(400, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 400,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(401, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 401,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(402, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 402,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(403, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 403,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(404, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 404,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(405, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 405,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(406, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 406,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(407, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 407,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(408, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 408,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(409, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 409,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(410, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 410,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(411, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 411,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(412, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 412,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(413, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 413,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(414, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 414,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(415, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 415,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(416, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 416,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(417, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 417,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(418, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 418,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(419, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 419,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(420, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 420,
            "name": "Tempest Form",
            "description": new GameText("Enter/Exit_Tempest_Form_to_defeat_abominations,_while_coping_with_new_combat_stats._Also_gives_+{%_Tempest_DMG"),
            "bonus": new GameText("+{%_Tempest_Form_DMG"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 250,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(421, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 421,
            "name": "Compass",
            "description": new GameText("Opens_the_Compass,_which_upgrades_Tempest_Form_and_much_more._Also_gives_a_passive_+{%_boost_to_Dust_found."),
            "bonus": new GameText("+{%_Dust_Found"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(422, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 175,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 422,
            "name": "Spirit Ballista",
            "description": new GameText("Ballista_now_shoots_3_arrows,_and_has_a_{%_faster_cooldown._You_also_shoot_a_ballista_arrow_every_basic_attack!"),
            "bonus": new GameText("+{%_Faster_CD"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 175,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(423, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 423,
            "name": "Eternal Hunt",
            "description": new GameText("Spawns_a_Spirit_Reindeer,_whose_death_brings_life_and_temporarily_boosts_dust_found_by_+{%_per_reindeer_kill"),
            "bonus": new GameText("+{%_Dust"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 3,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(424, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 600,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 424,
            "name": "Some Commandments",
            "description": new GameText("Uwu_Rawrrr_lasts_{%_longer,_}%_chance_to_double_summon_boars_&_nachos,_and_}%_faster_Whale_cooldown"),
            "bonus": new GameText("+{%_UWU,_+}%_double"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 600,
                "x2": 200
            },
            "second": {
                "func": "decay",
                "x1": 250,
                "x2": 500
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 500,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(425, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 425,
            "name": "Windborne",
            "description": new GameText("+{%_Tempest_Defence_and_Accuracy_per_100_Compass_Upgrades_total"),
            "bonus": new GameText("+{%_DEF_&_Acc"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(426, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 426,
            "name": "Elemental Mayhem",
            "description": new GameText("+{%_Tempest_Elemental_Damage_&_+}%_MultiShoot_Chance_per_100_Compass_Upgrades_total"),
            "bonus": new GameText("+{%_Dmg_&_+}%_MS"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 10,
                "x2": 250
            },
            "second": {
                "func": "decay",
                "x1": 10,
                "x2": 250
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 250,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(427, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 427,
            "name": "Pumpin' Power",
            "description": new GameText("+{%_Tempest_Critical_Hit_chance_per_25_Breedability_LVs_across_all_Breeding_Mobs"),
            "bonus": new GameText("+{%_Crit_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 2,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(428, <TalentDetailModel>{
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
            "id": 428,
            "name": "Unreal Agility",
            "description": new GameText("+{_base_AGI"),
            "bonus": new GameText("+{_AGI"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(429, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2.5,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 429,
            "name": "Shiny Medallions",
            "description": new GameText("Mobs_now_give_{x_Class_EXP_for_ALL_characters_if_you_own_their_medallion!_Use_this_talent_to_view_collection!"),
            "bonus": new GameText("+{x_EXP"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 2.5,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(430, <TalentDetailModel>{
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
            "id": 430,
            "name": "Price Recession",
            "description": new GameText("All_Ninja_Knowledge_Upgrades_are_{%_cheaper_per_10_total_upgrades_you_have!"),
            "bonus": new GameText("+{%_cheapness"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(431, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.1,
                "round": "",
                "formula": ""
            },
            "id": 431,
            "name": "Sneaky Skilling",
            "description": new GameText("For_all_ninjas,_+{%_Sneaking_EXP!_Oh,_additive_not_good_enough?_Fine,_also_}x_Sneaking_EXP!"),
            "bonus": new GameText("+{%_and_}x_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.1
            },
            "second": {
                "func": "decayMulti",
                "x1": 10,
                "x2": 400
            },
            "secondCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 400,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(432, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 432,
            "name": "Generational Gemstones",
            "description": new GameText("Adds_2_new_Sneaking_gemstones_to_find,_and_boosts_all_gemstone_bonuses_by_{x"),
            "bonus": new GameText("+{x_bonuses"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 3,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(433, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 433,
            "name": "Dustwalker",
            "description": new GameText("+{%_Coins_dropped_by_mobs_for_every_POW_10_dust_ever_collected,_for_all_characters!"),
            "bonus": new GameText("+{%_Coins"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(434, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.05,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 434,
            "name": "Slayer Abominator",
            "description": new GameText("For_every_abomination_you_kill,_all_characters_get_a_{x_Class_EXP_bonus..._this_will_get_MASSIVE..."),
            "bonus": new GameText("+{x_EXP"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 0.05,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(435, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 435,
            "name": "Health Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(436, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 436,
            "name": "Mana Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(437, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 437,
            "name": "Knowledge Booster",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(438, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 438,
            "name": "Spare Change",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(439, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 439,
            "name": "Beginners Luck",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(440, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 440,
            "name": "Sharpened Axe",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(441, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 441,
            "name": "Gilded Sword",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(442, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 442,
            "name": "Kapow!",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(443, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 443,
            "name": "Bullseye",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(444, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 444,
            "name": "Bucklered Up",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(445, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.02,
                "round": "",
                "formula": ""
            },
            "id": 445,
            "name": "Smart Efficiency",
            "description": new GameText("Increases_the_total_efficiency_of_all_specialized_skills_by_{%"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0.02
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(446, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 446,
            "name": "Overclocked Energy",
            "description": new GameText("Damage_dealt_is_increased_by_{%_for_every_power_of_10_Max_MP_you_have"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(447, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 17,
                "x2": 45,
                "round": "",
                "formula": ""
            },
            "id": 447,
            "name": "Farsight",
            "description": new GameText("Increases_Crit_Chance_by_{%_and_Crit_Dmg_by_}%"),
            "bonus": new GameText("+{%_Chance,_+}%_DMG"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 17,
                "x2": 45
            },
            "second": {
                "func": "decay",
                "x1": 33,
                "x2": 45
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 33,
                "x2": 45,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(448, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 448,
            "name": "Idle Casting",
            "description": new GameText("AFK_Gains_Rate_for_Fighting_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(449, <TalentDetailModel>{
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
            "id": 449,
            "name": "Active Afk'Er",
            "description": new GameText("AFK_Gains_Rate_for_all_Specialized_Skills_is_increased_by_{%"),
            "bonus": new GameText("+{%_AFK_Gains_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(450, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 200,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 450,
            "name": "Energy Bolt",
            "description": new GameText("Your_next_basic_attack_strikes_the_Targeted_Enemy_for_{%_Damage._You_MUST_have_a_wand_equipped_to_cast."),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 200,
                "x2": 3.5
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(451, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 130,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 451,
            "name": "Mini Fireball",
            "description": new GameText("Shoots_a_fireball_that_explodes_on_impact,_dealing_{%_damage"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 130,
                "x2": 1.5
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(452, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.5,
                "x2": 0.02,
                "round": "",
                "formula": ""
            },
            "id": 452,
            "name": "Mana Overdrive",
            "description": new GameText("Increase_max_MP_by_{%"),
            "bonus": new GameText("+{%_MP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.5,
                "x2": 0.02
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(453, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 453,
            "name": "Teleport",
            "description": new GameText("Move_forward_instantly_by_a_distance_of_{_Pixels"),
            "bonus": new GameText("+1_Pixel_Moved"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 25,
                "x2": 1
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(454, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 110,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "id": 454,
            "name": "You're Next",
            "description": new GameText("Basic_attacks_have_a_{%_chance_to_Mark_enemies,_who_then_take_}%_more_damage"),
            "bonus": new GameText("+{%_chance_&_+}%_dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 110,
                "x2": 25
            },
            "second": {
                "func": "bigBase",
                "x1": 35,
                "x2": 1
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 35,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(455, <TalentDetailModel>{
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
            "id": 455,
            "name": "Knowledge Is Power",
            "description": new GameText("The_effect_your_WIS_stat_has_on_Damage_is_increased_by_{%"),
            "bonus": new GameText("+{%_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(456, <TalentDetailModel>{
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
            "id": 456,
            "name": "Unt'wis'ted Robes",
            "description": new GameText("All_Equipment_gives_{%_more_WIS_than_what's_listed"),
            "bonus": new GameText("+{%_more_WIS_from_equips"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(457, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 457,
            "name": "Power Overwhelming",
            "description": new GameText("The_effect_Weapon_Power_has_on_Damage_Dealt_is_increased_by_{%"),
            "bonus": new GameText("+{%_Weapon_Power_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1.2,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(458, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 53,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 458,
            "name": "Free Meal",
            "description": new GameText("{%_Chance_for_food_to_not_be_consumed_when_it_otherwise_would_be"),
            "bonus": new GameText("+{%_Non-Consume_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 53,
                "x2": 40
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(459, <TalentDetailModel>{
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
            "id": 459,
            "name": "Individual Insight",
            "description": new GameText("+{_base_WIS"),
            "bonus": new GameText("+{_WIS"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(460, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 10,
                "round": "",
                "formula": ""
            },
            "id": 460,
            "name": "Log On Logs",
            "description": new GameText("For_{_Minutes,_trees_drop_}%_more_Logs_than_normal"),
            "bonus": new GameText("+{_Mins_&_+}%_more_Logs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 10
            },
            "second": {
                "func": "bigBase",
                "x1": 14,
                "x2": 1.86
            },
            "secondCurve": {
                "kind": "add",
                "per": 1.86,
                "base": 14,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(461, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 461,
            "name": "Leaf Thief",
            "description": new GameText("{%_Choppin_Efficiency_per_power_of_10_Grass_Leaves_in_your_Storage_Chest."),
            "bonus": new GameText("+{%_efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(462, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 462,
            "name": "Deforesting All Doubt",
            "description": new GameText("The_effect_your_WIS_stat_has_on_Choppin_Efficiency_is_increased_by_{%"),
            "bonus": new GameText("+{%_Effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.75,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(463, <TalentDetailModel>{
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
            "id": 463,
            "name": "Choppin It Up Ez",
            "description": new GameText("+{%_Minigame_Rewards,_and_+}%_Dmg_per_25_Pts_of_your_Minigame_Highscore"),
            "bonus": new GameText("+{%_Rewards_&_+}%_Dmg"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "decay",
                "x1": 5.7,
                "x2": 50
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5.7,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(464, <TalentDetailModel>{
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
            "id": 464,
            "name": "Inner Peace",
            "description": new GameText("Increases_Exp_Gain_for_all_Specialized_Skills_by_{%"),
            "bonus": new GameText("+{%_Exp_Gain"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(465, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 70,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 465,
            "name": "Ice Shards",
            "description": new GameText("Your_next_basic_attack_deals_{%_dmg_3_times,_and_freezes_all_nearby_mobs"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 70,
                "x2": 1
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(466, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 40,
                "round": "",
                "formula": ""
            },
            "id": 466,
            "name": "Floor Is Lava",
            "description": new GameText("Summon_{x2_volcanos_which_erupt_around_you,_dealing_}%_dmg"),
            "bonus": new GameText("+{_Volcano_&_+}%_Dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 40
            },
            "second": {
                "func": "bigBase",
                "x1": 120,
                "x2": 1
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 120,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(467, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 467,
            "name": "Tornado",
            "description": new GameText("Summon_a_tornado,_which_deals_{%_dmg_and_disappears_after_}_seconds"),
            "bonus": new GameText("+{%_Dmg_&_+}_sec"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 20,
                "x2": 0.3
            },
            "second": {
                "func": "intervalAdd",
                "x1": 4,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(468, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 468,
            "name": "Speedy Book",
            "description": new GameText("Getting_4@kills_in_4@sec_activates_'Speedy_Book'_boosting_attack_rate_by_{%_for_}_sec"),
            "bonus": new GameText("+{%_rate_&_}_sec"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 10,
                "x2": 0.2
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 15
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 15,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(469, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.35,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 469,
            "name": "Mana Is Life",
            "description": new GameText("{%_dmg_taken_is_dealt_to_MP._Also,_+}%_Multikill_per_Damage_Tier_(World_3_feature)"),
            "bonus": new GameText("+{%_dmg_&_}%_MK_per_Tier"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 25,
                "x2": 0.35
            },
            "second": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(470, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 470,
            "name": "Paperwork, Great...",
            "description": new GameText("+{%_Damage_for_every_10_Stamps_in_your_collection._Oink_Oink!"),
            "bonus": new GameText("+{%_damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 70,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(471, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 471,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(472, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 472,
            "name": "Staring Statues",
            "description": new GameText("'Exp',_'Lumberbob',_and_'Beholder'_statues_give_+{%_more_bonus"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(473, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 473,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(474, <TalentDetailModel>{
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
            "id": 474,
            "name": "Fuscia Flasks",
            "description": new GameText("Each_Lv_of_'Mage_is_Best'_Bubble_raises_max_Lv_of_'Overclocked_Energy',_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(475, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 35,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 475,
            "name": "Charge Syphon",
            "description": new GameText("Steal_charge_from_all_your_players,_giving_you_{%_of_it._+}%_Max_Charge_for_1_Min"),
            "bonus": new GameText("+{%_Steal,_+}%_Temp_Max"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 35,
                "x2": 0.3
            },
            "second": {
                "func": "bigBase",
                "x1": 4000,
                "x2": 1000
            },
            "secondCurve": {
                "kind": "add",
                "per": 1000,
                "base": 4000,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(476, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 476,
            "name": "Sooouls",
            "description": new GameText("+{%_Worship_Efficiency_per_power_of_10_Forest_Souls_in_your_Storage_Chest"),
            "bonus": new GameText("+{%_Worship_Eff."),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(477, <TalentDetailModel>{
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
            "id": 477,
            "name": "Bless Up",
            "description": new GameText("+{%_Worship_EXP_gain._Access_the_other_totems_faster!"),
            "bonus": new GameText("+{%_Worship_EXP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(478, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 478,
            "name": "Nearby Outlet",
            "description": new GameText("{x_Charge_rate._You_know,_for_Worship..._No,_not_for_your_phone."),
            "bonus": new GameText("+{x_Charge_Rate"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 1,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(479, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 479,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(480, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 17,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 480,
            "name": "Crazy Concoctions",
            "description": new GameText("Throws_1_of_4_potions,_with_a_potency_of_{%"),
            "bonus": new GameText("+{%_Potency"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 17,
                "x2": 3
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(481, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.6,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 481,
            "name": "Auspicious Aura",
            "description": new GameText("Casts_}_aura_which_heals_you_and_damages_monsters._The_aura_deals_{%_DMG"),
            "bonus": new GameText("+{%_Strength_&_+}_Auras"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 10,
                "x2": 0.6
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 35
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 35,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(482, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 125,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 482,
            "name": "Sizzling Skull",
            "description": new GameText("Fire_a_skull_which_bounces_around_dealing_{%_dmg_to_up_to_}_monsters"),
            "bonus": new GameText("+{%_dmg_&_+}_more_mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 125,
                "x2": 1
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(483, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 483,
            "name": "Tenteyecle",
            "description": new GameText("Killing_a_monster_has_a_{%_chance_to_reduce_attack_cooldowns_by_}_seconds"),
            "bonus": new GameText("+{%_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 200
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 200,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(484, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 484,
            "name": "Instant Invincibility",
            "description": new GameText("When_damaged,_you_will_stay_invincible_for_an_additional_+{_more_seconds"),
            "bonus": new GameText("+{_More_Seconds"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 5,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(485, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 485,
            "name": "Virile Vials",
            "description": new GameText("+{%_damage_dealt_for_every_alchemy_vial_upgraded_to_at_least_Green_LV"),
            "bonus": new GameText("+{%_Damage"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 12,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(486, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 135,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 486,
            "name": "Occult Obols",
            "description": new GameText("Obols_give_+{%_more_WIS_than_what_is_listed"),
            "bonus": new GameText("+{%_more_WIS"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 135,
                "x2": 80
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(487, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 487,
            "name": "Stupendous Statues",
            "description": new GameText("'Exp',_'Lumberbob',_and_'Cauldron'_statues_give_+{%_more_bonus"),
            "bonus": new GameText("+{%_higher_bonuses"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(488, <TalentDetailModel>{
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
            "id": 488,
            "name": "Wis Wumbo",
            "description": new GameText("+{_Max_Talent_Level_for_'Book_of_the_Wise'"),
            "bonus": new GameText("+{_Max_Lv"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(489, <TalentDetailModel>{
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
            "id": 489,
            "name": "Fantasia Flasks",
            "description": new GameText("Each_Lv_of_'Mage_is_Best'_Bubble_raises_max_Lv_of_'Farsight',_up_to_+{"),
            "bonus": new GameText("+{_Max_LV_cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(490, <TalentDetailModel>{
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
            "id": 490,
            "name": "Cranium Cooking",
            "description": new GameText("Killing_a_monster_gives_{_seconds_of_instant_alchemy_progress._Lasts_for_}_seconds"),
            "bonus": new GameText("+{_progress_&_+}_time"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": {
                "func": "intervalAdd",
                "x1": 10,
                "x2": 2
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 2,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(491, <TalentDetailModel>{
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
            "id": 491,
            "name": "Busy Brewin'",
            "description": new GameText("Boosts_brew_speed_by_+{%_for_this_character."),
            "bonus": new GameText("+{%_brew_effect"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(492, <TalentDetailModel>{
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
            "id": 492,
            "name": "Bubble Breakthrough",
            "description": new GameText("+{%_Alchemy_EXP._Also,_+}%_odds_of_New_Bubble_when_brewing_on_this_player"),
            "bonus": new GameText("+{%_EXP_&_+}%_chance"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0.02
            },
            "secondCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 0.02,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(493, <TalentDetailModel>{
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
            "id": 493,
            "name": "Sharing Some Smarts",
            "description": new GameText("All_characters_in_the_same_cauldron_as_this_one_gain_+{%_more_Alch_EXP."),
            "bonus": new GameText("+{%_Alch_Exp"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(494, <TalentDetailModel>{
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
            "id": 494,
            "name": "Earlier Education",
            "description": new GameText("+{_Talent_Points_for_the_'Mage'_talent_tab._What,_these_talent's_aint_good_'nuff_for_ya?"),
            "bonus": new GameText("+1_Talent_Pt"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(495, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 200,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 495,
            "name": "Meteor Shower",
            "description": new GameText("Rains_down_}_meteors_onto_nearby_platforms,_which_deal_{%_damage"),
            "bonus": new GameText("+{%_dmg_&_+}_meteors"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 200,
                "x2": 2.5
            },
            "second": {
                "func": "intervalAdd",
                "x1": 10,
                "x2": 7
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 7,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(496, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 700,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 496,
            "name": "Lightning Barrage",
            "description": new GameText("Your_next_attack_casts_a_lightning_strike,_dealing_{%_dmg_to_up_to_}_mobs._You_MUST_have_a_wand_equipped_to_cast."),
            "bonus": new GameText("+{%_dmg_&_+}_mobs"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 700,
                "x2": 8
            },
            "second": {
                "func": "intervalAdd",
                "x1": 2,
                "x2": 20
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 20,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(497, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 497,
            "name": "Radiant Chainbolt",
            "description": new GameText("Cast_a_bolt_with_{%_dmg_and_bounces_up_to_}_times,_losing_dmg_each_time"),
            "bonus": new GameText("+{%_dmg"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 50,
                "x2": 4
            },
            "second": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 10
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 10,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(498, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 17,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 498,
            "name": "Dimensional Wormhole",
            "description": new GameText("Spawns_Wormhole_Mobs_which_give_+{%_XP_&_Drop_per_Wormhole_kill._Also_makes_normal_mobs_respawn_faster."),
            "bonus": new GameText("+{%_Reward_&_+}_sec"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 17,
                "x2": 70
            },
            "second": {
                "func": "bigBase",
                "x1": 43,
                "x2": 0.2
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 43,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(499, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 75,
                "x2": 110,
                "round": "",
                "formula": ""
            },
            "id": 499,
            "name": "Chaotic Force",
            "description": new GameText("Basic_attacks_have_a_{%_chance_to_create_either_a_Fireball,_Tornado,_or_Volcano."),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 75,
                "x2": 110
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(500, <TalentDetailModel>{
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
            "id": 500,
            "name": "Believer Strength",
            "description": new GameText("+{_Weapon_Power_for_every_10_Divinity_Lvs_of_this_character."),
            "bonus": new GameText("+{_Wep_Power_per_10_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(501, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 501,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(502, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 502,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(503, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 503,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(504, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 504,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(505, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 505,
            "name": "Polytheism",
            "description": new GameText("Get_power_of_a_2nd_God!_It's_based_on_Talent_LV._Stand_under_Omniphau_God_to_De-Level."),
            "bonus": new GameText("+{%_Div_Pts_Passive_Bonus"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 70,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(506, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 506,
            "name": "Shared Beliefs",
            "description": new GameText("+{%_Divinity_EXP_Gain_for_all_characters._Multiplicative_too,_divinilicious!"),
            "bonus": new GameText("+{%_Exp_Gain_for_all"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 100,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(507, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 507,
            "name": "Gods Chosen Children",
            "description": new GameText("+{%_DMG_for_all_chars_per_GOD_Rank._Reach_all_10_Gods_first..."),
            "bonus": new GameText("+{%_DMG_per_GOD_Rank"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 10,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(508, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.5,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "id": 508,
            "name": "Wormhole Emperor",
            "description": new GameText("+{%_DMG_per_POW_10_kills_of_Wormhole_Mobs._Applies_to_all_characters!"),
            "bonus": new GameText("+{%_DMG_per_Power_of_10_Kills"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 1.5,
                "x2": 150
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(509, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 509,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(510, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 510,
            "name": "C",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(511, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 511,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(512, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 512,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(513, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 513,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(514, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 514,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(515, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 515,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(516, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 516,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(517, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 517,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(518, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 518,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(519, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 519,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(520, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 520,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(521, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 521,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(522, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 522,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(523, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 523,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(524, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 524,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(525, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 17,
                "round": "",
                "formula": ""
            },
            "id": 525,
            "name": "Chemical Warfare",
            "description": new GameText("Drop_poison_canisters_around_you_for_{_sec._Poison_does_}%_Dmg."),
            "bonus": new GameText("+{_cans_&_+}%_DMG"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 8,
                "x2": 17
            },
            "second": {
                "func": "bigBase",
                "x1": 5,
                "x2": 0.05
            },
            "secondCurve": {
                "kind": "add",
                "per": 0.05,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(526, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "id": 526,
            "name": "Flatulent Spirit",
            "description": new GameText("Summons_a_fart_cloud_for_{_sec,_who_farts_and_does_}%_dmg_to_poisoned_mobs"),
            "bonus": new GameText("+{_sec_&_+}%_dmg"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 8,
                "x2": 5
            },
            "second": {
                "func": "decay",
                "x1": 200,
                "x2": 1
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 1,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(527, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.8,
                "base": 120,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 527,
            "name": "Tampered Injection",
            "description": new GameText("Deals_{%_Dmg_several_times,_the_number_of_times_increasing_from_poisoning_monsters."),
            "bonus": new GameText("+{%_Dmg_per_Line"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 120,
                "x2": 1.8
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(528, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 280,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 528,
            "name": "Plague Stricken",
            "description": new GameText("Basic_attacks_have_a_{%_chance_to_hit_multiple_times"),
            "bonus": new GameText("+{%_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 280,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(529, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 150,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 529,
            "name": "Raise Dead",
            "description": new GameText("Respawns_all_dead_'real'_monsters_within_a_{px_radius_of_you"),
            "bonus": new GameText("+{px_radius"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 150,
                "x2": 3
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(530, <TalentDetailModel>{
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
            "id": 530,
            "name": "Wired In Power",
            "description": new GameText("+{_Weapon_Power_for_every_10_Lab_Lvs_of_this_character"),
            "bonus": new GameText("+{_Wep_Power_per_10_Lv"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(531, <TalentDetailModel>{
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
            "id": 531,
            "name": "Memorial Skulls",
            "description": new GameText("+{%_Kill_per_Kill_per_1000_WIS._Each_kill_is_worth_more_for_opening_portals_and_Deathnote!"),
            "bonus": new GameText("+{%_Kill_Per_Kill_Per_1000"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(532, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "id": 532,
            "name": "Skill Wiz",
            "description": new GameText("WIS_has_a_{%_larger_impact_on_Skill_Efficiency._Also,_+}_WIS."),
            "bonus": new GameText("+{%_impact_&_+}_WIS"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 80
            },
            "second": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 2
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 2,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(533, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 533,
            "name": "Utmost Intellect",
            "description": new GameText("+{%_WIS,_and_+}_Max_Talent_Lv_for_'Book_of_the_Wise'"),
            "bonus": new GameText("+{%_WIS_&_+}_Max_LV"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "second": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(534, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 534,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(535, <TalentDetailModel>{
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
            "id": 535,
            "name": "Purple Tube",
            "description": new GameText("Players_to_the_right_of_you_in_Lab_get_+{%_Line_Width,_including_you."),
            "bonus": new GameText("+{%_Width_for_Righties"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(536, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 536,
            "name": "Green Tube",
            "description": new GameText("Players_to_the_left_of_you_in_Lab_get_+{%_Lab_EXP,_including_you."),
            "bonus": new GameText("+{%_EXP_for_Lefties"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(537, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 537,
            "name": "Essence Transferral",
            "description": new GameText("{%_of_Lab_EXP_earned_by_this_character_is_also_given_to_your_lowest_Lab_Lv_player"),
            "bonus": new GameText("+{%_more_exp_funneled"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 70,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(538, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 538,
            "name": "Upload Squared",
            "description": new GameText("+{%_Lab_EXP_and_Efficiency_for_this_character_only"),
            "bonus": new GameText("+{%_XP_and_Eff"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 80,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(539, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 20,
                "round": "",
                "formula": ""
            },
            "id": 539,
            "name": "Symbols Of Beyond ~p",
            "description": new GameText("+{_Lv_for_all_talents_higher_than_Lv_1._This_bonus_goes_up_every_20_lvs"),
            "bonus": new GameText("+1_all_LVs_every_20_LVs"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 20
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(540, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 540,
            "name": "A",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(541, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 541,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(542, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 542,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(543, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 543,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(544, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 544,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(545, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 545,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(546, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 546,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(547, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 547,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(548, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 548,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(549, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 549,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(550, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 550,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(551, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 551,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(552, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 552,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(553, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 553,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(554, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 554,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(555, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 555,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(556, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 556,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(557, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 557,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(558, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 558,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(559, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 559,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(560, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 560,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(561, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 561,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(562, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 562,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(563, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 563,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(564, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 564,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(565, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 565,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(566, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 566,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(567, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 567,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(568, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 568,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(569, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 569,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(570, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 570,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(571, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 571,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(572, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 572,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(573, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 573,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(574, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 574,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(575, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 575,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(576, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 576,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(577, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 577,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(578, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 578,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(579, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 579,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(580, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 580,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(581, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 581,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(582, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 582,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(583, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 583,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(584, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 584,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(585, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 585,
            "name": "Arcanist Form",
            "description": new GameText("Enter/Exit_Arcanist_Form_to_collect_Tachyons,_while_coping_with_new_combat_stats._Also_gives_+{%_Arcanist_DMG"),
            "bonus": new GameText("+{%_Arcanist_Form_DMG"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(586, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 586,
            "name": "Tesseract",
            "description": new GameText("Opens_the_Tesseract,_which_upgrades_Arcanist_Form_and_more._Also_gives_a_+{%_boost_to_Tachyons_found."),
            "bonus": new GameText("+{%_Tachyons_Found"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(587, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 587,
            "name": "Arcane Skulls",
            "description": new GameText("Sizzling_skulls_are_now_Arcane,_can_hit_Arcane_mobs,_and_last_{%_longer._You_also_cast_skulls_every_basic_attack."),
            "bonus": new GameText("+{%_Skull_duration"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 300,
                "x2": 300
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(588, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 588,
            "name": "Arcane Crystals",
            "description": new GameText("When_fully_charged_by_normal_kills,_spawns_{_Arcane_mobs_immune_to_non-arcane_dmg._Use_again_to_change_colour!"),
            "bonus": new GameText("+{_arcane_mobs_spawned"),
            "real": true,
            "first": {
                "func": "intervalAdd",
                "x1": 3,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(589, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 500,
                "round": "",
                "formula": ""
            },
            "id": 589,
            "name": "Overwhelming Energy",
            "description": new GameText("During_Arcanist_Form,_defeating_arcane_mobs_perma-buffs_DR,_XP,_or_AFK_for_the_current_map_up_to_{x,_shown_in_AFK_Info"),
            "bonus": new GameText("+{x_max_bonus"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 1,
                "x2": 500
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(590, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 590,
            "name": "Ghastly Power",
            "description": new GameText("+{%_Arcanist_DMG_and_+}%_Attack_Speed_per_100_Tesseract_Upgrades_total"),
            "bonus": new GameText("+{%_DMG_&_+}%_Aspd"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 250
            },
            "second": {
                "func": "decay",
                "x1": 3,
                "x2": 300
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 300,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(591, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 591,
            "name": "Ghoulish Power",
            "description": new GameText("+{%_Arcanist_Accuracy_and_Defence_per_100_Tesseract_Upgrades_total"),
            "bonus": new GameText("+{%_ACC_and_DEF"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 10,
                "x2": 250
            },
            "second": {
                "func": "decay",
                "x1": 10,
                "x2": 250
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 250,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(592, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.5,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 592,
            "name": "Labotomizer",
            "description": new GameText("+{%_Arcanist_Critical_Hit_chance_per_10_Laboratory_LV"),
            "bonus": new GameText("+{%_Crit_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 1.5,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(593, <TalentDetailModel>{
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
            "id": 593,
            "name": "Individuality",
            "description": new GameText("+{_base_WIS"),
            "bonus": new GameText("+{_WIS"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(594, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 594,
            "name": "Primo Prisma",
            "description": new GameText("Arcane_mobs_have_a_{x_higher_chance_of_dropping_Prisma_bubbles."),
            "bonus": new GameText("+{x_higher_chance"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 6,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(595, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 500,
                "x2": 220,
                "round": "",
                "formula": ""
            },
            "id": 595,
            "name": "Essential Essence",
            "description": new GameText("All_Summoning_Upgrades_are_{%_cheaper_per_100_total_upgrades_you_have!"),
            "bonus": new GameText("+{%_cheapness"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 500,
                "x2": 220
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(596, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 300,
                "round": "",
                "formula": ""
            },
            "id": 596,
            "name": "Passion Of The Summon",
            "description": new GameText("{x_Summoning_EXP_gain,_and_}%_chance_to_get_a_DOUBLE_Summoning_Familiar!_Works_on_all_players."),
            "bonus": new GameText("{x_EXP,_+}%_2x_odds"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 6,
                "x2": 300
            },
            "second": {
                "func": "decay",
                "x1": 100,
                "x2": 150
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 150,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(597, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.15,
                "base": 100,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 597,
            "name": "Absolute Stardom",
            "description": new GameText("Summoning_Doublers_from_Gambit_Cavern_give_the_upgrade_+{%_multi,_instead_of_just_+100%_multi."),
            "bonus": new GameText("+{%_better_Doublers"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 100,
                "x2": 0.15
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(598, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 598,
            "name": "Tachyon Truth",
            "description": new GameText("No_Bubble_Left_Behind_has_a_+{%_chance_to_give_+3_LV_per_POW_10_Tachyons_collected"),
            "bonus": new GameText("+{%_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 12,
                "x2": 250
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(599, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.5,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "id": 599,
            "name": "Backup Energy",
            "description": new GameText("Backup_needed?_How_about_{x_Tachyon_Gain_and_}_less_kills_needed_to_charge_Arcane_Crystals"),
            "bonus": new GameText("{x_Tachyon_&_-}_charge"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 0.5,
                "x2": 250
            },
            "second": {
                "func": "intervalAdd",
                "x1": 0,
                "x2": 50
            },
            "secondCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 50,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(600, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 600,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(601, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 601,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(602, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 602,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(603, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 603,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(604, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 604,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(605, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 605,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(606, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 606,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(607, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 607,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(608, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 608,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(609, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 609,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(610, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 610,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(611, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 611,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(612, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 612,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(613, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 613,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(614, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 614,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(615, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": -2,
                "base": 600,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 615,
            "name": "Bored To Death",
            "description": new GameText("Reduces_the_Respawn_Timer_to_{_sec._This_will_boost_AFK_Survival_Percent!"),
            "bonus": new GameText("{_sec_Respawn"),
            "real": true,
            "first": {
                "func": "reduce",
                "x1": 600,
                "x2": 2
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(616, <TalentDetailModel>{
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
            "id": 616,
            "name": "Beginner Best Class",
            "description": new GameText("+1_Base_Weapon_Power_every_10_Lvs_of_your_best_Beginner._Caps_at_+{."),
            "bonus": new GameText("+{_Weapon_Pow_Cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(617, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 617,
            "name": "Studious Quester",
            "description": new GameText("Each_Completed_Quest_on_any_character_gives_+0.10%_All_Skill_efficiency._Total_bonus_caps_at_+{%"),
            "bonus": new GameText("+{%_Skill_Eff"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 0.4,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(618, <TalentDetailModel>{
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
            "id": 618,
            "name": "Quest Chungus",
            "description": new GameText("Each_Completed_Quest_on_any_character_gives_+1_LUK._Total_bonus_caps_at_+{_LUK"),
            "bonus": new GameText("+{_LUK_Cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 4,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(619, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 174,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 619,
            "name": "Crystals 4 Dayys",
            "description": new GameText("Crystal_Monsters_have_a_+{%_chance_to_spawn"),
            "bonus": new GameText("+{%_Spawn_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 174,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(620, <TalentDetailModel>{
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
            "id": 620,
            "name": "Will Of The Eldest",
            "description": new GameText("+1_All_Stats_for_every_10_Levels_of_your_highest_leveled_character._Caps_at_+{."),
            "bonus": new GameText("+{_All_Stat_Cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(621, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 621,
            "name": "Tick Tock",
            "description": new GameText("+{%_AFK_Gains_Rate_for_both_Fighting_and_Skills"),
            "bonus": new GameText("+{%_Away_Gain_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 8,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(622, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 130,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 622,
            "name": "Stonks!",
            "description": new GameText("Gives_{_Special_Talent_Points."),
            "bonus": new GameText("Even_Stonkier!"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 130,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(623, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": -25,
                "base": 10000,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 623,
            "name": "Roll Da Dice",
            "description": new GameText("Rolls_a_{_sided_dice._If_it_lands_on_a_1,_you_win_a_special_Trophy!"),
            "bonus": new GameText("Dice_only_has_{_sides"),
            "real": true,
            "first": {
                "func": "reduce",
                "x1": 10000,
                "x2": 25
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(624, <TalentDetailModel>{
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
            "id": 624,
            "name": "Attacks On Simmer",
            "description": new GameText("Attack_moves_boost_your_AFK_gains_+{%_more_than_they_normally_do"),
            "bonus": new GameText("+{%_attack_AFK_effect"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(625, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.7,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 625,
            "name": "Toilet Paper Postage",
            "description": new GameText("Stamps_giving_Skill_Efficiency_will_give_{x_higher_bonuses."),
            "bonus": new GameText("+{x_higher_bonus"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 0.7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(626, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 200,
                "round": "",
                "formula": ""
            },
            "id": 626,
            "name": "Exp Converter",
            "description": new GameText("{%_of_EXP_earned_in_chosen_Skill_is_turned_to_Class_EXP._Assign_to_Attack_to_choose."),
            "bonus": new GameText("+{%_Exp_Converted"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 150,
                "x2": 200
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(627, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 66,
                "round": "",
                "formula": ""
            },
            "id": 627,
            "name": "Goblet Of Hemoglobin",
            "description": new GameText("Killing_a_monster_heals_you_by_{%._This_also_counts_for_AFK,_helping_Survivability!"),
            "bonus": new GameText("+{%_HP_regen_per_kill"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 6,
                "x2": 66
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(628, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 628,
            "name": "Cardiovascular!",
            "description": new GameText("+{%_additional_card_drop_chance._It's_multiplicative,_so_it_always_helps!"),
            "bonus": new GameText("+{%_card_drop_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(629, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 75,
                "x2": 60,
                "round": "",
                "formula": ""
            },
            "id": 629,
            "name": "Pulsation",
            "description": new GameText("The_rate_at_which_you_gain_mana_used_to_cast_Attacks_is_boosted_by_+{%"),
            "bonus": new GameText("+{%_Mana_Regen_rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 75,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(630, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.7,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 630,
            "name": "Convert Better, Darnit!",
            "description": new GameText("EXP_Converter_Talent_gives_{x_more_Class_EXP_every_5_LV_of_chosen_skill"),
            "bonus": new GameText("+{x_more_Class_Exp"),
            "real": true,
            "first": {
                "func": "decayMulti",
                "x1": 1.7,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(631, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 631,
            "name": "Frothy Malk",
            "description": new GameText("Boost_foods,_like_potions,_give_+{%_higher_bonuses_than_normal."),
            "bonus": new GameText("+{%_Boost_Food_Effect"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(632, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 632,
            "name": "Just Exp",
            "description": new GameText("+{%_Class_EXP"),
            "bonus": new GameText("+{%_Class_Exp"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(633, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 633,
            "name": "Milkyway Candies",
            "description": new GameText("{%_chance_to_get_a_Time_Candy_if_AFK_30+_hrs._Longer_AFK_boosts_candy_quality"),
            "bonus": new GameText("+{%_Candy_drop"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(634, <TalentDetailModel>{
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
            "id": 634,
            "name": "Telekinetic Storage",
            "description": new GameText("Deposits_your_items_to_storage,_and_destroys_items_on_ground._PASSIVE:_+{%_Carry_Cap"),
            "bonus": new GameText("+{%_Carry_Cap"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 60
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(635, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.075,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 635,
            "name": "Printer Sampling",
            "description": new GameText("Use_from_the_Attack_Bar_to_sample_{%_of_the_resource_you're_AFKing,_produced_at_the_3d_Printer!"),
            "bonus": new GameText("+{%_AFK_gains_sampled"),
            "real": true,
            "first": {
                "func": "bigBase",
                "x1": 10,
                "x2": 0.075
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(636, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 636,
            "name": "Supersource",
            "description": new GameText("+{_Base_Efficiency_for_Mining,_Choppin,_Fishing,_and_Catching!"),
            "bonus": new GameText("+{_Base_Efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 250,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(637, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 637,
            "name": "Action Frenzy",
            "description": new GameText("+{%_Speed_for_all_Skills._Zoom_zoom!_Isn't_that_what_you_zoomers_are_all_about?"),
            "bonus": new GameText("+{%_Skilling_Speed"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 60,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(638, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 638,
            "name": "Dungeonic Damage",
            "description": new GameText("+{%_damage_for_every_power_of_10_Dungeon_Credits_you've_earned"),
            "bonus": new GameText("+{%_dmg_per_POW_10_Creds"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(639, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 639,
            "name": "Shrine Architect",
            "description": new GameText("Cast_this_talent_to_place_shrines._You_also_charge_them_+{%_faster"),
            "bonus": new GameText("+{%_Charge_Rate"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(640, <TalentDetailModel>{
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
            "id": 640,
            "name": "Mega Crit",
            "description": new GameText("+{%_Crit_chance._If_over_100%_crit_chance,_can_Mega_Crit_for_+}%_more_dmg."),
            "bonus": new GameText("+{%_chance_&+}%_Dmg"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "second": {
                "func": "bigBase",
                "x1": 200,
                "x2": 2
            },
            "secondCurve": {
                "kind": "add",
                "per": 2,
                "base": 200,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(641, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 641,
            "name": "Tiptoe Quickness",
            "description": new GameText("+{%_Movement_Speed,_if_you're_under_200%_Speed._Otherwise,_+}%_Accuracy."),
            "bonus": new GameText("+{%_Spd_or_+}%_Acc"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "second": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "secondCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            }
        }),
        new TalentDetailBase(642, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "addRising",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 0.2,
                "round": "",
                "formula": ""
            },
            "id": 642,
            "name": "Ubercharged Health",
            "description": new GameText("Increases_base_HP_by_+{._Cardiovascularly_impressive!"),
            "bonus": new GameText("+{_Base_HP"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 2,
                "x2": 0.2
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(643, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 75,
                "round": "",
                "formula": ""
            },
            "id": 643,
            "name": "Coins For Charon",
            "description": new GameText("+{%_cash_per_Multikill_Damage_Tier,_as_shown_by_the_purple_multiplier_in_AFK_Info"),
            "bonus": new GameText("+{%_Cash_per_tier"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 75
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(644, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 80,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 644,
            "name": "American Tipper",
            "description": new GameText("+{%_Cash_per_10_Levels_of_your_Cooking_Skill."),
            "bonus": new GameText("+{%_Cash"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 80,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(645, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8,
                "x2": 70,
                "round": "",
                "formula": ""
            },
            "id": 645,
            "name": "Overaccurate Crit",
            "description": new GameText("+{%_Crit_Chance_for_every_Power_of_10_accuracy_above_100%_Hit_Chance."),
            "bonus": new GameText("+{%_Crit_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 8,
                "x2": 70
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(646, <TalentDetailModel>{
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
            "id": 646,
            "name": "Ancient Multitool",
            "description": new GameText("+{%_Efficiency_for_all_Skills"),
            "bonus": new GameText("+{%_Efficiency"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 50,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(647, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 647,
            "name": "Statue Metallurgy",
            "description": new GameText("Monsters_have_a_+{%_chance_of_dropping_twice_as_many_Statues_as_normal"),
            "bonus": new GameText("+{%_2x_Statue_chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 15,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(648, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 648,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(649, <TalentDetailModel>{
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
            "id": 649,
            "name": "Filthy Damage",
            "description": new GameText("+{%_damage_for_every_power_of_10_Garbage_you_have"),
            "bonus": new GameText("+{%_dmg_per_POW_10_Garbo"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 20,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(650, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.75,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 650,
            "name": "Rando Event Looty",
            "description": new GameText("+{%_AFK_Gains_Rate_per_Random_Event_Rare_Item_found"),
            "bonus": new GameText("+{%_AFK_per_rare"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 0.75,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(651, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 651,
            "name": "Spice Spillage",
            "description": new GameText("+{%_chance_to_claim_all_Mob_spices_when_claiming_1hr+_AFK_gains."),
            "bonus": new GameText("+{%_Chance"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 200,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(652, <TalentDetailModel>{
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
            "id": 652,
            "name": "Stat Overload",
            "description": new GameText("+{_total_STR,_AGI,_WIS,_and_LUK._Total_means_this_bonus_is_not_affected_by_+%_ALL_STAT."),
            "bonus": new GameText("+{_All_Stat"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(653, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.35,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 653,
            "name": "Dummy Thicc Stats",
            "description": new GameText("+{%_All_Stat_per_POW_10_best_DPS_ever_on_the_Target_Dummy"),
            "bonus": new GameText("+{%_All_Stat"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 0.35,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(654, <TalentDetailModel>{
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
            "id": 654,
            "name": "Monolithialism",
            "description": new GameText("+{%_MultiKill_per_unique_Onyx_Statue_you_have"),
            "bonus": new GameText("+{%_Multikill_per_Onyx"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(655, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 655,
            "name": "Boss Battle Spillover",
            "description": new GameText("+{%_Drop_Rate_for_each_difficulty_of_weekly_boss_battle_defeated_this_week."),
            "bonus": new GameText("+{%_Drop_Rate_per_diff"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(656, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "id": 656,
            "name": "Dreamer Damage",
            "description": new GameText("+{%_Damage_per_Equinox_Dream_cloud_completed"),
            "bonus": new GameText("+{%_DMG_per_dream_complete"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 5,
                "x2": 100
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(657, <TalentDetailModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 50,
                "round": "",
                "formula": ""
            },
            "id": 657,
            "name": "Cash Money",
            "description": new GameText("All_monsters_drop_+{%_more_coins._Use_these_coins_to_buy_all_sorts_of_things!"),
            "bonus": new GameText("+{%_Coins"),
            "real": true,
            "first": {
                "func": "decay",
                "x1": 70,
                "x2": 50
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(658, <TalentDetailModel>{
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
            "id": 658,
            "name": "Quest KAPOW!",
            "description": new GameText("Each_Completed_Quest_on_any_character_gives_+1%_Damage,_up_to_a_total_of_+{%_Damage"),
            "bonus": new GameText("+{%_Damage_cap"),
            "real": true,
            "first": {
                "func": "add",
                "x1": 5,
                "x2": 0
            },
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(659, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 659,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(660, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 660,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(661, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 661,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(662, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 662,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(663, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 663,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(664, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 664,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(665, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 665,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(666, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 666,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(667, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 667,
            "name": "Special53",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(668, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 668,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(669, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 669,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(670, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 670,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(671, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 671,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(672, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 672,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(673, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 673,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(674, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 674,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(675, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 675,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(676, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 676,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(677, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 677,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(678, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 678,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        }),
        new TalentDetailBase(679, <TalentDetailModel>{
            "bonusCurve": undefined,
            "id": 679,
            "name": "",
            "description": new GameText("_"),
            "bonus": new GameText("_"),
            "real": false,
            "first": undefined,
            "second": undefined,
            "secondCurve": undefined
        })    
]
}
