import { GameText } from '../model/gameText';
import { TomeEpilogueBonusModel } from '../model/tomeEpilogueBonusModel';

export class TomeEpilogueBonusBase { constructor(public index: number, public data: TomeEpilogueBonusModel) { } }



export const initTomeEpilogueBonusRepo = () => {
    return [    
        new TomeEpilogueBonusBase(0, <TomeEpilogueBonusModel>{
            "index": 0,
            "bonus": new GameText("}x_Bones"),
            "bonusMax": 420,
            "tomeScoreThreshold": 7000
        }),
        new TomeEpilogueBonusBase(1, <TomeEpilogueBonusModel>{
            "index": 1,
            "bonus": new GameText("}x|Villager_EXP"),
            "bonusMax": 150,
            "tomeScoreThreshold": 1000
        }),
        new TomeEpilogueBonusBase(2, <TomeEpilogueBonusModel>{
            "index": 2,
            "bonus": new GameText("}x_Dust"),
            "bonusMax": 750,
            "tomeScoreThreshold": 6000
        }),
        new TomeEpilogueBonusBase(3, <TomeEpilogueBonusModel>{
            "index": 3,
            "bonus": new GameText("}x|Artifact_Find"),
            "bonusMax": 100,
            "tomeScoreThreshold": 3000
        }),
        new TomeEpilogueBonusBase(4, <TomeEpilogueBonusModel>{
            "index": 4,
            "bonus": new GameText("}x_Amber"),
            "bonusMax": 400,
            "tomeScoreThreshold": 15000
        }),
        new TomeEpilogueBonusBase(5, <TomeEpilogueBonusModel>{
            "index": 5,
            "bonus": new GameText("+{%|Palette_Luck"),
            "bonusMax": 200,
            "tomeScoreThreshold": 12000
        }),
        new TomeEpilogueBonusBase(6, <TomeEpilogueBonusModel>{
            "index": 6,
            "bonus": new GameText("}x_Tachyon"),
            "bonusMax": 600,
            "tomeScoreThreshold": 5000
        }),
        new TomeEpilogueBonusBase(7, <TomeEpilogueBonusModel>{
            "index": 7,
            "bonus": new GameText("+{%|Research_XP"),
            "bonusMax": 20,
            "tomeScoreThreshold": 16000
        }),
        new TomeEpilogueBonusBase(8, <TomeEpilogueBonusModel>{
            "index": 8,
            "bonus": new GameText("}x_Equinox"),
            "bonusMax": 220,
            "tomeScoreThreshold": 5000
        }),
        new TomeEpilogueBonusBase(9, <TomeEpilogueBonusModel>{
            "index": 9,
            "bonus": new GameText("+{%|W7_Skill_3"),
            "bonusMax": 100,
            "tomeScoreThreshold": 17000
        }),
        new TomeEpilogueBonusBase(10, <TomeEpilogueBonusModel>{
            "index": 10,
            "bonus": new GameText("filler"),
            "bonusMax": 500,
            "tomeScoreThreshold": 5000
        })    
]
}
