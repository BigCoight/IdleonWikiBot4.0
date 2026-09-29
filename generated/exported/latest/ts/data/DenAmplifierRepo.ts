import { DenAmplifierModel } from '../model/denAmplifierModel';
import { GameText } from '../model/gameText';

export class DenAmplifierBase { constructor(public index: number, public data: DenAmplifierModel) { } }



export const initDenAmplifierRepo = () => {
    return [    
        new DenAmplifierBase(0, <DenAmplifierModel>{
            "index": 0,
            "name": new GameText("BIGGER_BITE"),
            "description": new GameText("Hounds_now_have_a_base_attack_value_of_{")
        }),
        new DenAmplifierBase(1, <DenAmplifierModel>{
            "index": 1,
            "name": new GameText("ELUSIVE_INSTINCT"),
            "description": new GameText("Hounds_now_require_{_Accuracy_for_100%_hit_chance")
        }),
        new DenAmplifierBase(2, <DenAmplifierModel>{
            "index": 2,
            "name": new GameText("CANINE_RECOVERY"),
            "description": new GameText("All_hounds_now_heal_{%_HP_every_3s")
        }),
        new DenAmplifierBase(3, <DenAmplifierModel>{
            "index": 3,
            "name": new GameText("BIGGER_BOW_WOW"),
            "description": new GameText("Hounds_have_a_10%_chance_to_spawn_BIG_with_{x_HP_and_DMG")
        }),
        new DenAmplifierBase(4, <DenAmplifierModel>{
            "index": 4,
            "name": new GameText("DOGGO_EMP_EFFECT"),
            "description": new GameText("Somehow_the_hounds_now_make_your_attacks_cost_{x_more_MP")
        }),
        new DenAmplifierBase(5, <DenAmplifierModel>{
            "index": 5,
            "name": new GameText("CURSED_HOWL"),
            "description": new GameText("Hounds_have_a_5%_chance_to_be_cursed,_causing_{x_more_Fear")
        }),
        new DenAmplifierBase(6, <DenAmplifierModel>{
            "index": 6,
            "name": new GameText("DEN_DESPAIR"),
            "description": new GameText("Start_with_your_fear_meter_filled_to_{%")
        }),
        new DenAmplifierBase(7, <DenAmplifierModel>{
            "index": 7,
            "name": new GameText("FAST_AND_DEADLY"),
            "description": new GameText("Hounds_cause_fear_{_seconds_faster_than_normal")
        })    
]
}
