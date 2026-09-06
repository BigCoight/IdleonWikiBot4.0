import { FeatherModel } from '../model/featherModel';
import { GameText } from '../model/gameText';

export class FeatherBase { constructor(public index: number, public data: FeatherModel) { } }



export const initFeatherRepo = () => {
    return [    
        new FeatherBase(0, <FeatherModel>{
            "name": new GameText("Feather|Generation"),
            "x1": 5,
            "x2": 1.1,
            "x3": new GameText("100"),
            "bonus1": new GameText("{/sec"),
            "bonus2": new GameText("Generates_}_feather_per_second"),
            "x4": 0
        }),
        new FeatherBase(1, <FeatherModel>{
            "name": new GameText("Bonuses_of|Orion"),
            "x1": 350,
            "x2": 25,
            "x3": new GameText("1000"),
            "bonus1": new GameText("+{%_Class_XP"),
            "bonus2": new GameText("Gain_a_permanent_bonus_in_the_real_game!_This_upgrade_never_resets."),
            "x4": 0
        }),
        new FeatherBase(2, <FeatherModel>{
            "name": new GameText("Feather|Multiplier"),
            "x1": 500,
            "x2": 1.11,
            "x3": new GameText("2500"),
            "bonus1": new GameText("+{_Base_DMG"),
            "bonus2": new GameText("Boosts_feather_generation_by_+}%"),
            "x4": 0
        }),
        new FeatherBase(3, <FeatherModel>{
            "name": new GameText("Feather|Cheapener"),
            "x1": 3000,
            "x2": 1.16,
            "x3": new GameText("30000"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("All_feather_upgrades_are_@%_cheaper"),
            "x4": 0
        }),
        new FeatherBase(4, <FeatherModel>{
            "name": new GameText("Feather|Restart"),
            "x1": 1000000,
            "x2": 14,
            "x3": new GameText("750000"),
            "bonus1": new GameText("+{%_Skill_XP"),
            "bonus2": new GameText("Reset_almost_all_Upgrades_and_Feathers._Generate_{x_Feathers"),
            "x4": 0
        }),
        new FeatherBase(5, <FeatherModel>{
            "name": new GameText("Super_Feather|Production"),
            "x1": 2000000,
            "x2": 1.12,
            "x3": new GameText("10000000.0"),
            "bonus1": new GameText("+{%_Drop_Rate"),
            "bonus2": new GameText("Generates_+}_more_feathers_per_second"),
            "x4": 0
        }),
        new FeatherBase(6, <FeatherModel>{
            "name": new GameText("Shiny|Feathers"),
            "x1": 5000000,
            "x2": 1.4,
            "x3": new GameText("250000000.0"),
            "bonus1": new GameText("+{_All_Stat"),
            "bonus2": new GameText("Rare_chance_for_a_Shiny_Feather,_each_one_gives_+}%_feather_generation"),
            "x4": 0
        }),
        new FeatherBase(7, <FeatherModel>{
            "name": new GameText("Super_Feather|Cheapener"),
            "x1": 50000000,
            "x2": 1.27,
            "x3": new GameText("5000000000.0"),
            "bonus1": new GameText("{"),
            "bonus2": new GameText("All_feather_upgrades_are_}%_cheaper"),
            "x4": 0
        }),
        new FeatherBase(8, <FeatherModel>{
            "name": new GameText("The_Great|Mega_Reset"),
            "x1": 250000000000,
            "x2": 20,
            "x3": new GameText("100000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Reset_almost_everything._Gain_a_permanent_Megafeather"),
            "x4": 0
        }),
        new FeatherBase(9, <FeatherModel>{
            "name": new GameText("tasty|Fishbait"),
            "x1": 4,
            "x2": 1.06,
            "x3": new GameText("100"),
            "bonus1": new GameText("{/minute"),
            "bonus2": new GameText("Catch_{_Fish_every_30_seconds"),
            "x4": 10
        }),
        new FeatherBase(10, <FeatherModel>{
            "name": new GameText("Quick|Reeling"),
            "x1": 150,
            "x2": 1.2,
            "x3": new GameText("500"),
            "bonus1": new GameText("+{%_Fish_Efficiency"),
            "bonus2": new GameText("Bluefin_fishing_speed_is_]x_Faster"),
            "x4": 5
        }),
        new FeatherBase(11, <FeatherModel>{
            "name": new GameText("Shiny|Lure"),
            "x1": 500,
            "x2": 3.5,
            "x3": new GameText("2500"),
            "bonus1": new GameText("+{_Defence"),
            "bonus2": new GameText("Catch_Shiny_Fish_at_a_rate_of_{%/hr"),
            "x4": 50
        }),
        new FeatherBase(12, <FeatherModel>{
            "name": new GameText("Bonuses|from_Poppy"),
            "x1": 10000,
            "x2": 3,
            "x3": new GameText("30000"),
            "bonus1": new GameText("+{%_Fishing_XP"),
            "bonus2": new GameText("Gain_a_permanent_bonus_in_the_real_game!"),
            "x4": 10
        }),
        new FeatherBase(13, <FeatherModel>{
            "name": new GameText("fishy|discount"),
            "x1": 30000,
            "x2": 1.13,
            "x3": new GameText("250000"),
            "bonus1": new GameText("+{%_Accuracy"),
            "bonus2": new GameText("All_fish_upgrades_are_~%_cheaper"),
            "x4": 10
        }),
        new FeatherBase(14, <FeatherModel>{
            "name": new GameText("Juicy|Worm"),
            "x1": 150000,
            "x2": 1.07,
            "x3": new GameText("3000000.0"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 50
        }),
        new FeatherBase(15, <FeatherModel>{
            "name": new GameText("Fisheroo|Reset"),
            "x1": 40000000,
            "x2": 20,
            "x3": new GameText("25000000.0"),
            "bonus1": new GameText("+{%_AFK_Gains"),
            "bonus2": new GameText("Reset_all_upgrades_and_fish_for_bonuses!"),
            "x4": 1
        }),
        new FeatherBase(16, <FeatherModel>{
            "name": new GameText("Fishing|Buddy"),
            "x1": 1200000000,
            "x2": 7.5,
            "x3": new GameText("600000000.0"),
            "bonus1": new GameText("+{%_Cash"),
            "bonus2": new GameText("Recruit_a_new_Bluefin_fisherman!"),
            "x4": 1
        }),
        new FeatherBase(17, <FeatherModel>{
            "name": new GameText("Lightning|Quickness"),
            "x1": 600000000,
            "x2": 1.12,
            "x3": new GameText("4000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Shiny_fishing_speed_is_]x_faster"),
            "x4": 5
        }),
        new FeatherBase(18, <FeatherModel>{
            "name": new GameText("Fisheroo|Investing"),
            "x1": 7500000000,
            "x2": 1.7,
            "x3": new GameText("14000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts!"),
            "x4": 1
        }),
        new FeatherBase(19, <FeatherModel>{
            "name": new GameText("Multihook|Fishing"),
            "x1": 20000000000,
            "x2": 1.12,
            "x3": new GameText("80000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 200
        }),
        new FeatherBase(20, <FeatherModel>{
            "name": new GameText("Greatest|Catch"),
            "x1": 1500000000000,
            "x2": 15,
            "x3": new GameText("400000000000.0"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Reset_it_all._Gain_a_permanent_Megafish"),
            "x4": 5
        }),
        new FeatherBase(21, <FeatherModel>{
            "name": new GameText("Super|Yummy_bait"),
            "x1": 1,
            "x2": 1.15,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("+{%_Accuracy"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x4": 100
        }),
        new FeatherBase(22, <FeatherModel>{
            "name": new GameText("Bonus|Catching"),
            "x1": 1,
            "x2": 1.1,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("+{%_Total_DMG"),
            "bonus2": new GameText("+?%_chance_for_extra_shiny_catches"),
            "x4": 700
        }),
        new FeatherBase(23, <FeatherModel>{
            "name": new GameText("Bluefin|Frenzy"),
            "x1": 1,
            "x2": 1.2,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("+{%_AFK_Gains"),
            "bonus2": new GameText("Boosts_the_amount_of_Bluefin_Fish_caught_by_+{%"),
            "x4": 8
        }),
        new FeatherBase(24, <FeatherModel>{
            "name": new GameText("Fishy|Reductions"),
            "x1": 4,
            "x2": 1.15,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("+{%_Cash"),
            "bonus2": new GameText("All_bluefin_fish_upgrades_are_~%_cheaper"),
            "x4": 15
        }),
        new FeatherBase(25, <FeatherModel>{
            "name": new GameText("Super|Tarbait"),
            "x1": 2,
            "x2": 1.15,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_Tartar_Fish_]x_faster"),
            "x4": 5
        }),
        new FeatherBase(26, <FeatherModel>{
            "name": new GameText("Tarrific|Resets"),
            "x1": 3,
            "x2": 2,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts_to_spend!"),
            "x4": 1
        }),
        new FeatherBase(27, <FeatherModel>{
            "name": new GameText("Mongo|Multipliers"),
            "x1": 2,
            "x2": 1.1,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Multipliers_in_Shiny_Fishing_show_up_?%_more_often!"),
            "x4": 30
        }),
        new FeatherBase(28, <FeatherModel>{
            "name": new GameText("King_Worm"),
            "x1": 5,
            "x2": 1.2,
            "x3": new GameText("Nah"),
            "bonus1": new GameText("Nah"),
            "bonus2": new GameText("Catch_+{_more_Bluefin_Fish_every_100_seconds"),
            "x4": 1000
        })    
]
}
