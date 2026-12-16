import { AmplifierRowModel } from '../model/amplifierRowModel';
import { GameText } from '../model/gameText';

export class AmplifierRowBase { constructor(public index: number, public data: AmplifierRowModel) { } }



export const initAmplifier = () => {
    return [    
        new AmplifierRowBase(0, <AmplifierRowModel>{
            "index": 0,
            "name": new GameText("BIGGER_BITE"),
            "description": new GameText("Hounds_now_have_a_base_attack_value_of_{"),
            "maxLevel": 100,
            "formula": "(5000 + 800 * L) * pow(1.25, L)"
        }),
        new AmplifierRowBase(1, <AmplifierRowModel>{
            "index": 1,
            "name": new GameText("ELUSIVE_INSTINCT"),
            "description": new GameText("Hounds_now_require_{_Accuracy_for_100%_hit_chance"),
            "maxLevel": 100,
            "formula": "(6000 + 4000 * L) * pow(1.3, L)"
        }),
        new AmplifierRowBase(2, <AmplifierRowModel>{
            "index": 2,
            "name": new GameText("CANINE_RECOVERY"),
            "description": new GameText("All_hounds_now_heal_{%_HP_every_3s"),
            "maxLevel": 20,
            "formula": "5 * L"
        }),
        new AmplifierRowBase(3, <AmplifierRowModel>{
            "index": 3,
            "name": new GameText("BIGGER_BOW_WOW"),
            "description": new GameText("Hounds_have_a_10%_chance_to_spawn_BIG_with_{x_HP_and_DMG"),
            "maxLevel": 100,
            "formula": "(1 + L) * pow(1.05, L)"
        }),
        new AmplifierRowBase(4, <AmplifierRowModel>{
            "index": 4,
            "name": new GameText("DOGGO_EMP_EFFECT"),
            "description": new GameText("Somehow_the_hounds_now_make_your_attacks_cost_{x_more_MP"),
            "maxLevel": 30,
            "formula": "(1 + L) * pow(1.07, L)"
        }),
        new AmplifierRowBase(5, <AmplifierRowModel>{
            "index": 5,
            "name": new GameText("CURSED_HOWL"),
            "description": new GameText("Hounds_have_a_5%_chance_to_be_cursed,_causing_{x_more_Fear"),
            "maxLevel": 20,
            "formula": "1 + L"
        }),
        new AmplifierRowBase(6, <AmplifierRowModel>{
            "index": 6,
            "name": new GameText("DEN_DESPAIR"),
            "description": new GameText("Start_with_your_fear_meter_filled_to_{%"),
            "maxLevel": 24,
            "formula": "4 * L"
        }),
        new AmplifierRowBase(7, <AmplifierRowModel>{
            "index": 7,
            "name": new GameText("FAST_AND_DEADLY"),
            "description": new GameText("Hounds_cause_fear_{_seconds_faster_than_normal"),
            "maxLevel": 40,
            "formula": "L / 10"
        })    
]
}
