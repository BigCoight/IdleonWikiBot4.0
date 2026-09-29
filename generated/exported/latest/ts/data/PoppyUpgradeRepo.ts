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
            "description": new GameText("Catch_{_Fish_every_30_seconds"),
            "bonusPerLevel": 10
        }),
        new OwlUpgradeBase(1, <OwlUpgradeModel>{
            "name": new GameText("Quick Reeling"),
            "cost": 150,
            "costExponent": 1.2,
            "unlock": 500,
            "description": new GameText("Bluefin_fishing_speed_is_]x_Faster"),
            "bonusPerLevel": 5
        }),
        new OwlUpgradeBase(2, <OwlUpgradeModel>{
            "name": new GameText("Shiny Lure"),
            "cost": 500,
            "costExponent": 3.5,
            "unlock": 2500,
            "description": new GameText("Catch_Shiny_Fish_at_a_rate_of_{%/hr"),
            "bonusPerLevel": 50
        }),
        new OwlUpgradeBase(3, <OwlUpgradeModel>{
            "name": new GameText("Bonuses from_Poppy"),
            "cost": 10000,
            "costExponent": 3,
            "unlock": 30000,
            "description": new GameText("Gain_a_permanent_bonus_in_the_real_game!"),
            "bonusPerLevel": 10
        }),
        new OwlUpgradeBase(4, <OwlUpgradeModel>{
            "name": new GameText("fishy discount"),
            "cost": 30000,
            "costExponent": 1.13,
            "unlock": 250000,
            "description": new GameText("All_fish_upgrades_are_~%_cheaper"),
            "bonusPerLevel": 10
        }),
        new OwlUpgradeBase(5, <OwlUpgradeModel>{
            "name": new GameText("Juicy Worm"),
            "cost": 150000,
            "costExponent": 1.07,
            "unlock": 3000000,
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "bonusPerLevel": 50
        }),
        new OwlUpgradeBase(6, <OwlUpgradeModel>{
            "name": new GameText("Fisheroo Reset"),
            "cost": 40000000,
            "costExponent": 20,
            "unlock": 25000000,
            "description": new GameText("Reset_all_upgrades_and_fish_for_bonuses!"),
            "bonusPerLevel": 1
        }),
        new OwlUpgradeBase(7, <OwlUpgradeModel>{
            "name": new GameText("Fishing Buddy"),
            "cost": 1200000000,
            "costExponent": 7.5,
            "unlock": 600000000,
            "description": new GameText("Recruit_a_new_Bluefin_fisherman!"),
            "bonusPerLevel": 1
        }),
        new OwlUpgradeBase(8, <OwlUpgradeModel>{
            "name": new GameText("Lightning Quickness"),
            "cost": 600000000,
            "costExponent": 1.12,
            "unlock": 4000000000,
            "description": new GameText("Shiny_fishing_speed_is_]x_faster"),
            "bonusPerLevel": 5
        }),
        new OwlUpgradeBase(9, <OwlUpgradeModel>{
            "name": new GameText("Fisheroo Investing"),
            "cost": 7500000000,
            "costExponent": 1.7,
            "unlock": 14000000000,
            "description": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts!"),
            "bonusPerLevel": 1
        }),
        new OwlUpgradeBase(10, <OwlUpgradeModel>{
            "name": new GameText("Multihook Fishing"),
            "cost": 20000000000,
            "costExponent": 1.12,
            "unlock": 80000000000,
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "bonusPerLevel": 200
        }),
        new OwlUpgradeBase(11, <OwlUpgradeModel>{
            "name": new GameText("Greatest Catch"),
            "cost": 1500000000000,
            "costExponent": 15,
            "unlock": 400000000000,
            "description": new GameText("Reset_it_all._Gain_a_permanent_Megafish"),
            "bonusPerLevel": 5
        }),
        new OwlUpgradeBase(12, <OwlUpgradeModel>{
            "name": new GameText("Super Yummy_bait"),
            "cost": 1,
            "costExponent": 1.15,
            "unlock": 0,
            "description": new GameText("Catch_+{_more_Bluefin_Fish_each_time"),
            "bonusPerLevel": 100
        }),
        new OwlUpgradeBase(13, <OwlUpgradeModel>{
            "name": new GameText("Bonus Catching"),
            "cost": 1,
            "costExponent": 1.1,
            "unlock": 0,
            "description": new GameText("+?%_chance_for_extra_shiny_catches"),
            "bonusPerLevel": 700
        }),
        new OwlUpgradeBase(14, <OwlUpgradeModel>{
            "name": new GameText("Bluefin Frenzy"),
            "cost": 1,
            "costExponent": 1.2,
            "unlock": 0,
            "description": new GameText("Boosts_the_amount_of_Bluefin_Fish_caught_by_+{%"),
            "bonusPerLevel": 8
        }),
        new OwlUpgradeBase(15, <OwlUpgradeModel>{
            "name": new GameText("Fishy Reductions"),
            "cost": 4,
            "costExponent": 1.15,
            "unlock": 0,
            "description": new GameText("All_bluefin_fish_upgrades_are_~%_cheaper"),
            "bonusPerLevel": 15
        }),
        new OwlUpgradeBase(16, <OwlUpgradeModel>{
            "name": new GameText("Super Tarbait"),
            "cost": 2,
            "costExponent": 1.15,
            "unlock": 0,
            "description": new GameText("Catch_Tartar_Fish_]x_faster"),
            "bonusPerLevel": 5
        }),
        new OwlUpgradeBase(17, <OwlUpgradeModel>{
            "name": new GameText("Tarrific Resets"),
            "cost": 3,
            "costExponent": 2,
            "unlock": 0,
            "description": new GameText("Next_Fisheroo_Reset_gives_+{_more_pts_to_spend!"),
            "bonusPerLevel": 1
        }),
        new OwlUpgradeBase(18, <OwlUpgradeModel>{
            "name": new GameText("Mongo Multipliers"),
            "cost": 2,
            "costExponent": 1.1,
            "unlock": 0,
            "description": new GameText("Multipliers_in_Shiny_Fishing_show_up_?%_more_often!"),
            "bonusPerLevel": 30
        }),
        new OwlUpgradeBase(19, <OwlUpgradeModel>{
            "name": new GameText("King_Worm"),
            "cost": 5,
            "costExponent": 1.2,
            "unlock": 0,
            "description": new GameText("Catch_+{_more_Bluefin_Fish_every_100_seconds"),
            "bonusPerLevel": 1000
        })    
]
}
