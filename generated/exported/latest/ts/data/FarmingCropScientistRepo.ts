import { FarmingCropScientistModel } from '../model/farmingCropScientistModel';
import { GameText } from '../model/gameText';

export class FarmingCropScientistBase { constructor(public index: number, public data: FarmingCropScientistModel) { } }



export const initFarmingCropScientistRepo = () => {
    return [    
        new FarmingCropScientistBase(0, <FarmingCropScientistModel>{
            "index": 0,
            "description": new GameText("+{%_DMG")
        }),
        new FarmingCropScientistBase(1, <FarmingCropScientistModel>{
            "index": 1,
            "description": new GameText("}x_Gaming_Evo")
        }),
        new FarmingCropScientistBase(2, <FarmingCropScientistModel>{
            "index": 2,
            "description": new GameText("+{%_Jade")
        }),
        new FarmingCropScientistBase(3, <FarmingCropScientistModel>{
            "index": 3,
            "description": new GameText("}x_Meal_Spd")
        }),
        new FarmingCropScientistBase(4, <FarmingCropScientistModel>{
            "index": 4,
            "description": new GameText("+{%_Cash")
        }),
        new FarmingCropScientistBase(5, <FarmingCropScientistModel>{
            "index": 5,
            "description": new GameText("+{%_Mobs")
        }),
        new FarmingCropScientistBase(6, <FarmingCropScientistModel>{
            "index": 6,
            "description": new GameText("+{_Critters")
        }),
        new FarmingCropScientistBase(7, <FarmingCropScientistModel>{
            "index": 7,
            "description": new GameText("+{%_DR")
        }),
        new FarmingCropScientistBase(8, <FarmingCropScientistModel>{
            "index": 8,
            "description": new GameText("+{%_Spelunky")
        }),
        new FarmingCropScientistBase(9, <FarmingCropScientistModel>{
            "index": 9,
            "description": new GameText("+{%_Research_XP")
        })    
]
}
