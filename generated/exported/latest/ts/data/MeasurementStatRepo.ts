import { GameText } from '../model/gameText';
import { MeasurementStatModel } from '../model/measurementStatModel';

export class MeasurementStatBase { constructor(public index: number, public data: MeasurementStatModel) { } }



export const initMeasurementStatRepo = () => {
    return [    
        new MeasurementStatBase(0, <MeasurementStatModel>{
            "index": 0,
            "name": new GameText("GLOOMIE_KILLS")
        }),
        new MeasurementStatBase(1, <MeasurementStatModel>{
            "index": 1,
            "name": new GameText("CROPS_FOUND")
        }),
        new MeasurementStatBase(2, <MeasurementStatModel>{
            "index": 2,
            "name": new GameText("ACCOUNT_LV")
        }),
        new MeasurementStatBase(3, <MeasurementStatModel>{
            "index": 3,
            "name": new GameText("TOME_SCORE")
        }),
        new MeasurementStatBase(4, <MeasurementStatModel>{
            "index": 4,
            "name": new GameText("ALL_SKILL_LV")
        }),
        new MeasurementStatBase(5, <MeasurementStatModel>{
            "index": 5,
            "name": new GameText("IDK_YET")
        }),
        new MeasurementStatBase(6, <MeasurementStatModel>{
            "index": 6,
            "name": new GameText("DEATHNOTE_PTS")
        }),
        new MeasurementStatBase(7, <MeasurementStatModel>{
            "index": 7,
            "name": new GameText("HIGHEST_DMG")
        }),
        new MeasurementStatBase(8, <MeasurementStatModel>{
            "index": 8,
            "name": new GameText("SLAB_ITEMS")
        }),
        new MeasurementStatBase(9, <MeasurementStatModel>{
            "index": 9,
            "name": new GameText("STUDIES_DONE")
        }),
        new MeasurementStatBase(10, <MeasurementStatModel>{
            "index": 10,
            "name": new GameText("GOLEM_KILLS")
        }),
        new MeasurementStatBase(11, <MeasurementStatModel>{
            "index": 11,
            "name": new GameText("7")
        }),
        new MeasurementStatBase(12, <MeasurementStatModel>{
            "index": 12,
            "name": new GameText("3")
        })    
]
}
