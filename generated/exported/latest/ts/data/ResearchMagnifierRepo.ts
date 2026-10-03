import { GameText } from '../model/gameText';
import { ResearchMagnifierModel } from '../model/researchMagnifierModel';

export class ResearchMagnifierBase { constructor(public index: number, public data: ResearchMagnifierModel) { } }



export const initResearchMagnifierRepo = () => {
    return [    
        new ResearchMagnifierBase(0, <ResearchMagnifierModel>{
            "index": 0,
            "name": new GameText("Magnifying_Glass"),
            "description": new GameText("When_placed_on_an_observation,_this_lens_will_give_you_Research_EXP!")
        }),
        new ResearchMagnifierBase(1, <ResearchMagnifierModel>{
            "index": 1,
            "name": new GameText("Optical_Monocle"),
            "description": new GameText("When_placed_on_an_observation,_this_lens_will_give_insight_for_that_observation,_which_levels_it_up_over_time!")
        }),
        new ResearchMagnifierBase(2, <ResearchMagnifierModel>{
            "index": 2,
            "name": new GameText("Kaleidoscope"),
            "description": new GameText("When_placed_on_an_observation,_all_adjacent_lenses_will_be_{%_more_powerful!")
        })    
]
}
