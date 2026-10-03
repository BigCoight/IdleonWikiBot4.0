import { BubbaCharismaModel } from '../model/bubbaCharismaModel';
import { GameText } from '../model/gameText';

export class BubbaCharismaBase { constructor(public index: number, public data: BubbaCharismaModel) { } }



export const initBubbaCharismaRepo = () => {
    return [    
        new BubbaCharismaBase(0, <BubbaCharismaModel>{
            "index": 0,
            "name": new GameText("Hustle"),
            "description": new GameText("}x____"),
            "bonus": 10
        }),
        new BubbaCharismaBase(1, <BubbaCharismaModel>{
            "index": 1,
            "name": new GameText("Rizz"),
            "description": new GameText("-$%_Costs"),
            "bonus": 2
        }),
        new BubbaCharismaBase(2, <BubbaCharismaModel>{
            "index": 2,
            "name": new GameText("Joy"),
            "description": new GameText("}x_Happiness"),
            "bonus": 5
        }),
        new BubbaCharismaBase(3, <BubbaCharismaModel>{
            "index": 3,
            "name": new GameText("Courage"),
            "description": new GameText("+{%_Dice_luk"),
            "bonus": 1
        }),
        new BubbaCharismaBase(4, <BubbaCharismaModel>{
            "index": 4,
            "name": new GameText("Mindful"),
            "description": new GameText("+{%_2x_LVs"),
            "bonus": 0.1
        }),
        new BubbaCharismaBase(5, <BubbaCharismaModel>{
            "index": 5,
            "name": new GameText("Savvy"),
            "description": new GameText("+{%_Coins"),
            "bonus": 1
        })    
]
}
