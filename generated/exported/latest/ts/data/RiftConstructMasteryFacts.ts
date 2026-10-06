import { GameText } from '../model/gameText';
import { RiftConstructMasteryModel } from '../model/riftConstructMasteryModel';

export class RiftConstructMasteryBase { constructor(public index: number, public data: RiftConstructMasteryModel) { } }



export const initRiftConstructMasteryFacts = () => {
    return [    
        new RiftConstructMasteryBase(0, <RiftConstructMasteryModel>{
            "line": 0,
            "levelRequired": 250,
            "bonus": new GameText("+1%_REFINERY_SPD_PER_10_TOT_LV")
        }),
        new RiftConstructMasteryBase(1, <RiftConstructMasteryModel>{
            "line": 1,
            "levelRequired": 500,
            "bonus": new GameText("+35_MAX_LV_FOR_TRAPPER_DRONE")
        }),
        new RiftConstructMasteryBase(2, <RiftConstructMasteryModel>{
            "line": 2,
            "levelRequired": 750,
            "bonus": new GameText("+2%_DMG_PER_10_TOT_LV_OVER_750")
        }),
        new RiftConstructMasteryBase(3, <RiftConstructMasteryModel>{
            "line": 3,
            "levelRequired": 1000,
            "bonus": new GameText("+100_MAX_LV_FOR_TALENT_LIBRARY_IN_CONSTRUCTION")
        }),
        new RiftConstructMasteryBase(4, <RiftConstructMasteryModel>{
            "line": 4,
            "levelRequired": 1250,
            "bonus": new GameText("+5%_BUILD_SPD_PER_10_TOT_LV_OVER_1250")
        }),
        new RiftConstructMasteryBase(5, <RiftConstructMasteryModel>{
            "line": 5,
            "levelRequired": 1500,
            "bonus": new GameText("+100_MAX_LV_FOR_ALL_SHRINES")
        }),
        new RiftConstructMasteryBase(6, <RiftConstructMasteryModel>{
            "line": 6,
            "levelRequired": 2500,
            "bonus": new GameText("+30_MAX_LV_FOR_ALL_WIZARD_TOWERS")
        })    
]
}
