import { ButtonBonusModel } from '../model/buttonBonusModel';
import { GameText } from '../model/gameText';

export class ButtonBonusBase { constructor(public index: number, public data: ButtonBonusModel) { } }



export const initButtonBonusFacts = () => {
    return [    
        new ButtonBonusBase(0, <ButtonBonusModel>{
            "index": 0,
            "perPress": 2,
            "label": new GameText("}x_Res._XP割")
        }),
        new ButtonBonusBase(1, <ButtonBonusModel>{
            "index": 1,
            "perPress": 3,
            "label": new GameText("}x_Minehead@薄")
        }),
        new ButtonBonusBase(2, <ButtonBonusModel>{
            "index": 2,
            "perPress": 2,
            "label": new GameText("}x_Sushi@蔵")
        }),
        new ButtonBonusBase(3, <ButtonBonusModel>{
            "index": 3,
            "perPress": 2,
            "label": new GameText("}x_Arti.@Odds")
        }),
        new ButtonBonusBase(4, <ButtonBonusModel>{
            "index": 4,
            "perPress": 4,
            "label": new GameText("}x_Xtra明")
        }),
        new ButtonBonusBase(5, <ButtonBonusModel>{
            "index": 5,
            "perPress": 5,
            "label": new GameText("}x_Spelunk@番")
        }),
        new ButtonBonusBase(6, <ButtonBonusModel>{
            "index": 6,
            "perPress": 4,
            "label": new GameText("}x_Cooking_SPD")
        }),
        new ButtonBonusBase(7, <ButtonBonusModel>{
            "index": 7,
            "perPress": 25,
            "label": new GameText("}x_Crop_Evo")
        }),
        new ButtonBonusBase(8, <ButtonBonusModel>{
            "index": 8,
            "perPress": 5,
            "label": new GameText("+{%_Class_XP")
        })    
]
}
