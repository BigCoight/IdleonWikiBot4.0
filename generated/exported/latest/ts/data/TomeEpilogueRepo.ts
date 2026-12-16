import { GameText } from '../model/gameText';
import { TomeEpilogueRowModel } from '../model/tomeEpilogueRowModel';

export class TomeEpilogueRowBase { constructor(public index: number, public data: TomeEpilogueRowModel) { } }



export const initTomeEpilogueRepo = () => {
    return [    
        new TomeEpilogueRowBase(0, <TomeEpilogueRowModel>{
            "index": 0,
            "bonus": new GameText("}x_Bones"),
            "bonusMax": 420,
            "tomeScoreThreshold": 7000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(1, <TomeEpilogueRowModel>{
            "index": 1,
            "bonus": new GameText("}x|Villager_EXP"),
            "bonusMax": 150,
            "tomeScoreThreshold": 1000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(2, <TomeEpilogueRowModel>{
            "index": 2,
            "bonus": new GameText("}x_Dust"),
            "bonusMax": 750,
            "tomeScoreThreshold": 6000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(3, <TomeEpilogueRowModel>{
            "index": 3,
            "bonus": new GameText("}x|Artifact_Find"),
            "bonusMax": 100,
            "tomeScoreThreshold": 3000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(4, <TomeEpilogueRowModel>{
            "index": 4,
            "bonus": new GameText("}x_Amber"),
            "bonusMax": 400,
            "tomeScoreThreshold": 15000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(5, <TomeEpilogueRowModel>{
            "index": 5,
            "bonus": new GameText("+{%|Palette_Luck"),
            "bonusMax": 200,
            "tomeScoreThreshold": 12000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(6, <TomeEpilogueRowModel>{
            "index": 6,
            "bonus": new GameText("}x_Tachyon"),
            "bonusMax": 600,
            "tomeScoreThreshold": 5000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(7, <TomeEpilogueRowModel>{
            "index": 7,
            "bonus": new GameText("+{%|Research_XP"),
            "bonusMax": 20,
            "tomeScoreThreshold": 16000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(8, <TomeEpilogueRowModel>{
            "index": 8,
            "bonus": new GameText("}x_Equinox"),
            "bonusMax": 220,
            "tomeScoreThreshold": 5000,
            "step": 100,
            "power": 0.7,
            "half": 25
        }),
        new TomeEpilogueRowBase(9, <TomeEpilogueRowModel>{
            "index": 9,
            "bonus": new GameText("+{%|W7_Skill_3"),
            "bonusMax": 100,
            "tomeScoreThreshold": 17000,
            "step": 100,
            "power": 0.7,
            "half": 25
        })    
]
}
