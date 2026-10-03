import { GameText } from '../model/gameText';
import { HoleRulesModel } from '../model/holeRulesModel';

export class HoleRulesBase { constructor(public index: number, public data: HoleRulesModel) { } }



export const initHoleRulesRepo = () => {
    return [    
        new HoleRulesBase(0, <HoleRulesModel>{
            "villagerDescriptions": [
                new GameText("Explorer_@___@_Each_LV_of_this_villager_unlocks_a_new_cavern!_@___@_Invest_opals_to_increase_their_XP/hr_using_that_blue_button!"),
                new GameText("Engineer_@___@_Each_LV_unlocks_3_new_schematics_to_create!_@_Every_5_LVs_unlocks_an_additional_schematic!__@___"),
                new GameText("Conjuror_@___@_Each_LV_gives_+1_Majik_Point_to_put_into_permanent_bonuses!"),
                new GameText("Measurer_@___@_Each_LV_gives_a_new_bonus_to_upgrade!_The_multi_goes_up_as_you_increase_its_IdleOn_stat,_shown_in_parenthesis!__@___"),
                new GameText("Librarian_@___@_Send_them_to_study_specific_caverns_to_discover_powerful_bonuses!_Each_LV_boosts_his_study_rate_by_+5%___"),
                new GameText("Elder"),
                new GameText("???"),
                new GameText("???")
            ],
            "cavernTitles": [
                new GameText("THE_MOTHERLODE"),
                new GameText("THE_UNDYING_HIVE"),
                new GameText("THE_EVERTREE"),
                new GameText("THE_BOTTOMLESS_TRENCH"),
                new GameText("MONUMENT_OF_BRAVERY"),
                new GameText("MONUMENT_OF_JUSTICE"),
                new GameText("MONUMENT_OF_WISDOM"),
                new GameText("MONUMENT_OF_COMPASSION"),
                new GameText("A"),
                new GameText("A"),
                new GameText("A"),
                new GameText("A"),
                new GameText("A")
            ],
            "motherlodeEfficiencies": [
                new GameText("Mining_Efficency_needed:"),
                new GameText("Catching_Efficency_needed:"),
                new GameText("Choppin'_Efficency_needed:"),
                new GameText("Fishing_Efficency_needed:")
            ],
            "motherlodeDrops": [
                "Motherlode",
                "Bug14",
                "MotherlodeTREE",
                "MotherlodeFISH"
            ],
            "motherlodeLayers": [
                new GameText("LAYER_"),
                new GameText("HIVE_"),
                new GameText("TRUNK_"),
                new GameText("DEPTH_")
            ]
        })    
]
}
