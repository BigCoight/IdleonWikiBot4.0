import { DailyGiftPlushieLevelCopiesModel } from '../model/dailyGiftPlushieLevelCopiesModel';
import { GameText } from '../model/gameText';
import { PlushieLevelBonusModel } from '../model/plushieLevelBonusModel';

export class DailyGiftPlushieLevelCopiesBase { constructor(public index: number, public data: DailyGiftPlushieLevelCopiesModel) { } }



export const initDailyGiftPlushieLevelsCopies = () => {
    return [    
        new DailyGiftPlushieLevelCopiesBase(0, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 0,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 200
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelCopiesBase(1, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 0,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 500
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelCopiesBase(2, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 0,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 0,
                "amount": 100
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelCopiesBase(3, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 1,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 100
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelCopiesBase(4, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 1,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 1,
                "amount": 25
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelCopiesBase(5, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 1,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 500
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelCopiesBase(6, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 2,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 100
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelCopiesBase(7, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 2,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 1000
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelCopiesBase(8, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 2,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 3000
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelCopiesBase(9, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 3,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 25
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelCopiesBase(10, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 3,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 100
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelCopiesBase(11, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 3,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 3,
                "amount": 10
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelCopiesBase(12, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 4,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 300
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelCopiesBase(13, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 4,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 5000
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelCopiesBase(14, <DailyGiftPlushieLevelCopiesModel>{
            "plushie": 4,
            "level": 2,
            "bonus": {
                "text": new GameText("All_Mining_Plushies_give_2x_Daily_Bonus_"),
                "bonus": undefined,
                "amount": undefined
            },
            "copies": 3
        })    
]
}
