import { GameText } from '../model/gameText';
import { SpelunkingAmberModel } from '../model/spelunkingAmberModel';

export class SpelunkingAmberBase { constructor(public index: number, public data: SpelunkingAmberModel) { } }



export const initSpelunkingAmberRepo = () => {
    return [    
        new SpelunkingAmberBase(0, <SpelunkingAmberModel>{
            "tier": 0,
            "denominator": 1,
            "colour": new GameText(""),
            "unlockedBy": new GameText("")
        }),
        new SpelunkingAmberBase(1, <SpelunkingAmberModel>{
            "tier": 1,
            "denominator": 1000,
            "colour": new GameText("Blue"),
            "unlockedBy": new GameText("Blue Amber Exclusivity Agreement")
        }),
        new SpelunkingAmberBase(2, <SpelunkingAmberModel>{
            "tier": 2,
            "denominator": 1000000000,
            "colour": new GameText("Green"),
            "unlockedBy": new GameText("The Green Amber Clause of the Contract")
        }),
        new SpelunkingAmberBase(3, <SpelunkingAmberModel>{
            "tier": 3,
            "denominator": 1000000000000000000000,
            "colour": new GameText("Red"),
            "unlockedBy": new GameText("The Red Amber Fine Print of the Contract")
        }),
        new SpelunkingAmberBase(4, <SpelunkingAmberModel>{
            "tier": 4,
            "denominator": 1000000000000000000000000000000000000,
            "colour": new GameText("Pink"),
            "unlockedBy": new GameText("The Pink Amber Purposefully-Misleading-Part of the Contract")
        })    
]
}
