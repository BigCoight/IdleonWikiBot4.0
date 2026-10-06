import { DivinityStyleModel } from '../model/divinityStyleModel';
import { GameText } from '../model/gameText';

export class DivinityStyleBase { constructor(public index: number, public data: DivinityStyleModel) { } }



export const initDivinityStyleRepo = () => {
    return [    
        new DivinityStyleBase(0, <DivinityStyleModel>{
            "name": new GameText("Kinesis"),
            "description": new GameText("The_beginner_approach_of_flailing_your_arms_around!_@_Gives_1_Divinity_and_1_EXP_per_hour"),
            "levelRequired": 0
        }),
        new DivinityStyleBase(1, <DivinityStyleModel>{
            "name": new GameText("Chakra"),
            "description": new GameText("Keep_your_internal_wheel_rotating_at_all_times!_@_Gives_2_Divinity_and_2_EXP_per_hour"),
            "levelRequired": 5
        }),
        new DivinityStyleBase(2, <DivinityStyleModel>{
            "name": new GameText("Focus"),
            "description": new GameText("Block_out_all_unwanted_stimulus_and_information!__@_Gives_4_Divinity_and_1_EXP_per_hour"),
            "levelRequired": 10
        }),
        new DivinityStyleBase(3, <DivinityStyleModel>{
            "name": new GameText("Mantra"),
            "description": new GameText("One_for_all,_one_for_all,_one_for_all..._@_Gives_1_EXP_to_ALL_characters_per_hour"),
            "levelRequired": 15
        }),
        new DivinityStyleBase(4, <DivinityStyleModel>{
            "name": new GameText("Vitalic"),
            "description": new GameText("Open_your_heart_and_grow_as_a_player!_@_Gives_2_Divinity_and_7_EXP_per_hour"),
            "levelRequired": 25
        }),
        new DivinityStyleBase(5, <DivinityStyleModel>{
            "name": new GameText("TranQi"),
            "description": new GameText("Exude_raw_tranquility_at_all_times!_@_Gives_3_EXP_per_hour_even_when_not_meditating"),
            "levelRequired": 40
        }),
        new DivinityStyleBase(6, <DivinityStyleModel>{
            "name": new GameText("Zen"),
            "description": new GameText("Find_inner_peace_and_become_one_with_the_divine!_@_Gives_8_Divinity_and_8_EXP_per_hour"),
            "levelRequired": 60
        }),
        new DivinityStyleBase(7, <DivinityStyleModel>{
            "name": new GameText("Mindful"),
            "description": new GameText("Feel_connected_to_every_atom_of_the_universe!_@_Gives_15_Divinity_and_10_EXP_per_hour"),
            "levelRequired": 80
        })    
]
}
