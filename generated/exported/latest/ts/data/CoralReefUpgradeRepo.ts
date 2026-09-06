import { CoralReefUpgradeModel } from '../model/coralReefUpgradeModel';
import { GameText } from '../model/gameText';

export class CoralReefUpgradeBase { constructor(public index: number, public data: CoralReefUpgradeModel) { } }



export const initCoralReefUpgradeRepo = () => {
    return [    
        new CoralReefUpgradeBase(0, <CoralReefUpgradeModel>{
            "desc": new GameText("Every_day_you_play,_your_Grind_Time_bubble_gets_+{_LVs"),
            "x0": 15,
            "x1": 10,
            "x2": 1.25,
            "x3": 243,
            "x4": 0,
            "x5": 274,
            "x6": 22,
            "x7": 324,
            "x8": 19,
            "x9": 31,
            "x10": 171,
            "x11": 389
        }),
        new CoralReefUpgradeBase(1, <CoralReefUpgradeModel>{
            "desc": new GameText("Orange..."),
            "x0": 1,
            "x1": 10,
            "x2": 1.5,
            "x3": 300,
            "x4": 332,
            "x5": 63,
            "x6": 400,
            "x7": 300,
            "x8": 20,
            "x9": 0,
            "x10": 400,
            "x11": 400
        }),
        new CoralReefUpgradeBase(2, <CoralReefUpgradeModel>{
            "desc": new GameText("Adds_a_new_bonus_to_your_Tome's_Epilogue_in_World_4,_which_goes_up_with_your_Tome_Score!"),
            "x0": 10,
            "x1": 15,
            "x2": 1.75,
            "x3": 236,
            "x4": 328,
            "x5": 248,
            "x6": 350,
            "x7": 309,
            "x8": 25,
            "x9": 0,
            "x10": 479,
            "x11": 381
        }),
        new CoralReefUpgradeBase(3, <CoralReefUpgradeModel>{
            "desc": new GameText("Adds_a_new_mini_'Ninja_Knowledge'_upgrade,_level_it_up_with_your_Jade!"),
            "x0": 12,
            "x1": 10,
            "x2": 1.65,
            "x3": 263,
            "x4": 611,
            "x5": 270,
            "x6": 647,
            "x7": 325,
            "x8": 24,
            "x9": 0,
            "x10": 789,
            "x11": 384
        }),
        new CoralReefUpgradeBase(4, <CoralReefUpgradeModel>{
            "desc": new GameText("The_Gallery_gives_+{%_higher_bonuses,_@_and_has_+}_more_slots_for_Trophies"),
            "x0": 10,
            "x1": 40,
            "x2": 1.6,
            "x3": 290,
            "x4": 0,
            "x5": 13,
            "x6": 24,
            "x7": 95,
            "x8": 28,
            "x9": 13,
            "x10": 164,
            "x11": 189
        }),
        new CoralReefUpgradeBase(5, <CoralReefUpgradeModel>{
            "desc": new GameText("Blue..."),
            "x0": 1,
            "x1": 10,
            "x2": 1.5,
            "x3": 300,
            "x4": 615,
            "x5": 52,
            "x6": 400,
            "x7": 300,
            "x8": 20,
            "x9": 0,
            "x10": 400,
            "x11": 400
        })    
]
}
