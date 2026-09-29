import { GameText } from '../model/gameText';
import { GamingPaletteTipModel } from '../model/gamingPaletteTipModel';

export class GamingPaletteTipBase { constructor(public index: number, public data: GamingPaletteTipModel) { } }



export const initGamingPaletteTipRepo = () => {
    return [    
        new GamingPaletteTipBase(0, <GamingPaletteTipModel>{
            "index": 0,
            "text": new GameText("YOU_HAVE_NO_COLOURS_ON_YOUR_PALETTE!!!|Double_click_a_colour_to_start_growing_colourful_plants!")
        }),
        new GamingPaletteTipBase(1, <GamingPaletteTipModel>{
            "index": 1,
            "text": new GameText("Click_the_VIEW_button_in_the_top_right_to_see_Colour_Levels,|and_click_it_again_to_see_the_chance_to_level_them_up!")
        }),
        new GamingPaletteTipBase(2, <GamingPaletteTipModel>{
            "index": 2,
            "text": new GameText("You_level_up_colours_by_harvesting_plants_of_that_colour.|Doing_so_permanently_increases_their_bonus!")
        }),
        new GamingPaletteTipBase(3, <GamingPaletteTipModel>{
            "index": 3,
            "text": new GameText("All_colour_bonuses_are_permanent,_and_apply_to_all_characters,_always!|Yes,_even_when_the_colour_isn't_equipped!")
        }),
        new GamingPaletteTipBase(4, <GamingPaletteTipModel>{
            "index": 4,
            "text": new GameText("Highly_Evolved_plants_have_more_palette_luck!_More_Specifically,_starting_with_0_Evo:|1x_luck,_1.5x_luck,_2x_luck,_3x_luck,_5x_luck,_10x_luck,_25x_luck,_100x_luck!")
        }),
        new GamingPaletteTipBase(5, <GamingPaletteTipModel>{
            "index": 5,
            "text": new GameText("Plants_only_unlock_the_colours_next_to_its_own_colour_on_the_Palette_board.")
        }),
        new GamingPaletteTipBase(6, <GamingPaletteTipModel>{
            "index": 6,
            "text": new GameText("Palette_Luck_is_a_multiplier_boost_to_your_chance_of_finding_new_colours|and_your_chance_of_leveling_up_colours.")
        }),
        new GamingPaletteTipBase(7, <GamingPaletteTipModel>{
            "index": 7,
            "text": new GameText("Toggling_the_Palette_ON_and_OFF_will_auto_harvest_all|of_your_plants,_for_obvious_reasons...")
        })    
]
}
