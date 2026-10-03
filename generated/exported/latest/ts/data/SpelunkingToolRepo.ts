import { GameText } from '../model/gameText';
import { SpelunkingToolModel } from '../model/spelunkingToolModel';

export class SpelunkingToolBase { constructor(public index: number, public data: SpelunkingToolModel) { } }



export const initSpelunkingToolRepo = () => {
    return [    
        new SpelunkingToolBase(0, <SpelunkingToolModel>{
            "index": 0,
            "name": new GameText("Hammer"),
            "reach": 23,
            "strength": 1,
            "staminaCost": 1
        }),
        new SpelunkingToolBase(1, <SpelunkingToolModel>{
            "index": 1,
            "name": new GameText("Mace"),
            "reach": 40,
            "strength": 2,
            "staminaCost": 2
        }),
        new SpelunkingToolBase(2, <SpelunkingToolModel>{
            "index": 2,
            "name": new GameText("Mallet"),
            "reach": 50,
            "strength": 4,
            "staminaCost": 3
        }),
        new SpelunkingToolBase(3, <SpelunkingToolModel>{
            "index": 3,
            "name": new GameText("Flail"),
            "reach": 60,
            "strength": 7,
            "staminaCost": 4
        }),
        new SpelunkingToolBase(4, <SpelunkingToolModel>{
            "index": 4,
            "name": new GameText("Warhammer"),
            "reach": 85,
            "strength": 15,
            "staminaCost": 7
        }),
        new SpelunkingToolBase(5, <SpelunkingToolModel>{
            "index": 5,
            "name": new GameText("Scepter"),
            "reach": 130,
            "strength": 50,
            "staminaCost": 15
        }),
        new SpelunkingToolBase(6, <SpelunkingToolModel>{
            "index": 6,
            "name": new GameText("Mjolnir"),
            "reach": 35,
            "strength": 250,
            "staminaCost": 25
        })    
]
}
