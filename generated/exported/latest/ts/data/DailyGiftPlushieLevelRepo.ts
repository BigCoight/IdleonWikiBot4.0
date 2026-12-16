import { DailyGiftPlushieLevelModel } from '../model/dailyGiftPlushieLevelModel';
import { GameText } from '../model/gameText';
import { PlushieLevelBonusModel } from '../model/plushieLevelBonusModel';

export class DailyGiftPlushieLevelBase { constructor(public index: number, public data: DailyGiftPlushieLevelModel) { } }



export const initDailyGiftPlushieLevelRepo = () => {
    return [    
        new DailyGiftPlushieLevelBase(0, <DailyGiftPlushieLevelModel>{
            "plushie": 0,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 200
            }
        }),
        new DailyGiftPlushieLevelBase(1, <DailyGiftPlushieLevelModel>{
            "plushie": 0,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 500
            }
        }),
        new DailyGiftPlushieLevelBase(2, <DailyGiftPlushieLevelModel>{
            "plushie": 0,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 0,
                "amount": 100
            }
        }),
        new DailyGiftPlushieLevelBase(3, <DailyGiftPlushieLevelModel>{
            "plushie": 1,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 100
            }
        }),
        new DailyGiftPlushieLevelBase(4, <DailyGiftPlushieLevelModel>{
            "plushie": 1,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 1,
                "amount": 25
            }
        }),
        new DailyGiftPlushieLevelBase(5, <DailyGiftPlushieLevelModel>{
            "plushie": 1,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 500
            }
        }),
        new DailyGiftPlushieLevelBase(6, <DailyGiftPlushieLevelModel>{
            "plushie": 2,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 100
            }
        }),
        new DailyGiftPlushieLevelBase(7, <DailyGiftPlushieLevelModel>{
            "plushie": 2,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 1000
            }
        }),
        new DailyGiftPlushieLevelBase(8, <DailyGiftPlushieLevelModel>{
            "plushie": 2,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 3000
            }
        }),
        new DailyGiftPlushieLevelBase(9, <DailyGiftPlushieLevelModel>{
            "plushie": 3,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 25
            }
        }),
        new DailyGiftPlushieLevelBase(10, <DailyGiftPlushieLevelModel>{
            "plushie": 3,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 100
            }
        }),
        new DailyGiftPlushieLevelBase(11, <DailyGiftPlushieLevelModel>{
            "plushie": 3,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 3,
                "amount": 10
            }
        }),
        new DailyGiftPlushieLevelBase(12, <DailyGiftPlushieLevelModel>{
            "plushie": 4,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 300
            }
        }),
        new DailyGiftPlushieLevelBase(13, <DailyGiftPlushieLevelModel>{
            "plushie": 4,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 5000
            }
        }),
        new DailyGiftPlushieLevelBase(14, <DailyGiftPlushieLevelModel>{
            "plushie": 4,
            "level": 2,
            "bonus": {
                "text": new GameText("All_Mining_Plushies_give_2x_Daily_Bonus_"),
                "bonus": undefined,
                "amount": undefined
            }
        })    
]
}
