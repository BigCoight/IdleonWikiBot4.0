import { GameText } from '../model/gameText';
import { OwlUpgradeModel } from '../model/owlUpgradeModel';

export class OwlUpgradeBase { constructor(public index: number, public data: OwlUpgradeModel) { } }



export const initPoppyUpgradeRepo = () => {
    return [    
        new OwlUpgradeBase(0, <OwlUpgradeModel>{
            "name": new GameText("tasty Fishbait"),
            "cost": 4,
            "costExponent": 1.06,
            "unlock": 100,
            "bonus": new GameText("{/minute"),
            "description": new GameText("Catch_{_Fish_every_30_seconds"),
            "x2": 10
        }),
        new OwlUpgradeBase(1, <OwlUpgradeModel>{
            "name": new GameText("Quick Reeling"),
            "cost": 150,
            "costExponent": 1.2,
            "unlock": 500,
            "bonus": new GameText("+{%_Fish_Efficiency"),
            "description": new GameText("Bluefin_fishing_speed_is_]x_Faster"),
            "x2": 5
        }),
        new OwlUpgradeBase(2, <OwlUpgradeModel>{
            "name": new GameText("Shiny Lure"),
            "cost": 500,
            "costExponent": 3.5,
            "unlock": 2500,
            "bonus": new GameText("+{_Defence"),
            "description": new GameText("Catch_Shiny_Fish_at_a_rate_of_{%/hr"),
            "x2": 50
        }),
        new OwlUpgradeBase(3, <OwlUpgradeModel>{
            "name": new GameText("Bonuses from_Poppy"),
            "cost": 10000,
            "costExponent": 3,
            "unlock": 30000,
            "bonus": new GameText("+{%_Fishing_XP"),
            "description": new GameText("Gain_a_permanent_bonus_in_the_real_game!"),
            "x2": 10
        }),
        new OwlUpgradeBase(4, <OwlUpgradeModel>{
            "name": new GameText("fishy discount"),
            "cost": 30000,
            "costExponent": 1.13,
            "unlock": 250000,
            "bonus": new GameText("+{%_Accuracy"),
            "description": new GameText("All_fish_upgrades_are_~%_cheaper"),
            "x2": 10
        }),
        new OwlUpgradeBase(5, <OwlUpgradeModel>{
            "name": new GameText("Juicy Worm"),
            "cost": 150000,
            "costExponent": 1.07,
            "unlock": 3000000,
            "bonus": new GameText("+{%_Total_DMG"),
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x2": 50
        }),
        new OwlUpgradeBase(6, <OwlUpgradeModel>{
            "name": new GameText("Fisheroo Reset"),
            "cost": 40000000,
            "costExponent": 20,
            "unlock": 25000000,
            "bonus": new GameText("+{%_AFK_Gains"),
            "description": new GameText("Reset_all_upgrades_and_fish_for_bonuses!"),
            "x2": 1
        }),
        new OwlUpgradeBase(7, <OwlUpgradeModel>{
            "name": new GameText("Fishing Buddy"),
            "cost": 1200000000,
            "costExponent": 7.5,
            "unlock": 600000000,
            "bonus": new GameText("+{%_Cash"),
            "description": new GameText("Recruit_a_new_Bluefin_fisherman!"),
            "x2": 1
        }),
        new OwlUpgradeBase(8, <OwlUpgradeModel>{
            "name": new GameText("Lightning Quickness"),
            "cost": 600000000,
            "costExponent": 1.12,
            "unlock": 4000000000,
            "bonus": new GameText(""),
            "description": new GameText("Shiny_fishing_speed_is_]x_faster"),
            "x2": 5
        }),
        new OwlUpgradeBase(9, <OwlUpgradeModel>{
            "name": new GameText("Fisheroo Investing"),
            "cost": 7500000000,
            "costExponent": 1.7,
            "unlock": 14000000000,
            "bonus": new GameText(""),
            "description": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts!"),
            "x2": 1
        }),
        new OwlUpgradeBase(10, <OwlUpgradeModel>{
            "name": new GameText("Multihook Fishing"),
            "cost": 20000000000,
            "costExponent": 1.12,
            "unlock": 80000000000,
            "bonus": new GameText(""),
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x2": 200
        }),
        new OwlUpgradeBase(11, <OwlUpgradeModel>{
            "name": new GameText("Greatest Catch"),
            "cost": 1500000000000,
            "costExponent": 15,
            "unlock": 400000000000,
            "bonus": new GameText(""),
            "description": new GameText("Reset_it_all._Gain_a_permanent_Megafish"),
            "x2": 5
        }),
        new OwlUpgradeBase(12, <OwlUpgradeModel>{
            "name": new GameText("Super Yummy_bait"),
            "cost": 1,
            "costExponent": 1.15,
            "unlock": 0,
            "bonus": new GameText("+{%_Accuracy"),
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "x2": 100
        }),
        new OwlUpgradeBase(13, <OwlUpgradeModel>{
            "name": new GameText("Bonus Catching"),
            "cost": 1,
            "costExponent": 1.1,
            "unlock": 0,
            "bonus": new GameText("+{%_Total_DMG"),
            "description": new GameText("+?%_chance_for_extra_shiny_catches"),
            "x2": 700
        }),
        new OwlUpgradeBase(14, <OwlUpgradeModel>{
            "name": new GameText("Bluefin Frenzy"),
            "cost": 1,
            "costExponent": 1.2,
            "unlock": 0,
            "bonus": new GameText("+{%_AFK_Gains"),
            "description": new GameText("Boosts_the_amount_of_Bluefin_Fish_caught_by_+{%"),
            "x2": 8
        }),
        new OwlUpgradeBase(15, <OwlUpgradeModel>{
            "name": new GameText("Fishy Reductions"),
            "cost": 4,
            "costExponent": 1.15,
            "unlock": 0,
            "bonus": new GameText("+{%_Cash"),
            "description": new GameText("All_bluefin_fish_upgrades_are_~%_cheaper"),
            "x2": 15
        }),
        new OwlUpgradeBase(16, <OwlUpgradeModel>{
            "name": new GameText("Super Tarbait"),
            "cost": 2,
            "costExponent": 1.15,
            "unlock": 0,
            "bonus": new GameText(""),
            "description": new GameText("Catch_Tartar_Fish_]x_faster"),
            "x2": 5
        }),
        new OwlUpgradeBase(17, <OwlUpgradeModel>{
            "name": new GameText("Tarrific Resets"),
            "cost": 3,
            "costExponent": 2,
            "unlock": 0,
            "bonus": new GameText(""),
            "description": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts_to_spend!"),
            "x2": 1
        }),
        new OwlUpgradeBase(18, <OwlUpgradeModel>{
            "name": new GameText("Mongo Multipliers"),
            "cost": 2,
            "costExponent": 1.1,
            "unlock": 0,
            "bonus": new GameText(""),
            "description": new GameText("Multipliers_in_Shiny_Fishing_show_up_?%_more_often!"),
            "x2": 30
        }),
        new OwlUpgradeBase(19, <OwlUpgradeModel>{
            "name": new GameText("King_Worm"),
            "cost": 5,
            "costExponent": 1.2,
            "unlock": 0,
            "bonus": new GameText(""),
            "description": new GameText("Catch_+{_more_Bluefin_Fish_every_100_seconds"),
            "x2": 1000
        })    
]
}
