import { DailyGiftCodeModel } from '../model/dailyGiftCodeModel';
import { GameText } from '../model/gameText';

export class DailyGiftCodeBase { constructor(public index: number, public data: DailyGiftCodeModel) { } }



export const initDailyGiftCodeRepo = () => {
    return [    
        new DailyGiftCodeBase(0, <DailyGiftCodeModel>{
            "position": 0,
            "code": "DOGGIEFTW",
            "reward": new GameText("10_Event_PTS_&_5_Arcade_Cosmic_Balls_&_2_Arcade_Omega_Balls")
        }),
        new DailyGiftCodeBase(1, <DailyGiftCodeModel>{
            "position": 1,
            "code": "DIGDUGWOW",
            "reward": new GameText("5_Mining_Gifts")
        }),
        new DailyGiftCodeBase(2, <DailyGiftCodeModel>{
            "position": 2,
            "code": "IREADGOOD",
            "reward": new GameText("5_Mining_Gifts")
        }),
        new DailyGiftCodeBase(3, <DailyGiftCodeModel>{
            "position": 3,
            "code": "GRIFFYBIT",
            "reward": new GameText("5_Mining_Gifts_&_300_Gems_&_10_Event_PTS")
        }),
        new DailyGiftCodeBase(4, <DailyGiftCodeModel>{
            "position": 4,
            "code": "QPZRYUIOG",
            "reward": new GameText("Hey_code_digger_lets_keep_these_codes_between_us_aight_homie")
        }),
        new DailyGiftCodeBase(5, <DailyGiftCodeModel>{
            "position": 5,
            "code": "MERRYXMAS",
            "reward": new GameText("10_Event_Plays")
        })    
]
}
