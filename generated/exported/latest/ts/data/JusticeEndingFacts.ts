import { GameText } from '../model/gameText';
import { JusticeEndingModel } from '../model/justiceEndingModel';

export class JusticeEndingBase { constructor(public index: number, public data: JusticeEndingModel) { } }



export const initJusticeEndingFacts = () => {
    return [    
        new JusticeEndingBase(0, <JusticeEndingModel>{
            "kind": "none",
            "text": new GameText("So_uh..._I_guess_I_should've_saved_at_least_SOMETHING_for_retirement_eh?_Maybe_next_time...")
        }),
        new JusticeEndingBase(1, <JusticeEndingModel>{
            "kind": "chests",
            "text": new GameText("Well_that_was_stressful!_It_wasn't_an_easy_life_I_had,_but_it_was_the_one_I_chose..._so_at_least_I_can_rest_easy_knowing_it_was_MY_life!")
        })    
]
}
