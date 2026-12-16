import { GameText } from '../model/gameText';
import { ScalingModel } from '../model/scalingModel';
import { TomeBubbleModel } from '../model/tomeBubbleModel';

export class TomeBubbleBase { constructor(public index: number, public data: TomeBubbleModel) { } }



export const initTomeBubbleRepo = () => {
    return [    
        new TomeBubbleBase(0, <TomeBubbleModel>{
            "name": new GameText("TOME_STRENGTH"),
            "cauldron": "Power Cauldron",
            "number": 28,
            "text": new GameText("+{%_STR_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            }
        }),
        new TomeBubbleBase(1, <TomeBubbleModel>{
            "name": new GameText("TOME_AGILITY"),
            "cauldron": "Quicc Cauldron",
            "number": 29,
            "text": new GameText("+{%_AGI_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            }
        }),
        new TomeBubbleBase(2, <TomeBubbleModel>{
            "name": new GameText("TOME_WISDOM"),
            "cauldron": "High-IQ Cauldron",
            "number": 29,
            "text": new GameText("+{%_WIS_for_every_2000_Tome_Completion_Points_over_5000._So_you'd_get_one_stack_of_this_at_7000_pts,_two_at_9000,_etc"),
            "scaling": {
                "func": "decay",
                "x1": 2.5,
                "x2": 60
            }
        }),
        new TomeBubbleBase(3, <TomeBubbleModel>{
            "name": new GameText("CROP_CHAPTER"),
            "cauldron": "Power Cauldron",
            "number": 30,
            "text": new GameText("+{%_Crop_Evolution_chance_for_every_2000_Tome_Completion_Points_above_5000."),
            "scaling": {
                "func": "decay",
                "x1": 12,
                "x2": 50
            }
        }),
        new TomeBubbleBase(4, <TomeBubbleModel>{
            "name": new GameText("STEALTH_CHAPTER"),
            "cauldron": "Quicc Cauldron",
            "number": 30,
            "text": new GameText("+{%_Stealth_(the_stat_that_lowers_detection_rate_in_Sneaking)_for_every_2000_Tome_Completion_Points_above_5000."),
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            }
        }),
        new TomeBubbleBase(5, <TomeBubbleModel>{
            "name": new GameText("ESSENCE_CHAPTER"),
            "cauldron": "High-IQ Cauldron",
            "number": 30,
            "text": new GameText("+{%_All_Essence_Gain_for_every_2000_Tome_Completion_Points_above_5000."),
            "scaling": {
                "func": "decay",
                "x1": 15,
                "x2": 50
            }
        })    
]
}
