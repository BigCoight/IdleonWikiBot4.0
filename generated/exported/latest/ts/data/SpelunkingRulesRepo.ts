import { GameText } from '../model/gameText';
import { SpelunkingRulesModel } from '../model/spelunkingRulesModel';

export class SpelunkingRulesBase { constructor(public index: number, public data: SpelunkingRulesModel) { } }



export const initSpelunkingRulesRepo = () => {
    return [    
        new SpelunkingRulesBase(0, <SpelunkingRulesModel>{
            "characterSlots": [
                3,
                4,
                5,
                6,
                7,
                8,
                9,
                10,
                10,
                10,
                11,
                11,
                12,
                12,
                12
            ],
            "runBonusTexts": [
                new GameText("$%_Stamina_Returned"),
                new GameText("NA"),
                new GameText("Stamina_Shield_Active"),
                new GameText("$%_Bonus_Amber"),
                new GameText("$x_Total_POW"),
                new GameText("$_Booms_Left"),
                new GameText("$%_Chance_for_2x_Amber"),
                new GameText("Shadower_Mach_$"),
                new GameText("NA"),
                new GameText("5x_Grand_Discoveries"),
                new GameText("$"),
                new GameText("NA"),
                new GameText("$x_Extra_Amber")
            ]
        })    
]
}
