import { FractalIslandBonusModel } from '../model/fractalIslandBonusModel';
import { GameText } from '../model/gameText';

export class FractalIslandBonusBase { constructor(public index: number, public data: FractalIslandBonusModel) { } }



export const initFractalIslandBonusFacts = () => {
    return [    
        new FractalIslandBonusBase(0, <FractalIslandBonusModel>{
            "index": 0,
            "text": new GameText("1_in_100000_chance_for_Trophy_per_hr_of_Nothing_AFK"),
            "hours": 24
        }),
        new FractalIslandBonusBase(1, <FractalIslandBonusModel>{
            "index": 1,
            "text": new GameText("1.25x_Dungeon_Credits_and_Flurbos_gained"),
            "hours": 200
        }),
        new FractalIslandBonusBase(2, <FractalIslandBonusModel>{
            "index": 2,
            "text": new GameText("-30%_Kitchen_Upgrade_Costs"),
            "hours": 750
        }),
        new FractalIslandBonusBase(3, <FractalIslandBonusModel>{
            "index": 3,
            "text": new GameText("1.20x_Chance_to_find_Sailing_Artifacts"),
            "hours": 2500
        }),
        new FractalIslandBonusBase(4, <FractalIslandBonusModel>{
            "index": 4,
            "text": new GameText("Dirty_Shovel_digs_up_+25%_more_Gold_Nuggets"),
            "hours": 10000
        }),
        new FractalIslandBonusBase(5, <FractalIslandBonusModel>{
            "index": 5,
            "text": new GameText("+100_Star_Talent_Pts"),
            "hours": 20000
        }),
        new FractalIslandBonusBase(6, <FractalIslandBonusModel>{
            "index": 6,
            "text": new GameText("All_Ninja_Twins_get_+2%_Stealth_per_Sneaking_LV"),
            "hours": 40000
        }),
        new FractalIslandBonusBase(7, <FractalIslandBonusModel>{
            "index": 7,
            "text": new GameText("World_7_Bonus..._I_wonder_what_it_will_be..."),
            "hours": 60000
        })    
]
}
