import { GameText } from '../model/gameText';
import { HarpStringModel } from '../model/harpStringModel';

export class HarpStringBase { constructor(public index: number, public data: HarpStringModel) { } }



export const initHarpStringRepo = () => {
    return [    
        new HarpStringBase(0, <HarpStringModel>{
            "index": 0,
            "strumEffect": new GameText("Creates_{_of_the_note_you're_tuned_to!"),
            "levelBonus": new GameText("+}%_Harp_Note_Gain"),
            "levelBonusPerLevel": 10
        }),
        new HarpStringBase(1, <HarpStringModel>{
            "index": 1,
            "strumEffect": new GameText("Has_a_{%_chance_of_finding_an_opal!"),
            "levelBonus": new GameText("|x_Harp_Note_Gain"),
            "levelBonusPerLevel": 6
        }),
        new HarpStringBase(2, <HarpStringModel>{
            "index": 2,
            "strumEffect": new GameText("Doesn't_do_anything..._but_its_LV_bonus_is_freakin'_epic!"),
            "levelBonus": new GameText("|x_Harp_Power/hr"),
            "levelBonusPerLevel": 5
        }),
        new HarpStringBase(3, <HarpStringModel>{
            "index": 3,
            "strumEffect": new GameText("Creates_{_of_the_tune,_and_notes_next_to_the_tune!"),
            "levelBonus": new GameText("+}%_Harp_Note_Gain"),
            "levelBonusPerLevel": 13
        }),
        new HarpStringBase(4, <HarpStringModel>{
            "index": 4,
            "strumEffect": new GameText("Gives_{_EXP_to_all_string_types!"),
            "levelBonus": new GameText("+}%_String_EXP_Gain!"),
            "levelBonusPerLevel": 20
        }),
        new HarpStringBase(5, <HarpStringModel>{
            "index": 5,
            "strumEffect": new GameText("Creates_{_of_every_note_you_know!"),
            "levelBonus": new GameText("+}%_Harp_Note_Gain"),
            "levelBonusPerLevel": 18
        }),
        new HarpStringBase(6, <HarpStringModel>{
            "index": 6,
            "strumEffect": new GameText("AijowfWE_wjioaef,_jopfweaj_waf_gtojigr_joifs!"),
            "levelBonus": new GameText("+}%_omefw_jiowef"),
            "levelBonusPerLevel": 0
        })    
]
}
