import { GameText } from '../model/gameText';
import { SpelunkingHaulModel } from '../model/spelunkingHaulModel';

export class SpelunkingHaulBase { constructor(public index: number, public data: SpelunkingHaulModel) { } }



export const initSpelunkingHaulRepo = () => {
    return [    
        new SpelunkingHaulBase(0, <SpelunkingHaulModel>{
            "position": 1,
            "name": new GameText("Amber"),
            "colour": new GameText("255,206,70"),
            "usesPerRun": 2
        }),
        new SpelunkingHaulBase(1, <SpelunkingHaulModel>{
            "position": 2,
            "name": new GameText("Prisma_Bubbles"),
            "colour": new GameText("241,179,187"),
            "usesPerRun": 10
        }),
        new SpelunkingHaulBase(2, <SpelunkingHaulModel>{
            "position": 3,
            "name": new GameText("Exalted_Stamp_Frags"),
            "colour": new GameText("129,255,255"),
            "usesPerRun": 2
        }),
        new SpelunkingHaulBase(3, <SpelunkingHaulModel>{
            "position": 4,
            "name": new GameText("Snail_Mail"),
            "colour": new GameText("255,163,73"),
            "usesPerRun": 1
        }),
        new SpelunkingHaulBase(4, <SpelunkingHaulModel>{
            "position": 5,
            "name": new GameText("Blinding_Lantern"),
            "colour": new GameText("190,255,90"),
            "usesPerRun": 2
        }),
        new SpelunkingHaulBase(5, <SpelunkingHaulModel>{
            "position": 6,
            "name": new GameText("Sigil_Syrup"),
            "colour": new GameText("235,115,7"),
            "usesPerRun": 3
        }),
        new SpelunkingHaulBase(6, <SpelunkingHaulModel>{
            "position": 7,
            "name": new GameText("Spirit_Offering"),
            "colour": new GameText("188,255,189"),
            "usesPerRun": 1
        }),
        new SpelunkingHaulBase(7, <SpelunkingHaulModel>{
            "position": 8,
            "name": new GameText("Strange_Gold_Piece"),
            "colour": new GameText("214,145,255"),
            "usesPerRun": 1
        }),
        new SpelunkingHaulBase(8, <SpelunkingHaulModel>{
            "position": 9,
            "name": new GameText("Rockenstone"),
            "colour": new GameText("255,230,136"),
            "usesPerRun": 4
        }),
        new SpelunkingHaulBase(9, <SpelunkingHaulModel>{
            "position": 10,
            "name": new GameText("Sheetmetal"),
            "colour": new GameText("249,241,179"),
            "usesPerRun": 1
        }),
        new SpelunkingHaulBase(10, <SpelunkingHaulModel>{
            "position": 11,
            "name": new GameText("Popcorn"),
            "colour": new GameText("255,75,69"),
            "usesPerRun": 1
        }),
        new SpelunkingHaulBase(11, <SpelunkingHaulModel>{
            "position": 12,
            "name": new GameText("Pillario"),
            "colour": new GameText("255,116,239"),
            "usesPerRun": 1
        })    
]
}
