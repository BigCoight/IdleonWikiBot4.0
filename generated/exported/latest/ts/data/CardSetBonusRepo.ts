import { BonusMapModel } from '../model/bonusMapModel';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initCardSetBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 0,
            "bonus": "{% EXP if below Lv 50"
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 1,
            "bonus": "{% All Food Effect"
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 2,
            "bonus": "{% Skill Efficiency"
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 3,
            "bonus": "{% Skill EXP Gain"
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 4,
            "bonus": "{% DEF and ACC"
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 5,
            "bonus": "{% Dmg, Drop, and EXP"
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 6,
            "bonus": "{% Drop Rate"
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 7,
            "bonus": "{% Skill AFK Gain Rate"
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 8,
            "bonus": "{% more Dungeon Credits"
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 9,
            "bonus": "{% Crit Chance"
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 10,
            "bonus": "{% Fight AFK Gain Rate"
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 11,
            "bonus": "{% Multikill Per Tier"
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 12,
            "bonus": "{% Class Exp (Multi)"
        })    
]
}
