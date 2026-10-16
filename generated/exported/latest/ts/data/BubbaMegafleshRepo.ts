import { BubbaMegafleshModel } from '../model/bubbaMegafleshModel';
import { GameText } from '../model/gameText';

export class BubbaMegafleshBase { constructor(public index: number, public data: BubbaMegafleshModel) { } }



export const initBubbaMegafleshRepo = () => {
    return [    
        new BubbaMegafleshBase(0, <BubbaMegafleshModel>{
            "index": 0,
            "name": new GameText("GLAZED_MEGAFLESH"),
            "description": new GameText("+1%_Meat_Slices_produced_per_total_upgrade_level._@_Current_Bonus:$x")
        }),
        new BubbaMegafleshBase(1, <BubbaMegafleshModel>{
            "index": 1,
            "name": new GameText("MUTTON_MEGAFLESH"),
            "description": new GameText("Bubba's_IdleOn_Bonuses_are_all_1.20x_higher")
        }),
        new BubbaMegafleshBase(2, <BubbaMegafleshModel>{
            "index": 2,
            "name": new GameText("BACON_MEGAFLESH"),
            "description": new GameText("You_can_now_select_2_Gifts_at_the_start_of_each_run")
        }),
        new BubbaMegafleshBase(3, <BubbaMegafleshModel>{
            "index": 3,
            "name": new GameText("PORK_MEGAFLESH"),
            "description": new GameText("Bubba's_IdleOn_Bonuses_are_now_all_1.40x_higher")
        }),
        new BubbaMegafleshBase(4, <BubbaMegafleshModel>{
            "index": 4,
            "name": new GameText("SOOSHI_MEGAFLESH"),
            "description": new GameText("+1_Dice_rolled,_+5_max_sides_per_Dice,_and_worser_rolls_are_ignored")
        }),
        new BubbaMegafleshBase(5, <BubbaMegafleshModel>{
            "index": 5,
            "name": new GameText("SALMON_MEGAFLESH"),
            "description": new GameText("Double_tap_a_Charisma_Attribute_to_emulsify_it,_making_it_give_3x_bonus")
        }),
        new BubbaMegafleshBase(6, <BubbaMegafleshModel>{
            "index": 6,
            "name": new GameText("GOLDEN_MEGAFLESH"),
            "description": new GameText("Bubba's_IdleOn_Bonuses_are_now_1.60x_higher")
        }),
        new BubbaMegafleshBase(7, <BubbaMegafleshModel>{
            "index": 7,
            "name": new GameText("BEEF_MEGAFLESH"),
            "description": new GameText("Start_each_new_run_with_50_Pats_to_make_Bubba_happy!")
        }),
        new BubbaMegafleshBase(8, <BubbaMegafleshModel>{
            "index": 8,
            "name": new GameText("TENDERLOIN_MEGAFLESH"),
            "description": new GameText("You_now_have_a_75%_chance_to_get_free_meat_when_upgrading_the_Smoke_Room")
        }),
        new BubbaMegafleshBase(9, <BubbaMegafleshModel>{
            "index": 9,
            "name": new GameText("SIRLOIN_MEGAFLESH"),
            "description": new GameText("Bubba's_IdleOn_Bonuses_are_all_1.80x_higher")
        }),
        new BubbaMegafleshBase(10, <BubbaMegafleshModel>{
            "index": 10,
            "name": new GameText("AMBIGUOUS_MEGAFLESH"),
            "description": new GameText("Your_chance_to_find_Dollars,_Quarters,_and_Nickels_is_now_double")
        }),
        new BubbaMegafleshBase(11, <BubbaMegafleshModel>{
            "index": 11,
            "name": new GameText("CHROMATIC_#_MEGAFLESH"),
            "description": new GameText("Bubba's_IdleOn_Bonuses_are_all_$x_higher")
        })    
]
}
