import { FeatherModel } from '../model/featherModel';
import { GameText } from '../model/gameText';

export class FeatherBase { constructor(public index: number, public data: FeatherModel) { } }



export const initFeatherRepo = () => {
    return [    
        new FeatherBase(0, <FeatherModel>{
            "name": new GameText("Feather|Generation"),
            "cost": 5,
            "costExponent": 1.1,
            "featherRequirement": new GameText("100"),
            "bonus1": new GameText("{/sec"),
            "bonus2": new GameText("Generates_}_feather_per_second"),
            "x4": 0
        }),
        new FeatherBase(1, <FeatherModel>{
            "name": new GameText("Bonuses_of|Orion"),
            "cost": 350,
            "costExponent": 25,
            "featherRequirement": new GameText("1000"),
            "bonus1": new GameText("+{%_Class_XP"),
            "bonus2": new GameText("Gain_a_permanent_bonus_in_the_real_game!_This_upgrade_never_resets."),
            "x4": 0
        }),
        new FeatherBase(2, <FeatherModel>{
            "name": new GameText("Feather|Multiplier"),
            "cost": 500,
            "costExponent": 1.11,
            "featherRequirement": new GameText("2500"),
            "bonus1": new GameText("+{_Base_DMG"),
            "bonus2": new GameText("Boosts_feather_generation_by_+}%"),
            "x4": 0
        }),
        new FeatherBase(3, <FeatherModel>{
            "name": new GameText("Feather|Cheapener"),
            "cost": 3000,
            "costExponent": 1.16,
            "featherRequirement": new GameText("30000"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("All_feather_upgrades_are_@%_cheaper"),
            "x4": 0
        }),
        new FeatherBase(4, <FeatherModel>{
            "name": new GameText("Feather|Restart"),
            "cost": 1000000,
            "costExponent": 14,
            "featherRequirement": new GameText("750000"),
            "bonus1": new GameText("+{%_Skill_XP"),
            "bonus2": new GameText("Reset_almost_all_Upgrades_and_Feathers._Generate_{x_Feathers"),
            "x4": 0
        }),
        new FeatherBase(5, <FeatherModel>{
            "name": new GameText("Super_Feather|Production"),
            "cost": 2000000,
            "costExponent": 1.12,
            "featherRequirement": new GameText("10000000.0"),
            "bonus1": new GameText("+{%_Drop_Rate"),
            "bonus2": new GameText("Generates_+}_more_feathers_per_second"),
            "x4": 0
        }),
        new FeatherBase(6, <FeatherModel>{
            "name": new GameText("Shiny|Feathers"),
            "cost": 5000000,
            "costExponent": 1.4,
            "featherRequirement": new GameText("250000000.0"),
            "bonus1": new GameText("+{_All_Stat"),
            "bonus2": new GameText("Rare_chance_for_a_Shiny_Feather,_each_one_gives_+}%_feather_generation"),
            "x4": 0
        }),
        new FeatherBase(7, <FeatherModel>{
            "name": new GameText("Super_Feather|Cheapener"),
            "cost": 50000000,
            "costExponent": 1.27,
            "featherRequirement": new GameText("5000000000.0"),
            "bonus1": new GameText("{"),
            "bonus2": new GameText("All_feather_upgrades_are_}%_cheaper"),
            "x4": 0
        }),
        new FeatherBase(8, <FeatherModel>{
            "name": new GameText("The_Great|Mega_Reset"),
            "cost": 250000000000,
            "costExponent": 20,
            "featherRequirement": new GameText("100000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Reset_almost_everything._Gain_a_permanent_Megafeather"),
            "x4": 0
        }),
        new FeatherBase(9, <FeatherModel>{
            "name": new GameText("tasty|Fishbait"),
            "cost": 4,
            "costExponent": 1.06,
            "featherRequirement": new GameText("100"),
            "bonus1": new GameText("{/minute"),
            "bonus2": new GameText("Catch_{_Fish_every_30_seconds"),
            "x4": 10
        }),
        new FeatherBase(10, <FeatherModel>{
            "name": new GameText("Quick|Reeling"),
            "cost": 150,
            "costExponent": 1.2,
            "featherRequirement": new GameText("500"),
            "bonus1": new GameText("+{%_Fish_Efficiency"),
            "bonus2": new GameText("Bluefin_fishing_speed_is_]x_Faster"),
            "x4": 5
        }),
        new FeatherBase(11, <FeatherModel>{
            "name": new GameText("Shiny|Lure"),
            "cost": 500,
            "costExponent": 3.5,
            "featherRequirement": new GameText("2500"),
            "bonus1": new GameText("+{_Defence"),
            "bonus2": new GameText("Catch_Shiny_Fish_at_a_rate_of_{%/hr"),
            "x4": 50
        }),
        new FeatherBase(12, <FeatherModel>{
            "name": new GameText("Bonuses|from_Poppy"),
            "cost": 10000,
            "costExponent": 3,
            "featherRequirement": new GameText("30000"),
            "bonus1": new GameText("+{%_Fishing_XP"),
            "bonus2": new GameText("Gain_a_permanent_bonus_in_the_real_game!"),
            "x4": 10
        }),
        new FeatherBase(13, <FeatherModel>{
            "name": new GameText("fishy|discount"),
            "cost": 30000,
            "costExponent": 1.13,
            "featherRequirement": new GameText("250000"),
            "bonus1": new GameText("+{%_Accuracy"),
            "bonus2": new GameText("All_fish_upgrades_are_~%_cheaper"),
            "x4": 10
        }),
        new FeatherBase(14, <FeatherModel>{
            "name": new GameText("Juicy|Worm"),
            "cost": 150000,
            "costExponent": 1.07,
            "featherRequirement": new GameText("3000000.0"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 50
        }),
        new FeatherBase(15, <FeatherModel>{
            "name": new GameText("Fisheroo|Reset"),
            "cost": 40000000,
            "costExponent": 20,
            "featherRequirement": new GameText("25000000.0"),
            "bonus1": new GameText("+{%_AFK_Gains"),
            "bonus2": new GameText("Reset_all_upgrades_and_fish_for_bonuses!"),
            "x4": 1
        }),
        new FeatherBase(16, <FeatherModel>{
            "name": new GameText("Fishing|Buddy"),
            "cost": 1200000000,
            "costExponent": 7.5,
            "featherRequirement": new GameText("600000000.0"),
            "bonus1": new GameText("+{%_Cash"),
            "bonus2": new GameText("Recruit_a_new_Bluefin_fisherman!"),
            "x4": 1
        }),
        new FeatherBase(17, <FeatherModel>{
            "name": new GameText("Lightning|Quickness"),
            "cost": 600000000,
            "costExponent": 1.12,
            "featherRequirement": new GameText("4000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Shiny_fishing_speed_is_]x_faster"),
            "x4": 5
        }),
        new FeatherBase(18, <FeatherModel>{
            "name": new GameText("Fisheroo|Investing"),
            "cost": 7500000000,
            "costExponent": 1.7,
            "featherRequirement": new GameText("14000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts!"),
            "x4": 1
        }),
        new FeatherBase(19, <FeatherModel>{
            "name": new GameText("Multihook|Fishing"),
            "cost": 20000000000,
            "costExponent": 1.12,
            "featherRequirement": new GameText("80000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 200
        }),
        new FeatherBase(20, <FeatherModel>{
            "name": new GameText("Greatest|Catch"),
            "cost": 1500000000000,
            "costExponent": 15,
            "featherRequirement": new GameText("400000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Reset_it_all._Gain_a_permanent_Megafish"),
            "x4": 5
        }),
        new FeatherBase(21, <FeatherModel>{
            "name": new GameText("Super|Yummy_bait"),
            "cost": 1,
            "costExponent": 1.15,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("+{%_Accuracy"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 100
        }),
        new FeatherBase(22, <FeatherModel>{
            "name": new GameText("Bonus|Catching"),
            "cost": 1,
            "costExponent": 1.1,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("+?%_chance_for_extra_shiny_catches"),
            "x4": 700
        }),
        new FeatherBase(23, <FeatherModel>{
            "name": new GameText("Bluefin|Frenzy"),
            "cost": 1,
            "costExponent": 1.2,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("+{%_AFK_Gains"),
            "bonus2": new GameText("Boosts_the_amount_of_Bluefin_Fish_caught_by_+{%"),
            "x4": 8
        }),
        new FeatherBase(24, <FeatherModel>{
            "name": new GameText("Fishy|Reductions"),
            "cost": 4,
            "costExponent": 1.15,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("+{%_Cash"),
            "bonus2": new GameText("All_bluefin_fish_upgrades_are_~%_cheaper"),
            "x4": 15
        }),
        new FeatherBase(25, <FeatherModel>{
            "name": new GameText("Super|Tarbait"),
            "cost": 2,
            "costExponent": 1.15,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_Tartar_Fish_]x_faster"),
            "x4": 5
        }),
        new FeatherBase(26, <FeatherModel>{
            "name": new GameText("Tarrific|Resets"),
            "cost": 3,
            "costExponent": 2,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts_to_spend!"),
            "x4": 1
        }),
        new FeatherBase(27, <FeatherModel>{
            "name": new GameText("Mongo|Multipliers"),
            "cost": 2,
            "costExponent": 1.1,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Multipliers_in_Shiny_Fishing_show_up_?%_more_often!"),
            "x4": 30
        }),
        new FeatherBase(28, <FeatherModel>{
            "name": new GameText("King_Worm"),
            "cost": 5,
            "costExponent": 1.2,
            "featherRequirement": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_every_100_seconds"),
            "x4": 1000
        })    
]
}
