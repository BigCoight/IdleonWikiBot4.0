import { GameText } from '../model/gameText';
import { MasterClassTaskModel } from '../model/masterClassTaskModel';

export class MasterClassTaskBase { constructor(public index: number, public data: MasterClassTaskModel) { } }



export const initMasterClassTaskFacts = () => {
    return [    
        new MasterClassTaskBase(0, <MasterClassTaskModel>{
            "classId": 10,
            "line": new GameText("BOUT_TIME_YOU_LISTEN_TO_ME!_WE_MUST_CRUSH_OUR_ENEMIES,_AND_DEFEAT_25_DIFFERENT_MONSTER_TYPES!_LETS_GET_IT!!!")
        }),
        new MasterClassTaskBase(1, <MasterClassTaskModel>{
            "classId": 25,
            "line": new GameText("Ah,_I_finally_caught_your_attention._We_must_hunt_down_the_legendary_spirit_reindeer,_without_teleporting._To_start,_lets_run_back_to_Town...")
        }),
        new MasterClassTaskBase(2, <MasterClassTaskModel>{
            "classId": 36,
            "line": new GameText("Greetings,_I_see_my_communications_are_finally_seeping_in._We_must_eradicate_the_infestation_of_Tremor_Wurms_in_World_5._See_you_there.")
        }),
        new MasterClassTaskBase(3, <MasterClassTaskModel>{
            "classId": 12,
            "line": new GameText("Salutations._Thine_king_has_deemed_us_worthy_of_promotion_of_the_highest_order,_if_we_pass_one_final_test!_Go_to_the_Valley_of_the_Bean_in_World_1,_post_haste!")
        }),
        new MasterClassTaskBase(4, <MasterClassTaskModel>{
            "classId": undefined,
            "line": new GameText("..._..._..._@_Only_Blood_Berserkers,_Beast_Masters,_Bubonic_Conjurors,_and_Divine_Knights_have_a_Master_Class._Our_class_doesn't_have_one_yet!")
        })    
]
}
