import { CampEntryModel } from '../model/campEntryModel';
import { GameText } from '../model/gameText';

export class CampEntryBase { constructor(public index: number, public data: CampEntryModel) { } }



export const initVillagerRepo = () => {
    return [    
        new CampEntryBase(0, <CampEntryModel>{
            "index": 0,
            "text": new GameText("Explorer_@___@_Each_LV_of_this_villager_unlocks_a_new_cavern!_@___@_Invest_opals_to_increase_their_XP/hr_using_that_blue_button!")
        }),
        new CampEntryBase(1, <CampEntryModel>{
            "index": 1,
            "text": new GameText("Engineer_@___@_Each_LV_unlocks_3_new_schematics_to_create!_@_Every_5_LVs_unlocks_an_additional_schematic!__@___")
        }),
        new CampEntryBase(2, <CampEntryModel>{
            "index": 2,
            "text": new GameText("Conjuror_@___@_Each_LV_gives_+1_Majik_Point_to_put_into_permanent_bonuses!")
        }),
        new CampEntryBase(3, <CampEntryModel>{
            "index": 3,
            "text": new GameText("Measurer_@___@_Each_LV_gives_a_new_bonus_to_upgrade!_The_multi_goes_up_as_you_increase_its_IdleOn_stat,_shown_in_parenthesis!__@___")
        }),
        new CampEntryBase(4, <CampEntryModel>{
            "index": 4,
            "text": new GameText("Librarian_@___@_Send_them_to_study_specific_caverns_to_discover_powerful_bonuses!_Each_LV_boosts_his_study_rate_by_+5%___")
        }),
        new CampEntryBase(5, <CampEntryModel>{
            "index": 5,
            "text": new GameText("Elder")
        }),
        new CampEntryBase(6, <CampEntryModel>{
            "index": 6,
            "text": new GameText("???")
        }),
        new CampEntryBase(7, <CampEntryModel>{
            "index": 7,
            "text": new GameText("???")
        })    
]
}
