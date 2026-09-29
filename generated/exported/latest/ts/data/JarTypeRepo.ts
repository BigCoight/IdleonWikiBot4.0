import { GameText } from '../model/gameText';
import { JarTypeModel } from '../model/jarTypeModel';

export class JarTypeBase { constructor(public index: number, public data: JarTypeModel) { } }



export const initJarTypeRepo = () => {
    return [    
        new JarTypeBase(0, <JarTypeModel>{
            "index": 0,
            "description": new GameText("Contains_a_random_basic_rupie"),
            "barImage": 7
        }),
        new JarTypeBase(1, <JarTypeModel>{
            "index": 1,
            "description": new GameText("Has_a_{%_chance_to_contain_an_Opal"),
            "barImage": 3
        }),
        new JarTypeBase(2, <JarTypeModel>{
            "index": 2,
            "description": new GameText("Has_a_{%_chance_to_contain_a_new_collectible"),
            "barImage": 20
        }),
        new JarTypeBase(3, <JarTypeModel>{
            "index": 3,
            "description": new GameText("Contains_a_random_decent_rupie"),
            "barImage": 17
        }),
        new JarTypeBase(4, <JarTypeModel>{
            "index": 4,
            "description": new GameText("Has_a_{%_chance_to_enchant_a_collectible_doubling_its_bonus"),
            "barImage": 22
        }),
        new JarTypeBase(5, <JarTypeModel>{
            "index": 5,
            "description": new GameText("Contains_a_white_rupee"),
            "barImage": 11
        }),
        new JarTypeBase(6, <JarTypeModel>{
            "index": 6,
            "description": new GameText("Contains_a_random_elegant_rupie"),
            "barImage": 14
        }),
        new JarTypeBase(7, <JarTypeModel>{
            "index": 7,
            "description": new GameText("Doubles_the_amount_of_rupies_from_the_next_jar_opened"),
            "barImage": 5
        }),
        new JarTypeBase(8, <JarTypeModel>{
            "index": 8,
            "description": new GameText("Contains_a_dark_rupie"),
            "barImage": 17
        }),
        new JarTypeBase(9, <JarTypeModel>{
            "index": 9,
            "description": new GameText("Contains_the_one_and_only_master_rupie"),
            "barImage": 13
        })    
]
}
