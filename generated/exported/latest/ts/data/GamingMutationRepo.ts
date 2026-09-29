import { GameText } from '../model/gameText';
import { GamingMutationModel } from '../model/gamingMutationModel';

export class GamingMutationBase { constructor(public index: number, public data: GamingMutationModel) { } }



export const initGamingMutationRepo = () => {
    return [    
        new GamingMutationBase(0, <GamingMutationModel>{
            "index": 0,
            "description": new GameText("Gives_3x_more_₣_when_picked,_but_gives_no_gaming_exp.|Usually,_gaming_exp_is_based_on_₣_gained"),
            "markX": 85,
            "markY": 143
        }),
        new GamingMutationBase(1, <GamingMutationModel>{
            "index": 1,
            "description": new GameText("Gives_4x_₣_per_evolution_instead_of_the_normal_|3x_₣_per_evolution_that_other_plants_get"),
            "markX": 162,
            "markY": 165
        }),
        new GamingMutationBase(2, <GamingMutationModel>{
            "index": 2,
            "description": new GameText("Gives_growth_cycles_to_surrounding_plants_within_230_pixels.|The_more_evolutions_the_cactus_has,_the_more_cycles_it_gives!"),
            "markX": 55,
            "markY": 256
        }),
        new GamingMutationBase(3, <GamingMutationModel>{
            "index": 3,
            "description": new GameText("Gives_2x_more_₣_when_picked,_and_5x_more_gaming_exp_too."),
            "markX": 244,
            "markY": 166
        }),
        new GamingMutationBase(4, <GamingMutationModel>{
            "index": 4,
            "description": new GameText("Instantly_grows_plants,_the_amount_based_on_Voraci's_Evolution.|These_plants_can_be_Sprouts,_Fungi,_Bonsai,_Cactus,_or_Blossoms."),
            "markX": 106,
            "markY": 306
        }),
        new GamingMutationBase(5, <GamingMutationModel>{
            "index": 5,
            "description": new GameText("Gives_7x_more_₣_when_picked,_and_3x_more_gaming_exp_too."),
            "markX": 196,
            "markY": 311
        }),
        new GamingMutationBase(6, <GamingMutationModel>{
            "index": 6,
            "description": new GameText("Gives_up_to_100x_more_₣_when_picked,_but_the_exact|multiplier_is_random._It_could_be_as_low_as_just_1x_₣."),
            "markX": 325,
            "markY": 210
        }),
        new GamingMutationBase(7, <GamingMutationModel>{
            "index": 7,
            "description": new GameText("Moves_everything_in_garden_ahead_in_time_when_picked.|This_includes_import_item_cooldowns_and_growing_all_plants."),
            "markX": 279,
            "markY": 328
        }),
        new GamingMutationBase(8, <GamingMutationModel>{
            "index": 8,
            "description": new GameText("Has_a_chance_of_recovering_one_of_King_Rat's_100_missing_crowns.|You_can't_get_duplicate_crowns,_just_so_you_know..."),
            "markX": 382,
            "markY": 205
        })    
]
}
