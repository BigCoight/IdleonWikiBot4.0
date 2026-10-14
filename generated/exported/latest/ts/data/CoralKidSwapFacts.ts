import { CoralKidSwapModel } from '../model/coralKidSwapModel';

export class CoralKidSwapBase { constructor(public index: number, public data: CoralKidSwapModel) { } }



export const initCoralKidSwapFacts = () => {
    return [    
        new CoralKidSwapBase(0, <CoralKidSwapModel>{
            "upgrade": 0,
            "companion": 0,
            "phrase": "linking_the_divinity_of_your_choice_to_ALL_players!",
            "replacement": "unlocking_Ballthezar_who_increases_Gold_Ball_gain_by_50%!"
        })    
]
}
