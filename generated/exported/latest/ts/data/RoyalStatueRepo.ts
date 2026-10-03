import { GameText } from '../model/gameText';
import { RoyalStatueModel } from '../model/royalStatueModel';

export class RoyalStatueBase { constructor(public index: number, public data: RoyalStatueModel) { } }



export const initRoyalStatueRepo = () => {
    return [    
        new RoyalStatueBase(0, <RoyalStatueModel>{
            "index": 0,
            "description": new GameText("}千_TOTAL_DAMAGE"),
            "baseBonus": 200,
            "bonusPerLevel": 15
        }),
        new RoyalStatueBase(1, <RoyalStatueModel>{
            "index": 1,
            "description": new GameText("}千_DROP_RATE"),
            "baseBonus": 50,
            "bonusPerLevel": 5
        }),
        new RoyalStatueBase(2, <RoyalStatueModel>{
            "index": 2,
            "description": new GameText("}千_EXTRA_KILLS"),
            "baseBonus": 30,
            "bonusPerLevel": 3
        }),
        new RoyalStatueBase(3, <RoyalStatueModel>{
            "index": 3,
            "description": new GameText("}千_CLASS_EXP"),
            "baseBonus": 300,
            "bonusPerLevel": 20
        }),
        new RoyalStatueBase(4, <RoyalStatueModel>{
            "index": 4,
            "description": new GameText("4"),
            "baseBonus": 10,
            "bonusPerLevel": 3
        }),
        new RoyalStatueBase(5, <RoyalStatueModel>{
            "index": 5,
            "description": new GameText("5"),
            "baseBonus": 10,
            "bonusPerLevel": 3
        }),
        new RoyalStatueBase(6, <RoyalStatueModel>{
            "index": 6,
            "description": new GameText("6"),
            "baseBonus": 10,
            "bonusPerLevel": 3
        }),
        new RoyalStatueBase(7, <RoyalStatueModel>{
            "index": 7,
            "description": new GameText("7"),
            "baseBonus": 10,
            "bonusPerLevel": 3
        })    
]
}
