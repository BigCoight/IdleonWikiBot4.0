import { DungeonEnhancementModel } from '../model/dungeonEnhancementModel';

export class DungeonEnhancementBase { constructor(public index: number, public data: DungeonEnhancementModel) { } }



export const initDungeonEnhancementRepo = () => {
    return [    
        new DungeonEnhancementBase(0, <DungeonEnhancementModel>{
            "effect": "% CRIT CHANCE",
            "minimum": 6,
            "maximum": 18,
            "tier": 0
        }),
        new DungeonEnhancementBase(1, <DungeonEnhancementModel>{
            "effect": "% TOTAL DAMAGE",
            "minimum": 5,
            "maximum": 30,
            "tier": 0
        }),
        new DungeonEnhancementBase(2, <DungeonEnhancementModel>{
            "effect": "% BOSS DAMAGE",
            "minimum": 10,
            "maximum": 40,
            "tier": 0
        }),
        new DungeonEnhancementBase(3, <DungeonEnhancementModel>{
            "effect": "% MASTERY",
            "minimum": 10,
            "maximum": 32,
            "tier": 0
        }),
        new DungeonEnhancementBase(4, <DungeonEnhancementModel>{
            "effect": "% CRIT DMG",
            "minimum": 30,
            "maximum": 100,
            "tier": 0
        }),
        new DungeonEnhancementBase(5, <DungeonEnhancementModel>{
            "effect": "% MOVE SPEED",
            "minimum": 3,
            "maximum": 5,
            "tier": 1
        }),
        new DungeonEnhancementBase(6, <DungeonEnhancementModel>{
            "effect": "% TOTAL HP",
            "minimum": 8,
            "maximum": 25,
            "tier": 1
        }),
        new DungeonEnhancementBase(7, <DungeonEnhancementModel>{
            "effect": "% TOTAL MP",
            "minimum": 8,
            "maximum": 25,
            "tier": 1
        }),
        new DungeonEnhancementBase(8, <DungeonEnhancementModel>{
            "effect": "% BLOCK CHANCE",
            "minimum": 3,
            "maximum": 6,
            "tier": 1
        }),
        new DungeonEnhancementBase(9, <DungeonEnhancementModel>{
            "effect": "% BOSS DAMAGE",
            "minimum": 5,
            "maximum": 15,
            "tier": 1
        }),
        new DungeonEnhancementBase(10, <DungeonEnhancementModel>{
            "effect": "% CASH FROM MOBS",
            "minimum": 15,
            "maximum": 40,
            "tier": 2
        }),
        new DungeonEnhancementBase(11, <DungeonEnhancementModel>{
            "effect": "% DROP CHANCE",
            "minimum": 8,
            "maximum": 20,
            "tier": 2
        }),
        new DungeonEnhancementBase(12, <DungeonEnhancementModel>{
            "effect": "% XTRA DICE CHANCE",
            "minimum": 25,
            "maximum": 50,
            "tier": 2
        }),
        new DungeonEnhancementBase(13, <DungeonEnhancementModel>{
            "effect": "% TOTAL DAMAGE",
            "minimum": 3,
            "maximum": 15,
            "tier": 2
        })    
]
}
