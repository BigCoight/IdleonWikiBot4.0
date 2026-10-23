import { BellActionModel } from '../model/bellActionModel';

export class BellActionBase { constructor(public index: number, public data: BellActionModel) { } }



export const initBellActionRepo = () => {
    return [    
        new BellActionBase(0, <BellActionModel>{
            "index": 0,
            "name": "Ringing_the_Bell",
            "description": "Ring_the_bell_to_get_+1_LV_of_a_random_bonus!"
        }),
        new BellActionBase(1, <BellActionModel>{
            "index": 1,
            "name": "Pinging_the_Bell",
            "description": "Ping_the_bell_to_find_an_opal_instantly!"
        }),
        new BellActionBase(2, <BellActionModel>{
            "index": 2,
            "name": "Cleaning_the_Bell",
            "description": "Clean_the_bell_for_a_%_chance_to_unlock_a_new_improvement_method!"
        }),
        new BellActionBase(3, <BellActionModel>{
            "index": 3,
            "name": "Renewing_the_Bell",
            "description": "Renew_the_bell_to_reset_all_bonuses..._but_you_keep_improvement_methods_&_opals!"
        })    
]
}
