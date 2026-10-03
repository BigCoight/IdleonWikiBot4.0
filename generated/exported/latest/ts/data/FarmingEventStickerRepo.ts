import { FarmingEventStickerModel } from '../model/farmingEventStickerModel';
import { GameText } from '../model/gameText';

export class FarmingEventStickerBase { constructor(public index: number, public data: FarmingEventStickerModel) { } }



export const initFarmingEventStickerRepo = () => {
    return [    
        new FarmingEventStickerBase(0, <FarmingEventStickerModel>{
            "eventShop": 37,
            "name": new GameText("Rift Guy Sticker"),
            "description": new GameText("Increases all Sticker Bonuses by +30%"),
            "sprite": "FarmStickerSrift"
        }),
        new FarmingEventStickerBase(1, <FarmingEventStickerModel>{
            "eventShop": 49,
            "name": new GameText("Doggie Sticker"),
            "description": new GameText("Boosts Sticker odds by 2x daily, resets when finding one"),
            "sprite": "FarmStickerSdog"
        })    
]
}
