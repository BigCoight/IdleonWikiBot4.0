import { DailyGiftPlushieLevelsCopiesRowModel } from '../model/dailyGiftPlushieLevelsCopiesRowModel';
import { GameText } from '../model/gameText';
import { PlushieLevelBonusModel } from '../model/plushieLevelBonusModel';

export class DailyGiftPlushieLevelsCopiesRowBase { constructor(public index: number, public data: DailyGiftPlushieLevelsCopiesRowModel) { } }



export const initDailyGiftPlushieLevelsCopies = () => {
    return [    
        new DailyGiftPlushieLevelsCopiesRowBase(0, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 0,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 200
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(1, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 0,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 500
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(2, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 0,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 0,
                "amount": 100
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(3, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 1,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 100
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(4, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 1,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 1,
                "amount": 25
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(5, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 1,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 500
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(6, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 2,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 100
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(7, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 2,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 1000
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(8, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 2,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 2,
                "amount": 3000
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(9, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 3,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 25
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(10, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 3,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 3,
                "amount": 100
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(11, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 3,
            "level": 2,
            "bonus": {
                "text": new GameText("+{_$_(Daily)"),
                "bonus": 3,
                "amount": 10
            },
            "copies": 3
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(12, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 4,
            "level": 0,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 1,
                "amount": 300
            },
            "copies": 1
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(13, <DailyGiftPlushieLevelsCopiesRowModel>{
            "plushie": 4,
            "level": 1,
            "bonus": {
                "text": new GameText("+{_$"),
                "bonus": 0,
                "amount": 5000
            },
            "copies": 2
        }),
        new DailyGiftPlushieLevelsCopiesRowBase(14, <DailyGiftPlushieLevelsCopiesRowModel>{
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
