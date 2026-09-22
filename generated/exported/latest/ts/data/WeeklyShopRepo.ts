import { WeeklyShopSectionEnum } from '../enum/weeklyShopSectionEnum';
import { GameText } from '../model/gameText';
import { WeeklyShopModel } from '../model/weeklyShopModel';

export class WeeklyShopBase { constructor(public index: number, public data: WeeklyShopModel) { } }



export const initWeeklyShopRepo = () => {
    return [    
        new WeeklyShopBase(0, <WeeklyShopModel>{
            "name": new GameText("Galaxy_UI"),
            "cost": 50,
            "internalName": "UImain_a",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(1, <WeeklyShopModel>{
            "name": new GameText("Hardwood_UI"),
            "cost": 15,
            "internalName": "UImain_b",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(2, <WeeklyShopModel>{
            "name": new GameText("Deadwood_UI"),
            "cost": 15,
            "internalName": "UImain_c",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(3, <WeeklyShopModel>{
            "name": new GameText("Corkboard_UI"),
            "cost": 25,
            "internalName": "UImain_d",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(4, <WeeklyShopModel>{
            "name": new GameText("Catacomb_UI"),
            "cost": 40,
            "internalName": "UImain_e",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(5, <WeeklyShopModel>{
            "name": new GameText("Rift_UI"),
            "cost": 35,
            "internalName": "UImain_f",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(6, <WeeklyShopModel>{
            "name": new GameText("Magma_UI"),
            "cost": 40,
            "internalName": "UImain_g",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(7, <WeeklyShopModel>{
            "name": new GameText("Grassy_UI"),
            "cost": 30,
            "internalName": "UImain_h",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(8, <WeeklyShopModel>{
            "name": new GameText("Sandburn_UI"),
            "cost": 25,
            "internalName": "UImain_i",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(9, <WeeklyShopModel>{
            "name": new GameText("Graveyard_UI"),
            "cost": 20,
            "internalName": "UImain_j",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(10, <WeeklyShopModel>{
            "name": new GameText("Goldwood_UI"),
            "cost": 60,
            "internalName": "UImain_k",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(11, <WeeklyShopModel>{
            "name": new GameText("Peachwood_UI"),
            "cost": 20,
            "internalName": "UImain_l",
            "description": new GameText("filler"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(12, <WeeklyShopModel>{
            "name": new GameText("Pink_Headband"),
            "cost": 999,
            "internalName": "EquipmentHats10",
            "description": new GameText("The_legendary_Pink_Headband"),
            "grantsNamedItem": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(13, <WeeklyShopModel>{
            "name": new GameText("Killroy_Skulls"),
            "cost": 14,
            "internalName": "Quest69",
            "description": new GameText("25_Skulls_for_Killroy's_Shop,_deposited_instantly_for_use"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(14, <WeeklyShopModel>{
            "name": new GameText("Trophy_Starbook"),
            "cost": 25,
            "internalName": "TalentBook1",
            "description": new GameText("Trophy_Star_Talent_book_with_random_Max_LV_up_to_Lv_100"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(15, <WeeklyShopModel>{
            "name": new GameText("Death_Starbook"),
            "cost": 25,
            "internalName": "TalentBook1",
            "description": new GameText("Death_Star_Talent_book_with_random_Max_LV_up_to_Lv_100"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(16, <WeeklyShopModel>{
            "name": new GameText("The_Crow_Perch"),
            "cost": 125,
            "internalName": "EquipmentHats84",
            "description": new GameText("A_little_crow_on_a_hat,_perfect_for_premiumify-ing"),
            "grantsNamedItem": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(17, <WeeklyShopModel>{
            "name": new GameText("Gold_Food"),
            "cost": 12,
            "internalName": "FoodG",
            "description": new GameText("100_Gold_Food_of_the_type_shown_to_the_left"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(18, <WeeklyShopModel>{
            "name": new GameText("Statues"),
            "cost": 12,
            "internalName": "EquipmentStatues",
            "description": new GameText("1000_Statues_of_the_type_shown_to_the_left"),
            "grantsNamedItem": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(19, <WeeklyShopModel>{
            "name": new GameText("Silver_Pocketwatch"),
            "cost": 2,
            "internalName": "Quest76",
            "description": new GameText("Alter_your_daily_reset_time_forward_or_backward_by_15_mins"),
            "grantsNamedItem": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(20, <WeeklyShopModel>{
            "name": new GameText("Gold_Pocketwatch"),
            "cost": 50,
            "internalName": "Quest77",
            "description": new GameText("Shift_time_forward_by_24_hours,_triggering_daily_bonuses_and_resets"),
            "grantsNamedItem": 1,
            "section": WeeklyShopSectionEnum.Items
        })    
]
}
