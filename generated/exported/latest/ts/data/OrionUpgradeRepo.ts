import { GameText } from '../model/gameText';
import { OrionUpgradeModel } from '../model/orionUpgradeModel';

export class OrionUpgradeBase { constructor(public index: number, public data: OrionUpgradeModel) { } }



export const initOrionUpgradeRepo = () => {
    return [    
        new OrionUpgradeBase(0, <OrionUpgradeModel>{
            "name": new GameText("Feather Generation"),
            "cost": 5,
            "costExponent": 1.1,
            "unlock": 100,
            "description": new GameText("Generates_}_feather_per_second"),
            "bonusPerLevel": 0,
            "fillPerLevel": 1
        }),
        new OrionUpgradeBase(1, <OrionUpgradeModel>{
            "name": new GameText("Bonuses_of Orion"),
            "cost": 350,
            "costExponent": 25,
            "unlock": 1000,
            "description": new GameText("Gain_a_permanent_bonus_in_the_real_game!_This_upgrade_never_resets."),
            "bonusPerLevel": 0,
            "fillPerLevel": 0
        }),
        new OrionUpgradeBase(2, <OrionUpgradeModel>{
            "name": new GameText("Feather Multiplier"),
            "cost": 500,
            "costExponent": 1.11,
            "unlock": 2500,
            "description": new GameText("Boosts_feather_generation_by_+}%"),
            "bonusPerLevel": 0,
            "fillPerLevel": 5
        }),
        new OrionUpgradeBase(3, <OrionUpgradeModel>{
            "name": new GameText("Feather Cheapener"),
            "cost": 3000,
            "costExponent": 1.16,
            "unlock": 30000,
            "description": new GameText("All_feather_upgrades_are_@%_cheaper"),
            "bonusPerLevel": 0,
            "fillPerLevel": 10
        }),
        new OrionUpgradeBase(4, <OrionUpgradeModel>{
            "name": new GameText("Feather Restart"),
            "cost": 1000000,
            "costExponent": 14,
            "unlock": 750000,
            "description": new GameText("Reset_almost_all_Upgrades_and_Feathers._Generate_{x_Feathers"),
            "bonusPerLevel": 0,
            "fillPerLevel": 0
        }),
        new OrionUpgradeBase(5, <OrionUpgradeModel>{
            "name": new GameText("Super_Feather Production"),
            "cost": 2000000,
            "costExponent": 1.12,
            "unlock": 10000000,
            "description": new GameText("Generates_+}_more_feathers_per_second"),
            "bonusPerLevel": 0,
            "fillPerLevel": 5
        }),
        new OrionUpgradeBase(6, <OrionUpgradeModel>{
            "name": new GameText("Shiny Feathers"),
            "cost": 5000000,
            "costExponent": 1.4,
            "unlock": 250000000,
            "description": new GameText("Rare_chance_for_a_Shiny_Feather,_each_one_gives_+}%_feather_generation"),
            "bonusPerLevel": 0,
            "fillPerLevel": 1
        }),
        new OrionUpgradeBase(7, <OrionUpgradeModel>{
            "name": new GameText("Super_Feather Cheapener"),
            "cost": 50000000,
            "costExponent": 1.27,
            "unlock": 5000000000,
            "description": new GameText("All_feather_upgrades_are_}%_cheaper"),
            "bonusPerLevel": 0,
            "fillPerLevel": 20
        }),
        new OrionUpgradeBase(8, <OrionUpgradeModel>{
            "name": new GameText("The_Great Mega_Reset"),
            "cost": 250000000000,
            "costExponent": 20,
            "unlock": 100000000000,
            "description": new GameText("Reset_almost_everything._Gain_a_permanent_Megafeather"),
            "bonusPerLevel": 0,
            "fillPerLevel": 0
        })    
]
}
