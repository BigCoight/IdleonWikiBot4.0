import { GameText } from '../model/gameText';
import { OwlUpgradeModel } from '../model/owlUpgradeModel';

export class OwlUpgradeBase { constructor(public index: number, public data: OwlUpgradeModel) { } }



export const initOrionUpgradeRepo = () => {
    return [    
        new OwlUpgradeBase(0, <OwlUpgradeModel>{
            "name": new GameText("Feather Generation"),
            "cost": 5,
            "costExponent": 1.1,
            "unlock": 100,
            "bonus": new GameText("{/sec"),
            "description": new GameText("Generates_}_feather_per_second"),
            "x2": 0
        }),
        new OwlUpgradeBase(1, <OwlUpgradeModel>{
            "name": new GameText("Bonuses_of Orion"),
            "cost": 350,
            "costExponent": 25,
            "unlock": 1000,
            "bonus": new GameText("+{%_Class_XP"),
            "description": new GameText("Gain_a_permanent_bonus_in_the_real_game!_This_upgrade_never_resets."),
            "x2": 0
        }),
        new OwlUpgradeBase(2, <OwlUpgradeModel>{
            "name": new GameText("Feather Multiplier"),
            "cost": 500,
            "costExponent": 1.11,
            "unlock": 2500,
            "bonus": new GameText("+{_Base_DMG"),
            "description": new GameText("Boosts_feather_generation_by_+}%"),
            "x2": 0
        }),
        new OwlUpgradeBase(3, <OwlUpgradeModel>{
            "name": new GameText("Feather Cheapener"),
            "cost": 3000,
            "costExponent": 1.16,
            "unlock": 30000,
            "bonus": new GameText("+{%_Total_DMG"),
            "description": new GameText("All_feather_upgrades_are_@%_cheaper"),
            "x2": 0
        }),
        new OwlUpgradeBase(4, <OwlUpgradeModel>{
            "name": new GameText("Feather Restart"),
            "cost": 1000000,
            "costExponent": 14,
            "unlock": 750000,
            "bonus": new GameText("+{%_Skill_XP"),
            "description": new GameText("Reset_almost_all_Upgrades_and_Feathers._Generate_{x_Feathers"),
            "x2": 0
        }),
        new OwlUpgradeBase(5, <OwlUpgradeModel>{
            "name": new GameText("Super_Feather Production"),
            "cost": 2000000,
            "costExponent": 1.12,
            "unlock": 10000000,
            "bonus": new GameText("+{%_Drop_Rate"),
            "description": new GameText("Generates_+}_more_feathers_per_second"),
            "x2": 0
        }),
        new OwlUpgradeBase(6, <OwlUpgradeModel>{
            "name": new GameText("Shiny Feathers"),
            "cost": 5000000,
            "costExponent": 1.4,
            "unlock": 250000000,
            "bonus": new GameText("+{_All_Stat"),
            "description": new GameText("Rare_chance_for_a_Shiny_Feather,_each_one_gives_+}%_feather_generation"),
            "x2": 0
        }),
        new OwlUpgradeBase(7, <OwlUpgradeModel>{
            "name": new GameText("Super_Feather Cheapener"),
            "cost": 50000000,
            "costExponent": 1.27,
            "unlock": 5000000000,
            "bonus": new GameText("{"),
            "description": new GameText("All_feather_upgrades_are_}%_cheaper"),
            "x2": 0
        }),
        new OwlUpgradeBase(8, <OwlUpgradeModel>{
            "name": new GameText("The_Great Mega_Reset"),
            "cost": 250000000000,
            "costExponent": 20,
            "unlock": 100000000000,
            "bonus": new GameText(""),
            "description": new GameText("Reset_almost_everything._Gain_a_permanent_Megafeather"),
            "x2": 0
        })    
]
}
