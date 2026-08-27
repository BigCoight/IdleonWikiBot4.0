import { ChapterBonusModel } from '../model/chapterBonusModel';
import { SpelunkingChapterModel } from '../model/spelunkingChapterModel';

export class SpelunkingChapterBase { constructor(public index: number, public data: SpelunkingChapterModel) { } }



export const initChapterRepo = () => {
    return [    
        new SpelunkingChapterBase(0, <SpelunkingChapterModel>{
            "index": 0,
            "name": "The fear within",
            "bonuses": [
                {
                    "name": "+{ Base Spelunking Efficiency",
                    "x1": 5,
                    "x2": 0,
                    "scaling": "add",
                    "x3": 1,
                    "x4": 100,
                    "x5": 320,
                    "x6": 0
                },
                {
                    "name": "+{% Total Spelunking Efficiency",
                    "x1": 1000,
                    "x2": 1000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 2000,
                    "x5": 320,
                    "x6": 0
                },
                {
                    "name": "+{% Faster Spelunking Speed",
                    "x1": 30,
                    "x2": 2000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 25000,
                    "x5": 320,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(1, <SpelunkingChapterModel>{
            "index": 1,
            "name": "Decay surrounds",
            "bonuses": [
                {
                    "name": "+{ Base Spelunking Efficiency",
                    "x1": 10,
                    "x2": 0,
                    "scaling": "add",
                    "x3": 1,
                    "x4": 100,
                    "x5": 320,
                    "x6": 0
                },
                {
                    "name": "+{% Spelunking EXP gain",
                    "x1": 30,
                    "x2": 500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 2500,
                    "x5": 80,
                    "x6": 0
                },
                {
                    "name": "}x Total Spelunking POW",
                    "x1": 4,
                    "x2": 1000,
                    "scaling": "decayMulti",
                    "x3": 1,
                    "x4": 10000,
                    "x5": 80,
                    "x6": 0
                },
                {
                    "name": "}x Total Amber Found",
                    "x1": 4,
                    "x2": 1000,
                    "scaling": "decayMulti",
                    "x3": 1,
                    "x4": 200000,
                    "x5": 80,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(2, <SpelunkingChapterModel>{
            "index": 2,
            "name": "This is gospel",
            "bonuses": [
                {
                    "name": "+{ Max Stamina for All Players",
                    "x1": 25,
                    "x2": 500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 100,
                    "x5": 150,
                    "x6": 0
                },
                {
                    "name": "+{% Faster Stamina Regeneration",
                    "x1": 50,
                    "x2": 600,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 10000,
                    "x5": 150,
                    "x6": 0
                },
                {
                    "name": "{% extra Overstim Fill Rate",
                    "x1": 250,
                    "x2": 1000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 200000,
                    "x5": 150,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(3, <SpelunkingChapterModel>{
            "index": 3,
            "name": "No escape",
            "bonuses": [
                {
                    "name": "+{% Max Stamina for All Players",
                    "x1": 10,
                    "x2": 400,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 100,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "+{% Spelunking EXP gain",
                    "x1": 50,
                    "x2": 600,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 4000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "+{% chance to not use up Elixir",
                    "x1": 3,
                    "x2": 1000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 100000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "{% extra Chapter LVs from Pages",
                    "x1": 50,
                    "x2": 2000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 2500000,
                    "x5": 0,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(4, <SpelunkingChapterModel>{
            "index": 4,
            "name": "Sunken Plunder",
            "bonuses": [
                {
                    "name": "+{% Grand Discovery Chance",
                    "x1": 25,
                    "x2": 1000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 100,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "}x Total Amber Found",
                    "x1": 3,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 80000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "}x Total Spelunking POW",
                    "x1": 3,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 5000000,
                    "x5": 0,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(5, <SpelunkingChapterModel>{
            "index": 5,
            "name": "Kelp Primeval",
            "bonuses": [
                {
                    "name": "}x Total Spelunking POW",
                    "x1": 10,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 5000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "}x Total Amber Found",
                    "x1": 10,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 80000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "+{% Faster Stamina Regeneration",
                    "x1": 60,
                    "x2": 6000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 1000000,
                    "x5": 0,
                    "x6": 0
                }
            ]
        }),
        new SpelunkingChapterBase(6, <SpelunkingChapterModel>{
            "index": 6,
            "name": "FILLER",
            "bonuses": [
                {
                    "name": "+{% Filler",
                    "x1": 25,
                    "x2": 1000,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 100,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "}x Filler",
                    "x1": 3,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 80000,
                    "x5": 0,
                    "x6": 0
                },
                {
                    "name": "}x Filler",
                    "x1": 3,
                    "x2": 3500,
                    "scaling": "decay",
                    "x3": 1,
                    "x4": 5000000,
                    "x5": 0,
                    "x6": 0
                }
            ]
        })    
]
}
