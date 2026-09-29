import { GameText } from '../model/gameText';
import { SpelunkingElixirModel } from '../model/spelunkingElixirModel';

export class SpelunkingElixirBase { constructor(public index: number, public data: SpelunkingElixirModel) { } }



export const initSpelunkingElixirRepo = () => {
    return [    
        new SpelunkingElixirBase(0, <SpelunkingElixirModel>{
            "position": 1,
            "description": new GameText("For_the_current_player,_{%_of_all_stamina_used_is_given_right_back!_@_(Effect_wears_off_when_player_runs_out_of_Stamina)"),
            "quantity": 25
        }),
        new SpelunkingElixirBase(1, <SpelunkingElixirModel>{
            "position": 2,
            "description": new GameText("Highlights_an_area_on_the_floor._@_The_hole_to_the_next_depth_is_guaranteed_to_be_in_that_area!"),
            "quantity": 1
        }),
        new SpelunkingElixirBase(2, <SpelunkingElixirModel>{
            "position": 3,
            "description": new GameText("Gives_the_current_player_a_50%_chance_to_regenerate_@_{%_Stamina_when_they_run_out._@_(Cannot_be_used_a_2nd_time_while_the_effect_is_active)"),
            "quantity": 30
        }),
        new SpelunkingElixirBase(3, <SpelunkingElixirModel>{
            "position": 4,
            "description": new GameText("Boosts_your_amber_gain_by_+{%_per_10_stamina_used_during_the_delve_@_at_the_time_this_elixir_was_used._@_(Effect_persists_for_the_entire_Delve)"),
            "quantity": 1
        }),
        new SpelunkingElixirBase(4, <SpelunkingElixirModel>{
            "position": 5,
            "description": new GameText("Boosts_POW_to_5x_your_normal_amount._@_However,_you_now_lose_{%_POW_each_time_you_descend!_@_(Effect_persists_for_the_entire_Delve)"),
            "quantity": 20
        }),
        new SpelunkingElixirBase(5, <SpelunkingElixirModel>{
            "position": 6,
            "description": new GameText("For_the_next_2_depths,_whenever_an_object_is_destroyed_it_has_a_{%_chance_of_hitting_an_adjacent_object_with_the_power_of_your_Hammer_tool."),
            "quantity": 60
        }),
        new SpelunkingElixirBase(6, <SpelunkingElixirModel>{
            "position": 7,
            "description": new GameText("All_objects_have_a_+{%_chance_of_dropping_Double_Amber_@_instead_of_a_single_amber_chunk_@_(Effect_lasts_for_the_entire_Delve)"),
            "quantity": 25
        }),
        new SpelunkingElixirBase(7, <SpelunkingElixirModel>{
            "position": 8,
            "description": new GameText("Shadow_Strikes_are_1.5x_more_common,_@_and_have_a_+{%_higher_chance_to_trigger_a_multi_strike_@_(Effect_lasts_for_the_entire_Delve)"),
            "quantity": 30
        }),
        new SpelunkingElixirBase(8, <SpelunkingElixirModel>{
            "position": 9,
            "description": new GameText("Triggers_a_Nova_Blast._Woah..."),
            "quantity": 1
        }),
        new SpelunkingElixirBase(9, <SpelunkingElixirModel>{
            "position": 10,
            "description": new GameText("Increases_Stamina_Costs_by_2x,_reduces_POW_by_100x,_but_boosts_Grand_Discovery_chance_by_5x"),
            "quantity": 1
        }),
        new SpelunkingElixirBase(10, <SpelunkingElixirModel>{
            "position": 11,
            "description": new GameText("Increases_Stamina_Costs_by_4x,_boosts_POW_by_100x._@_Each_use_adds_a_stack_of_this_effect,_so_8x_and_200x_on_the_2nd_use._@_(Effect_persists_for_the_entire_Delve)"),
            "quantity": 1
        }),
        new SpelunkingElixirBase(11, <SpelunkingElixirModel>{
            "position": 12,
            "description": new GameText("This_elixir_doesn't_have_a_label_on_it._At_least,_that's_what_the_label_says..."),
            "quantity": 0
        })    
]
}
