import { FarmingEventStickerModel } from '../model/farmingEventStickerModel';
import { GameText } from '../model/gameText';

export class FarmingEventStickerBase { constructor(public index: number, public data: FarmingEventStickerModel) { } }



export const initFarmingEventStickerRepo = () => {
    return [    
        new FarmingEventStickerBase(0, <FarmingEventStickerModel>{
            "eventShop": 37,
            "name": new GameText("Rift_Guy_Sticker"),
            "description": new GameText("Increases_all_Sticker_Bonuses_by_+30%"),
            "sprite": "FarmStickerSrift"
        }),
        new FarmingEventStickerBase(1, <FarmingEventStickerModel>{
            "eventShop": 49,
            "name": new GameText("Doggie_Sticker"),
            "description": new GameText("Boosts_Sticker_odds_by_2x_daily,_resets_when_finding_one"),
            "sprite": "FarmStickerSdog"
        })    
]
}
