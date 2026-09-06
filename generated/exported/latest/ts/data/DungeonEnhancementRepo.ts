import { DungeonEnhancementModel } from '../model/dungeonEnhancementModel';
import { GameText } from '../model/gameText';

export class DungeonEnhancementBase { constructor(public index: number, public data: DungeonEnhancementModel) { } }



export const initDungeonEnhancementRepo = () => {
    return [    
        new DungeonEnhancementBase(0, <DungeonEnhancementModel>{
            "effect": new GameText("%_CRIT_CHANCE_"),
            "minimum": 6,
            "maximum": 18,
            "tier": 0
        }),
        new DungeonEnhancementBase(1, <DungeonEnhancementModel>{
            "effect": new GameText("%_TOTAL_DAMAGE_"),
            "minimum": 5,
            "maximum": 30,
            "tier": 0
        }),
        new DungeonEnhancementBase(2, <DungeonEnhancementModel>{
            "effect": new GameText("%_BOSS_DAMAGE_"),
            "minimum": 10,
            "maximum": 40,
            "tier": 0
        }),
        new DungeonEnhancementBase(3, <DungeonEnhancementModel>{
            "effect": new GameText("%_MASTERY_"),
            "minimum": 10,
            "maximum": 32,
            "tier": 0
        }),
        new DungeonEnhancementBase(4, <DungeonEnhancementModel>{
            "effect": new GameText("%_CRIT_DMG_"),
            "minimum": 30,
            "maximum": 100,
            "tier": 0
        }),
        new DungeonEnhancementBase(5, <DungeonEnhancementModel>{
            "effect": new GameText("%_MOVE_SPEED_"),
            "minimum": 3,
            "maximum": 5,
            "tier": 1
        }),
        new DungeonEnhancementBase(6, <DungeonEnhancementModel>{
            "effect": new GameText("%_TOTAL_HP_"),
            "minimum": 8,
            "maximum": 25,
            "tier": 1
        }),
        new DungeonEnhancementBase(7, <DungeonEnhancementModel>{
            "effect": new GameText("%_TOTAL_MP_"),
            "minimum": 8,
            "maximum": 25,
            "tier": 1
        }),
        new DungeonEnhancementBase(8, <DungeonEnhancementModel>{
            "effect": new GameText("%_BLOCK_CHANCE"),
            "minimum": 3,
            "maximum": 6,
            "tier": 1
        }),
        new DungeonEnhancementBase(9, <DungeonEnhancementModel>{
            "effect": new GameText("%_BOSS_DAMAGE_"),
            "minimum": 5,
            "maximum": 15,
            "tier": 1
        }),
        new DungeonEnhancementBase(10, <DungeonEnhancementModel>{
            "effect": new GameText("%_CASH_FROM_MOBS"),
            "minimum": 15,
            "maximum": 40,
            "tier": 2
        }),
        new DungeonEnhancementBase(11, <DungeonEnhancementModel>{
            "effect": new GameText("%_DROP_CHANCE"),
            "minimum": 8,
            "maximum": 20,
            "tier": 2
        }),
        new DungeonEnhancementBase(12, <DungeonEnhancementModel>{
            "effect": new GameText("%_XTRA_DICE_CHANCE"),
            "minimum": 25,
            "maximum": 50,
            "tier": 2
        }),
        new DungeonEnhancementBase(13, <DungeonEnhancementModel>{
            "effect": new GameText("%_TOTAL_DAMAGE_"),
            "minimum": 3,
            "maximum": 15,
            "tier": 2
        })    
]
}
