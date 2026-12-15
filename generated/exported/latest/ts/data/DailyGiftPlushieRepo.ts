import { DailyGiftPlushieModel } from '../model/dailyGiftPlushieModel';
import { GameText } from '../model/gameText';
import { PlushieLevelBonusModel } from '../model/plushieLevelBonusModel';

export class DailyGiftPlushieBase { constructor(public index: number, public data: DailyGiftPlushieModel) { } }



export const initDailyGiftPlushieRepo = () => {
    return [    
        new DailyGiftPlushieBase(0, <DailyGiftPlushieModel>{
            "plushie": 0,
            "set": 0,
            "name": new GameText("Mushie"),
            "rarity": 3,
            "unreadColumn3": new GameText("f"),
            "unreadColumn4": new GameText("f"),
            "level0": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 200
            },
            "level1": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 500
            },
            "level2": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 0,
                "amount": 100
            },
            "unreadLevel3": new GameText("_"),
            "unreadLevel4": new GameText("_"),
            "unreadLevel5": new GameText("_")
        }),
        new DailyGiftPlushieBase(1, <DailyGiftPlushieModel>{
            "plushie": 1,
            "set": 0,
            "name": new GameText("Shroom"),
            "rarity": 2,
            "unreadColumn3": new GameText("f"),
            "unreadColumn4": new GameText("f"),
            "level0": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 100
            },
            "level1": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 1,
                "amount": 25
            },
            "level2": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 500
            },
            "unreadLevel3": new GameText("_"),
            "unreadLevel4": new GameText("_"),
            "unreadLevel5": new GameText("_")
        }),
        new DailyGiftPlushieBase(2, <DailyGiftPlushieModel>{
            "plushie": 2,
            "set": 0,
            "name": new GameText("Coco"),
            "rarity": 2,
            "unreadColumn3": new GameText("f"),
            "unreadColumn4": new GameText("f"),
            "level0": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 100
            },
            "level1": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 1000
            },
            "level2": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 3000
            },
            "unreadLevel3": new GameText("_"),
            "unreadLevel4": new GameText("_"),
            "unreadLevel5": new GameText("_")
        }),
        new DailyGiftPlushieBase(3, <DailyGiftPlushieModel>{
            "plushie": 3,
            "set": 0,
            "name": new GameText("Mashed"),
            "rarity": 1,
            "unreadColumn3": new GameText("f"),
            "unreadColumn4": new GameText("f"),
            "level0": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 25
            },
            "level1": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 100
            },
            "level2": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 3,
                "amount": 10
            },
            "unreadLevel3": new GameText("_"),
            "unreadLevel4": new GameText("_"),
            "unreadLevel5": new GameText("_")
        }),
        new DailyGiftPlushieBase(4, <DailyGiftPlushieModel>{
            "plushie": 4,
            "set": 0,
            "name": new GameText("Moonmoon"),
            "rarity": 0,
            "unreadColumn3": new GameText("f"),
            "unreadColumn4": new GameText("f"),
            "level0": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 300
            },
            "level1": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 5000
            },
            "level2": {
                "text": new GameText("All_Mining_Plushies_give_2x_Daily_Bonus_"),
                "bonus": undefined,
                "amount": undefined
            },
            "unreadLevel3": new GameText("_"),
            "unreadLevel4": new GameText("_"),
            "unreadLevel5": new GameText("_")
        })    
]
}
