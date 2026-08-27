import { OwlUpgradeModel } from '../model/owlUpgradeModel';

export class OwlUpgradeBase { constructor(public index: number, public data: OwlUpgradeModel) { } }



export const initOrionUpgradeRepo = () => {
    return [    
        new OwlUpgradeBase(0, <OwlUpgradeModel>{
            "name": "Feather Generation",
            "x0": 5,
            "x1": 1.1,
            "unlock": 100,
            "description": "Generates } feather per second",
            "x2": 0
        }),
        new OwlUpgradeBase(1, <OwlUpgradeModel>{
            "name": "Bonuses of Orion",
            "x0": 350,
            "x1": 25,
            "unlock": 1000,
            "description": "Gain a permanent bonus in the real game! This upgrade never resets.",
            "x2": 0
        }),
        new OwlUpgradeBase(2, <OwlUpgradeModel>{
            "name": "Feather Multiplier",
            "x0": 500,
            "x1": 1.11,
            "unlock": 2500,
            "description": "Boosts feather generation by +}%",
            "x2": 0
        }),
        new OwlUpgradeBase(3, <OwlUpgradeModel>{
            "name": "Feather Cheapener",
            "x0": 3000,
            "x1": 1.16,
            "unlock": 30000,
            "description": "All feather upgrades are @% cheaper",
            "x2": 0
        }),
        new OwlUpgradeBase(4, <OwlUpgradeModel>{
            "name": "Feather Restart",
            "x0": 1000000,
            "x1": 14,
            "unlock": 750000,
            "description": "Reset almost all Upgrades and Feathers. Generate {x Feathers",
            "x2": 0
        }),
        new OwlUpgradeBase(5, <OwlUpgradeModel>{
            "name": "Super Feather Production",
            "x0": 2000000,
            "x1": 1.12,
            "unlock": 10000000,
            "description": "Generates +} more feathers per second",
            "x2": 0
        }),
        new OwlUpgradeBase(6, <OwlUpgradeModel>{
            "name": "Shiny Feathers",
            "x0": 5000000,
            "x1": 1.4,
            "unlock": 250000000,
            "description": "Rare chance for a Shiny Feather, each one gives +}% feather generation",
            "x2": 0
        }),
        new OwlUpgradeBase(7, <OwlUpgradeModel>{
            "name": "Super Feather Cheapener",
            "x0": 50000000,
            "x1": 1.27,
            "unlock": 5000000000,
            "description": "All feather upgrades are }% cheaper",
            "x2": 0
        }),
        new OwlUpgradeBase(8, <OwlUpgradeModel>{
            "name": "The Great Mega Reset",
            "x0": 250000000000,
            "x1": 20,
            "unlock": 100000000000,
            "description": "Reset almost everything. Gain a permanent Megafeather",
            "x2": 0
        })    
]
}
