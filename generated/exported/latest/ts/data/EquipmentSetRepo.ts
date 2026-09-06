import { EquipmentSetModel } from '../model/equipmentSetModel';
import { GameText } from '../model/gameText';

export class EquipmentSetBase { constructor(public index: number, public data: EquipmentSetModel) { } }



export const initEquipmentSetRepo = () => {
    return [    
        new EquipmentSetBase(0, <EquipmentSetModel>{
            "name": "COPPER_SET",
            "displayOrder": 0,
            "armour": [
                "EquipmentHats17",
                "EquipmentShirts11",
                "EquipmentPants2"
            ],
            "tools": [
                "EquipmentTools2",
                "EquipmentToolsHatchet3",
                "FishingRod2",
                "CatchingNet2",
                "TrapBoxSet2",
                "WorshipSkull2"
            ],
            "weapons": [],
            "toolsRequired": 1,
            "weaponsRequired": 0,
            "bonusValue": 60,
            "description": new GameText("+{%_Mining_and|Chopping_Efficiency"),
            "descriptionWide": new GameText("+{%_Mining_and_Chopping|Efficiency")
        }),
        new EquipmentSetBase(1, <EquipmentSetModel>{
            "name": "IRON_SET",
            "displayOrder": 1,
            "armour": [
                "EquipmentHats18",
                "EquipmentShirts12",
                "EquipmentPants3"
            ],
            "tools": [
                "EquipmentTools3",
                "EquipmentToolsHatchet1",
                "FishingRod3",
                "CatchingNet3",
                "WorshipSkull2"
            ],
            "weapons": [],
            "toolsRequired": 1,
            "weaponsRequired": 0,
            "bonusValue": 25,
            "description": new GameText("+{%_Class_EXP_Gain"),
            "descriptionWide": new GameText("+{%_Class_EXP_Gain")
        }),
        new EquipmentSetBase(2, <EquipmentSetModel>{
            "name": "AMAROK_SET",
            "displayOrder": 2,
            "armour": [
                "EquipmentHats22",
                "EquipmentShirts18",
                "EquipmentPants17",
                "EquipmentShoes20"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 40,
            "description": new GameText("+{%_Accuracy_and|Defence"),
            "descriptionWide": new GameText("+{%_Accuracy_and_Defence")
        }),
        new EquipmentSetBase(3, <EquipmentSetModel>{
            "name": "GOLD_SET",
            "displayOrder": 3,
            "armour": [
                "EquipmentHats28",
                "EquipmentShirts13",
                "EquipmentPants4",
                "EquipmentShoes3"
            ],
            "tools": [
                "EquipmentTools5",
                "EquipmentToolsHatchet2",
                "FishingRod4",
                "CatchingNet4",
                "WorshipSkull2"
            ],
            "weapons": [
                "EquipmentPunching3",
                "TestObj3",
                "EquipmentBows5",
                "EquipmentWands5"
            ],
            "toolsRequired": 1,
            "weaponsRequired": 1,
            "bonusValue": 50,
            "description": new GameText("}x_Coins_Dropped|by_Monsters"),
            "descriptionWide": new GameText("}x_Coins_Dropped_by_Monsters")
        }),
        new EquipmentSetBase(4, <EquipmentSetModel>{
            "name": "PLATINUM_SET",
            "displayOrder": 4,
            "armour": [
                "EquipmentHats19",
                "EquipmentShirts14",
                "EquipmentPants5",
                "EquipmentShoes4"
            ],
            "tools": [
                "EquipmentTools6",
                "EquipmentToolsHatchet4",
                "FishingRod5",
                "CatchingNet5",
                "TrapBoxSet3",
                "WorshipSkull3"
            ],
            "weapons": [
                "EquipmentSword1",
                "EquipmentBows6",
                "EquipmentWands6"
            ],
            "toolsRequired": 1,
            "weaponsRequired": 1,
            "bonusValue": 60,
            "description": new GameText("+{%_Fishing_and|Catching_Efficiency"),
            "descriptionWide": new GameText("+{%_Fishing_and_Catching|Efficiency")
        }),
        new EquipmentSetBase(5, <EquipmentSetModel>{
            "name": "EFAUNT_SET",
            "displayOrder": 5,
            "armour": [
                "EquipmentHats52",
                "EquipmentShirts26",
                "EquipmentPants20",
                "EquipmentShoes21"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 25,
            "description": new GameText("+{%_Drop_Rate"),
            "descriptionWide": new GameText("+{%_Drop_Rate")
        }),
        new EquipmentSetBase(6, <EquipmentSetModel>{
            "name": "DEMENTIA_SET",
            "displayOrder": 6,
            "armour": [
                "EquipmentHats53",
                "EquipmentShirts15",
                "EquipmentPants6",
                "EquipmentShoes5"
            ],
            "tools": [
                "EquipmentTools7",
                "EquipmentToolsHatchet5",
                "FishingRod6",
                "CatchingNet6",
                "TrapBoxSet4",
                "WorshipSkull4"
            ],
            "weapons": [
                "EquipmentPunching4",
                "EquipmentSword2",
                "EquipmentBows7",
                "EquipmentWands3"
            ],
            "toolsRequired": 2,
            "weaponsRequired": 1,
            "bonusValue": 50,
            "description": new GameText("+{%_Critters_and|Souls_gained"),
            "descriptionWide": new GameText("+{%_Critters_and_Souls_gained")
        }),
        new EquipmentSetBase(7, <EquipmentSetModel>{
            "name": "VOID_SET",
            "displayOrder": 7,
            "armour": [
                "EquipmentHats54",
                "EquipmentShirts27",
                "EquipmentPants21",
                "EquipmentShoes22"
            ],
            "tools": [
                "EquipmentTools11",
                "EquipmentToolsHatchet7",
                "FishingRod7",
                "CatchingNet7",
                "TrapBoxSet5",
                "WorshipSkull5"
            ],
            "weapons": [
                "EquipmentPunching5",
                "EquipmentSword3",
                "EquipmentBows8",
                "EquipmentWands7"
            ],
            "toolsRequired": 2,
            "weaponsRequired": 1,
            "bonusValue": 10,
            "description": new GameText("+{%_AFK_Gains"),
            "descriptionWide": new GameText("+{%_AFK_Gains")
        }),
        new EquipmentSetBase(8, <EquipmentSetModel>{
            "name": "CHIZOAR_SET",
            "displayOrder": 8,
            "armour": [
                "EquipmentHats68",
                "EquipmentShirts6",
                "EquipmentPants9",
                "EquipmentShoes23"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 40,
            "description": new GameText("+{%_All_Skill_EXP|Gain"),
            "descriptionWide": new GameText("+{%_All_Skill_EXP_Gain")
        }),
        new EquipmentSetBase(9, <EquipmentSetModel>{
            "name": "LUSTRE_SET",
            "displayOrder": 9,
            "armour": [
                "EquipmentHats70",
                "EquipmentShirts32",
                "EquipmentPants24",
                "EquipmentShoes24"
            ],
            "tools": [
                "EquipmentTools8",
                "EquipmentToolsHatchet6",
                "FishingRod8",
                "CatchingNet8",
                "TrapBoxSet6",
                "WorshipSkull6"
            ],
            "weapons": [
                "EquipmentPunching6",
                "EquipmentSword4",
                "EquipmentBows9",
                "EquipmentWands8"
            ],
            "toolsRequired": 2,
            "weaponsRequired": 1,
            "bonusValue": 75,
            "description": new GameText("+{%_Total_Damage"),
            "descriptionWide": new GameText("+{%_Total_Damage")
        }),
        new EquipmentSetBase(10, <EquipmentSetModel>{
            "name": "DIABOLICAL_SET",
            "displayOrder": 10,
            "armour": [
                "EquipmentHats71",
                "EquipmentShirts33",
                "EquipmentPants25",
                "EquipmentShoes25"
            ],
            "tools": [
                "EquipmentTools12",
                "EquipmentToolsHatchet8",
                "FishingRod9",
                "CatchingNet9",
                "TrapBoxSet7",
                "WorshipSkull7"
            ],
            "weapons": [
                "EquipmentPunching7",
                "EquipmentSword5",
                "EquipmentBows10",
                "EquipmentWands9"
            ],
            "toolsRequired": 2,
            "weaponsRequired": 1,
            "bonusValue": 20,
            "description": new GameText("+{%_Faster_Monster|Respawning"),
            "descriptionWide": new GameText("+{%_Faster_Monster_Respawning")
        }),
        new EquipmentSetBase(11, <EquipmentSetModel>{
            "name": "TROLL_SET",
            "displayOrder": 11,
            "armour": [
                "EquipmentHats74",
                "EquipmentShirts34",
                "EquipmentPants8",
                "EquipmentShoes34"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 25,
            "description": new GameText("}x_Higher_Bonuses|from_Tome"),
            "descriptionWide": new GameText("}x_Higher_Bonuses_from_Tome")
        }),
        new EquipmentSetBase(12, <EquipmentSetModel>{
            "name": "MAGMA_SET",
            "displayOrder": 13,
            "armour": [
                "EquipmentHats77",
                "EquipmentShirts35",
                "EquipmentPants26",
                "EquipmentShoes35"
            ],
            "tools": [
                "EquipmentTools9",
                "EquipmentToolsHatchet9",
                "FishingRod10",
                "CatchingNet10",
                "TrapBoxSet8",
                "WorshipSkull9"
            ],
            "weapons": [
                "EquipmentPunching8",
                "EquipmentSword6",
                "EquipmentBows11",
                "EquipmentWands10"
            ],
            "toolsRequired": 3,
            "weaponsRequired": 1,
            "bonusValue": 100,
            "description": new GameText("+{%_Lab_and|Divinity_EXP_Gain"),
            "descriptionWide": new GameText("+{%_Lab_and_Divinity_EXP_Gain")
        }),
        new EquipmentSetBase(13, <EquipmentSetModel>{
            "name": "KATTLEKRUK_SET",
            "displayOrder": 14,
            "armour": [
                "EquipmentHats83",
                "EquipmentShirts36",
                "EquipmentPants27",
                "EquipmentShoes36",
                "EquipmentCape13"
            ],
            "tools": [],
            "weapons": [
                "EquipmentPunching9",
                "EquipmentSword7",
                "EquipmentBows12",
                "EquipmentWands11"
            ],
            "toolsRequired": 0,
            "weaponsRequired": 1,
            "bonusValue": 5,
            "description": new GameText("+{_LV_for_all_Talents"),
            "descriptionWide": new GameText("+{_LV_for_all_Talents")
        }),
        new EquipmentSetBase(14, <EquipmentSetModel>{
            "name": "MARBIGLASS_SET",
            "displayOrder": 15,
            "armour": [
                "EquipmentHats105",
                "EquipmentShirts37",
                "EquipmentPants29",
                "EquipmentShoes37"
            ],
            "tools": [
                "EquipmentTools14",
                "EquipmentToolsHatchet12",
                "FishingRod11",
                "CatchingNet11",
                "TrapBoxSet9",
                "WorshipSkull10"
            ],
            "weapons": [
                "EquipmentPunching10",
                "EquipmentSword8",
                "EquipmentBows13",
                "EquipmentWands12"
            ],
            "toolsRequired": 4,
            "weaponsRequired": 1,
            "bonusValue": 10,
            "description": new GameText("+{%_All_Stat"),
            "descriptionWide": new GameText("+{%_All_Stat")
        }),
        new EquipmentSetBase(15, <EquipmentSetModel>{
            "name": "GODSHARD_SET",
            "displayOrder": 16,
            "armour": [
                "EquipmentHats106",
                "EquipmentShirts38",
                "EquipmentPants30",
                "EquipmentShoes38"
            ],
            "tools": [
                "EquipmentTools15",
                "EquipmentToolsHatchet10",
                "FishingRod12",
                "CatchingNet12",
                "TrapBoxSet10",
                "WorshipSkull11"
            ],
            "weapons": [
                "EquipmentPunching11",
                "EquipmentSword9",
                "EquipmentBows14",
                "EquipmentWands13"
            ],
            "toolsRequired": 6,
            "weaponsRequired": 1,
            "bonusValue": 15,
            "description": new GameText("}x_Higher_Winners|Bonuses_from_Summoning"),
            "descriptionWide": new GameText("}x_Higher_Winners_Bonuses_from|Summoning")
        }),
        new EquipmentSetBase(16, <EquipmentSetModel>{
            "name": "EMPEROR_SET",
            "displayOrder": 17,
            "armour": [
                "EquipmentHats119",
                "EquipmentShirts39",
                "EquipmentPants31",
                "EquipmentShoes40",
                "EquipmentRings36",
                "EquipmentPendant35",
                "EquipmentCape17"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 20,
            "description": new GameText("Ribbons_and_Exalted|Stamps_give_}x_more_multi"),
            "descriptionWide": new GameText("Ribbons_and_Exalted_Stamps|give_}x_more_multi")
        }),
        new EquipmentSetBase(17, <EquipmentSetModel>{
            "name": "PREHISTORIC_SET",
            "displayOrder": 18,
            "armour": [
                "EquipmentHats123",
                "EquipmentShirts41",
                "EquipmentPants32",
                "EquipmentShoes41"
            ],
            "tools": [
                "EquipmentTools16",
                "EquipmentToolsHatchet13",
                "FishingRod13",
                "CatchingNet13",
                "TrapBoxSet11",
                "WorshipSkull12"
            ],
            "weapons": [
                "EquipmentPunching12",
                "EquipmentSword10",
                "EquipmentBows15",
                "EquipmentWands14"
            ],
            "toolsRequired": 6,
            "weaponsRequired": 1,
            "bonusValue": 100,
            "description": new GameText("}x_EXP_Gain_in_all|World_7_Skills"),
            "descriptionWide": new GameText("}x_EXP_Gain_in_all_World_7|Skills")
        }),
        new EquipmentSetBase(18, <EquipmentSetModel>{
            "name": "SECRET_SET",
            "displayOrder": 12,
            "armour": [
                "EquipmentHats61",
                "EquipmentPunching11",
                "EquipmentShirts31",
                "Trophy3",
                "EquipmentNametag4"
            ],
            "tools": [],
            "weapons": [],
            "toolsRequired": 0,
            "weaponsRequired": 0,
            "bonusValue": 25,
            "description": new GameText("}x_Gold_Food|effect"),
            "descriptionWide": new GameText("}x_Gold_Food_effect")
        })    
]
}
