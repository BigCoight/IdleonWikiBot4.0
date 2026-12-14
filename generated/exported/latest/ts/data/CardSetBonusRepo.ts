import { BonusMapModel } from '../model/bonusMapModel';
import { GameText } from '../model/gameText';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initCardSetBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 0,
            "bonus": new GameText("{%_EXP_if_below_Lv_50")
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 1,
            "bonus": new GameText("{%_All_Food_Effect")
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 2,
            "bonus": new GameText("{%_Skill_Efficiency")
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 3,
            "bonus": new GameText("{%_Skill_EXP_Gain")
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 4,
            "bonus": new GameText("{%_DEF_and_ACC")
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 5,
            "bonus": new GameText("{%_Dmg,_Drop,_and_EXP")
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 6,
            "bonus": new GameText("{%_Drop_Rate")
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 7,
            "bonus": new GameText("{%_Skill_AFK_Gain_Rate")
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 8,
            "bonus": new GameText("{%_more_Dungeon_Credits")
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 9,
            "bonus": new GameText("{%_Crit_Chance")
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 10,
            "bonus": new GameText("{%_Fight_AFK_Gain_Rate")
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 11,
            "bonus": new GameText("{%_Multikill_Per_Tier")
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 12,
            "bonus": new GameText("{%_Class_Exp_(Multi)")
        }),
        new BonusMapBase(13, <BonusMapModel>{
            "id": 13,
            "bonus": new GameText("{%_Skill_Exp_(Multi)")
        })    
]
}
