import { GameText } from '../model/gameText';
import { ResearchPostyNoteModel } from '../model/researchPostyNoteModel';

export class ResearchPostyNoteBase { constructor(public index: number, public data: ResearchPostyNoteModel) { } }



export const initResearchPostyNoteRepo = () => {
    return [    
        new ResearchPostyNoteBase(0, <ResearchPostyNoteModel>{
            "index": 0,
            "description": new GameText("Adds_a_new_Magnifier_for_you_to_use!_Drag_it_around_just_like_you_do_with_your_other_magnifier!"),
            "startX": -140,
            "startY": 2,
            "angle": -10,
            "x": 20,
            "y": 34,
            "researchLevel": 10
        }),
        new ResearchPostyNoteBase(1, <ResearchPostyNoteModel>{
            "index": 1,
            "description": new GameText("Adds_a_new_shape_to_your_Research_Grid,_which_boosts_the_bonuses_of_all_squares_it_touches!"),
            "startX": 60,
            "startY": -129,
            "angle": 13,
            "x": 125,
            "y": 69,
            "researchLevel": 20
        }),
        new ResearchPostyNoteBase(2, <ResearchPostyNoteModel>{
            "index": 2,
            "description": new GameText("Adds_another_shape_to_your_Research_Grid!_Keep_in_mind,_each_grid_upgrade_can_only_be_boosted_by_one_shape_at_a_time._No_point_in_overlapping_shapes!"),
            "startX": 239,
            "startY": -127,
            "angle": 3,
            "x": 244,
            "y": 29,
            "researchLevel": 30
        }),
        new ResearchPostyNoteBase(3, <ResearchPostyNoteModel>{
            "index": 3,
            "description": new GameText("You_can_now_place_TWO_magnifiers_on_the_same_Observation!"),
            "startX": -126,
            "startY": 86,
            "angle": 5,
            "x": 46,
            "y": 158,
            "researchLevel": 40
        }),
        new ResearchPostyNoteBase(4, <ResearchPostyNoteModel>{
            "index": 4,
            "description": new GameText("Adds_another_shape_to_your_Research_Grid!"),
            "startX": -127,
            "startY": 114,
            "angle": -2,
            "x": 181,
            "y": 180,
            "researchLevel": 50
        }),
        new ResearchPostyNoteBase(5, <ResearchPostyNoteModel>{
            "index": 5,
            "description": new GameText("You_now_get_an_additional_Grid_Point_every_10_Research_Levels!"),
            "startX": 289,
            "startY": -131,
            "angle": -5,
            "x": 362,
            "y": 50,
            "researchLevel": 60
        }),
        new ResearchPostyNoteBase(6, <ResearchPostyNoteModel>{
            "index": 6,
            "description": new GameText("You_can_now_place_THREE_magnifiers_on_the_same_Observation!"),
            "startX": 265,
            "startY": -135,
            "angle": 10,
            "x": 294,
            "y": 142,
            "researchLevel": 70
        }),
        new ResearchPostyNoteBase(7, <ResearchPostyNoteModel>{
            "index": 7,
            "description": new GameText("Adds_another_shape_to_your_Research_Grid!"),
            "startX": -130,
            "startY": 190,
            "angle": -3,
            "x": 22,
            "y": 267,
            "researchLevel": 80
        }),
        new ResearchPostyNoteBase(8, <ResearchPostyNoteModel>{
            "index": 8,
            "description": new GameText("You_can_now_rotate_your_shapes!_You'll_find_the_rotation_buttons_after_selecting_a_shape."),
            "startX": 396,
            "startY": -128,
            "angle": 8,
            "x": 473,
            "y": 24,
            "researchLevel": 90
        }),
        new ResearchPostyNoteBase(9, <ResearchPostyNoteModel>{
            "index": 9,
            "description": new GameText("Adds_yet_another_Magnifier_to_your_Clipboard!_Those_Observations_wont_observe_themselves!"),
            "startX": 438,
            "startY": -128,
            "angle": 2,
            "x": 435,
            "y": 144,
            "researchLevel": 100
        }),
        new ResearchPostyNoteBase(10, <ResearchPostyNoteModel>{
            "index": 10,
            "description": new GameText("Adds_another_shape_to_your_Research_Grid!"),
            "startX": -128,
            "startY": 230,
            "angle": 3,
            "x": 136,
            "y": 271,
            "researchLevel": 110
        }),
        new ResearchPostyNoteBase(11, <ResearchPostyNoteModel>{
            "index": 11,
            "description": new GameText("You_can_now_place_TWENTY_magnif...._wait,_wait_no,_I_meant_four..._FOUR_magnifiers_on_the_same_Observation!"),
            "startX": -130,
            "startY": 240,
            "angle": -3,
            "x": 273,
            "y": 267,
            "researchLevel": 120
        }),
        new ResearchPostyNoteBase(12, <ResearchPostyNoteModel>{
            "index": 12,
            "description": new GameText("Adds_an_additional_Magnifier_to_your_Clipboard!"),
            "startX": 272,
            "startY": -132,
            "angle": 4,
            "x": 382,
            "y": 244,
            "researchLevel": 130
        }),
        new ResearchPostyNoteBase(13, <ResearchPostyNoteModel>{
            "index": 13,
            "description": new GameText("+1_Magnifier!_Bro_why_you_even_clicking_on_this_one,_you_absolutely_knew_what_this_did_from_the_picture..."),
            "startX": 426,
            "startY": -138,
            "angle": -11,
            "x": 496,
            "y": 260,
            "researchLevel": 140
        })    
]
}
