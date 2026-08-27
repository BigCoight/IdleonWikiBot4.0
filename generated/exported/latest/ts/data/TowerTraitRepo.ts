import { TowerTraitModel } from '../model/towerTraitModel';

export class TowerTraitBase { constructor(public index: number, public data: TowerTraitModel) { } }



export const initTowerTraitRepo = () => {
    return [    
        new TowerTraitBase(0, <TowerTraitModel>{
            "bonus": "+{% chance to multi hit",
            "x1": 25,
            "x2": 3,
            "upgradedBonus": "Hits push back Non Gigao enemies by +{ pixels",
            "x3": 5,
            "x4": 5
        }),
        new TowerTraitBase(1, <TowerTraitModel>{
            "bonus": "+{% chance to throw 2 fireballs",
            "x1": 15,
            "x2": 4,
            "upgradedBonus": "+{% bigger Explosion radius",
            "x3": 25,
            "x4": 5
        }),
        new TowerTraitBase(2, <TowerTraitModel>{
            "bonus": "Boulders travel +{% farther",
            "x1": 50,
            "x2": 4,
            "upgradedBonus": "Boulders can hit +{ more enemies",
            "x3": 2,
            "x4": 5
        }),
        new TowerTraitBase(3, <TowerTraitModel>{
            "bonus": "Freezing effect slows enemies +{% more",
            "x1": 15,
            "x2": 4,
            "upgradedBonus": "Monsters stay frozen +{ seconds longer",
            "x3": 2,
            "x4": 5
        }),
        new TowerTraitBase(4, <TowerTraitModel>{
            "bonus": "+{% dmg to monsters below 60% HP",
            "x1": 200,
            "x2": 4,
            "upgradedBonus": "All towers in range gain +{% crit chance",
            "x3": 20,
            "x4": 1
        }),
        new TowerTraitBase(5, <TowerTraitModel>{
            "bonus": "Other towers in range get +{% speed",
            "x1": 25,
            "x2": 0,
            "upgradedBonus": "All towers in entire map get +{% dmg",
            "x3": 15,
            "x4": 9
        }),
        new TowerTraitBase(6, <TowerTraitModel>{
            "bonus": "+{ max Underlings from this tower",
            "x1": 1,
            "x2": 4,
            "upgradedBonus": "Underlings push mobs back +{% farther",
            "x3": 25,
            "x4": 5
        }),
        new TowerTraitBase(7, <TowerTraitModel>{
            "bonus": "Poison clouds last +{ seconds longer",
            "x1": 5,
            "x2": 4,
            "upgradedBonus": "Clouds hit monsters +{% more often",
            "x3": 30,
            "x4": 5
        }),
        new TowerTraitBase(8, <TowerTraitModel>{
            "bonus": "+{% chance on cast for fast cooldown",
            "x1": 25,
            "x2": 4,
            "upgradedBonus": "All towers in entire map get +{% dmg",
            "x3": 20,
            "x4": 9
        })    
]
}
