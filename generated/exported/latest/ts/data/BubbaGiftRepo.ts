import { BubbaGiftModel } from '../model/bubbaGiftModel';
import { GameText } from '../model/gameText';

export class BubbaGiftBase { constructor(public index: number, public data: BubbaGiftModel) { } }



export const initBubbaGiftRepo = () => {
    return [    
        new BubbaGiftBase(0, <BubbaGiftModel>{
            "index": 0,
            "name": new GameText("Beeg_Slice"),
            "description": new GameText("}x_extra_Meat_Slice_production_@_貴貯_@_Generates_20_minutes_of_Meat_Slices_when_triggered."),
            "bonus": 100
        }),
        new BubbaGiftBase(1, <BubbaGiftModel>{
            "index": 1,
            "name": new GameText("Beach_Ball"),
            "description": new GameText("+{%_extra_happiness_for_Bubba_from_all_sources_@_貴貯_@_Gives_+200_happiness_instantly_when_triggered"),
            "bonus": 50
        }),
        new BubbaGiftBase(2, <BubbaGiftModel>{
            "index": 2,
            "name": new GameText("Numbahs"),
            "description": new GameText("}x_faster_Charisma_attribute_level_up_rate_@_貴貯_@_Instantly_gives_your_selected_attribute_+1_LV_when_triggered"),
            "bonus": 150
        }),
        new BubbaGiftBase(3, <BubbaGiftModel>{
            "index": 3,
            "name": new GameText("Red_Die"),
            "description": new GameText("+{%_Dice_Luck,_making_low_rolls_more_rare_and_high_rolls_less_rare_@_貴貯_@_Rolls_the_dice_when_triggered"),
            "bonus": 50
        }),
        new BubbaGiftBase(4, <BubbaGiftModel>{
            "index": 4,
            "name": new GameText("Slabcakes"),
            "description": new GameText("{%_chance_for_10x_smoked_meat_@_貴貯_@_Smokes_you_up_a_new_smoked_meat_when_triggered"),
            "bonus": 15
        }),
        new BubbaGiftBase(5, <BubbaGiftModel>{
            "index": 5,
            "name": new GameText("Surprise_Box"),
            "description": new GameText("+{%_chance_for_+1_LV_when_upgrading_which_doesn't_affect_cost_@_貴貯_@_Gives_a_random_upgrade_+2_LV_when_triggered"),
            "bonus": 10
        })    
]
}
