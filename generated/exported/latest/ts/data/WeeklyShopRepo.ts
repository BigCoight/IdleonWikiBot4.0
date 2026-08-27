import { WeeklyShopSectionEnum } from '../enum/weeklyShopSectionEnum';
import { WeeklyShopModel } from '../model/weeklyShopModel';

export class WeeklyShopBase { constructor(public index: number, public data: WeeklyShopModel) { } }



export const initWeeklyShopRepo = () => {
    return [    
        new WeeklyShopBase(0, <WeeklyShopModel>{
            "name": "Galaxy UI",
            "cost": 50,
            "internalName": "UImain_a",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(1, <WeeklyShopModel>{
            "name": "Hardwood UI",
            "cost": 15,
            "internalName": "UImain_b",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(2, <WeeklyShopModel>{
            "name": "Deadwood UI",
            "cost": 15,
            "internalName": "UImain_c",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(3, <WeeklyShopModel>{
            "name": "Corkboard UI",
            "cost": 25,
            "internalName": "UImain_d",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(4, <WeeklyShopModel>{
            "name": "Catacomb UI",
            "cost": 40,
            "internalName": "UImain_e",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(5, <WeeklyShopModel>{
            "name": "Rift UI",
            "cost": 35,
            "internalName": "UImain_f",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(6, <WeeklyShopModel>{
            "name": "Magma UI",
            "cost": 40,
            "internalName": "UImain_g",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(7, <WeeklyShopModel>{
            "name": "Grassy UI",
            "cost": 30,
            "internalName": "UImain_h",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(8, <WeeklyShopModel>{
            "name": "Sandburn UI",
            "cost": 25,
            "internalName": "UImain_i",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(9, <WeeklyShopModel>{
            "name": "Graveyard UI",
            "cost": 20,
            "internalName": "UImain_j",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(10, <WeeklyShopModel>{
            "name": "Goldwood UI",
            "cost": 60,
            "internalName": "UImain_k",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(11, <WeeklyShopModel>{
            "name": "Peachwood UI",
            "cost": 20,
            "internalName": "UImain_l",
            "description": "filler",
            "x1": 0,
            "section": WeeklyShopSectionEnum.UI
        }),
        new WeeklyShopBase(12, <WeeklyShopModel>{
            "name": "Pink Headband",
            "cost": 999,
            "internalName": "EquipmentHats10",
            "description": "The legendary Pink Headband",
            "x1": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(13, <WeeklyShopModel>{
            "name": "Killroy Skulls",
            "cost": 14,
            "internalName": "Quest69",
            "description": "25 Skulls for Killroy's Shop, deposited instantly for use",
            "x1": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(14, <WeeklyShopModel>{
            "name": "Trophy Starbook",
            "cost": 25,
            "internalName": "TalentBook1",
            "description": "Trophy Star Talent book with random Max LV up to Lv 100",
            "x1": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(15, <WeeklyShopModel>{
            "name": "Death Starbook",
            "cost": 25,
            "internalName": "TalentBook1",
            "description": "Death Star Talent book with random Max LV up to Lv 100",
            "x1": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(16, <WeeklyShopModel>{
            "name": "The Crow Perch",
            "cost": 125,
            "internalName": "EquipmentHats84",
            "description": "A little crow on a hat, perfect for premiumify-ing",
            "x1": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(17, <WeeklyShopModel>{
            "name": "Gold Food",
            "cost": 12,
            "internalName": "FoodG",
            "description": "100 Gold Food of the type shown to the left",
            "x1": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(18, <WeeklyShopModel>{
            "name": "Statues",
            "cost": 12,
            "internalName": "EquipmentStatues",
            "description": "1000 Statues of the type shown to the left",
            "x1": 0,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(19, <WeeklyShopModel>{
            "name": "Silver Pocketwatch",
            "cost": 2,
            "internalName": "Quest76",
            "description": "Alter your daily reset time forward or backward by 15 mins",
            "x1": 1,
            "section": WeeklyShopSectionEnum.Items
        }),
        new WeeklyShopBase(20, <WeeklyShopModel>{
            "name": "Gold Pocketwatch",
            "cost": 50,
            "internalName": "Quest77",
            "description": "Shift time forward by 24 hours, triggering daily bonuses and resets",
            "x1": 1,
            "section": WeeklyShopSectionEnum.Items
        })    
]
}
