import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { WorshipPrayerModel } from '../model/worshipPrayerModel';

export class WorshipPrayerBase { constructor(public index: number, public data: WorshipPrayerModel) { } }



export const initWorshipPrayerRepo = () => {
    return [    
        new WorshipPrayerBase(0, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Big_Brain_Time"),
            "id": 1,
            "bonus": new GameText("+{%_Class_EXP"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 250,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 10,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 25,
                "base": 225,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(1, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Skilled_Dimwit"),
            "id": 1,
            "bonus": new GameText("+{%_Skill_Efficiency"),
            "curse": new GameText("-{%_Skill_EXP_Gain"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 20,
            "soul": "Soul1",
            "costMult": 300,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 25,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(2, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 22.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Unending_Energy"),
            "id": 1,
            "bonus": new GameText("+{%_Class_and_Skill_EXP"),
            "curse": new GameText("Max_AFK_time_is_now_10_hours._Use_with_caution"),
            "baseQuantity": 25,
            "curseQuantityPerLevel": 10,
            "soul": "Soul1",
            "costMult": 600,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 51,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(3, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Shiny_Snitch"),
            "id": 1,
            "bonus": new GameText("Shiny_Critters_drop_in_bundles_of_{_instead_of_1."),
            "curse": new GameText("Your_Shiny_chance_is_now_x{_lower."),
            "baseQuantity": 20,
            "curseQuantityPerLevel": 15,
            "soul": "Soul1",
            "costMult": 1000,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 81,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(4, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 4.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Zerg_Rushogen"),
            "id": 1,
            "bonus": new GameText("+{%_AFK_Gain_Rate"),
            "curse": new GameText("-{%_Carry_Capacity"),
            "baseQuantity": 5,
            "curseQuantityPerLevel": 12,
            "soul": "Soul1",
            "costMult": 3000,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 121,
            "maxLevel": 20,
            "curseCurve": {
                "kind": "add",
                "per": 1.2,
                "base": 10.8,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(5, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Tachion_of_the_Titans"),
            "id": 2,
            "bonus": new GameText("Giant_Monsters_can_now_spawn_on_Monster_Kill"),
            "curse": new GameText("Giant_Monsters_can_now_spawn..."),
            "baseQuantity": 10,
            "curseQuantityPerLevel": 10,
            "soul": "Soul2",
            "costMult": 100,
            "unlockZone": "Wakawaka War",
            "unlockWave": 11,
            "maxLevel": 2,
            "curseCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(6, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Balance_of_Precision"),
            "id": 2,
            "bonus": new GameText("+{%_Total_Accuracy"),
            "curse": new GameText("-{%_Total_Damage"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 5,
            "soul": "Soul2",
            "costMult": 250,
            "unlockZone": "Wakawaka War",
            "unlockWave": 31,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 4.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(7, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Midas_Minded"),
            "id": 2,
            "bonus": new GameText("+{%_Drop_Rate"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 20,
            "curseQuantityPerLevel": 250,
            "soul": "Soul2",
            "costMult": 700,
            "unlockZone": "Wakawaka War",
            "unlockWave": 71,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 25,
                "base": 225,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(8, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 36,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Jawbreaker"),
            "id": 2,
            "bonus": new GameText("+{%_Coins_from_Monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 40,
            "curseQuantityPerLevel": 200,
            "soul": "Soul2",
            "costMult": 1500,
            "unlockZone": "Wakawaka War",
            "unlockWave": 101,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 20,
                "base": 180,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(9, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("The_Royal_Sampler"),
            "id": 3,
            "bonus": new GameText("+{%_3d_Printer_Sample_Size"),
            "curse": new GameText("-{%_All_Exp_Gain._Remove_all_samples_to_Unequip."),
            "baseQuantity": 15,
            "curseQuantityPerLevel": 30,
            "soul": "Soul3",
            "costMult": 100,
            "unlockZone": "Acorn Assault",
            "unlockWave": 21,
            "maxLevel": 20,
            "curseCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(10, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 70,
                "base": 630,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Antifun_Spirit"),
            "id": 3,
            "bonus": new GameText("+{%_Minigame_Reward_Multi"),
            "curse": new GameText("Minigames_cost_{_plays_per_attempt."),
            "baseQuantity": 700,
            "curseQuantityPerLevel": 9,
            "soul": "Soul3",
            "costMult": 600,
            "unlockZone": "Acorn Assault",
            "unlockWave": 41,
            "maxLevel": 10,
            "curseCurve": {
                "kind": "add",
                "per": 0.9,
                "base": 8.1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(11, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Circular_Criticals"),
            "id": 3,
            "bonus": new GameText("+{%_Critical_Hit_Chance"),
            "curse": new GameText("-{%_Critical_Damage"),
            "baseQuantity": 10,
            "curseQuantityPerLevel": 15,
            "soul": "Soul3",
            "costMult": 2000,
            "unlockZone": "Acorn Assault",
            "unlockWave": 71,
            "maxLevel": 20,
            "curseCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(12, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Ruck_Sack"),
            "id": 3,
            "bonus": new GameText("+{%_Carry_Capacity"),
            "curse": new GameText("-{%_AFK_Gain_Rate"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 15,
            "soul": "Soul3",
            "costMult": 4500,
            "unlockZone": "Acorn Assault",
            "unlockWave": 111,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(13, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Fibers_of_Absence"),
            "id": 4,
            "bonus": new GameText("+{%_Kills_for_Deathnote_and_opening_portals"),
            "curse": new GameText("-{%_Total_Damage"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 15,
            "soul": "Soul4",
            "costMult": 100,
            "unlockZone": "Frosty Firefight",
            "unlockWave": 21,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(14, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Vacuous_Tissue"),
            "id": 4,
            "bonus": new GameText("+100%_Dungeon_Credits_and_Flurbos"),
            "curse": new GameText("Use_2x_Dungeon_Passes_per_run."),
            "baseQuantity": 10,
            "curseQuantityPerLevel": 10,
            "soul": "Soul4",
            "costMult": 10,
            "unlockZone": "Frosty Firefight",
            "unlockWave": 51,
            "maxLevel": 1,
            "curseCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(15, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Beefy_For_Real"),
            "id": 4,
            "bonus": new GameText("+{%_Total_Damage"),
            "curse": new GameText("-{%_Total_Defence_and_Accuracy"),
            "baseQuantity": 20,
            "curseQuantityPerLevel": 10,
            "soul": "Soul4",
            "costMult": 5000,
            "unlockZone": "Frosty Firefight",
            "unlockWave": 121,
            "maxLevel": 40,
            "curseCurve": {
                "kind": "add",
                "per": 1,
                "base": 9,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(16, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.8,
                "base": 7.2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Balance_of_Pain"),
            "id": 5,
            "bonus": new GameText("+{%_Multikill_per_Damage_Tier"),
            "curse": new GameText("-{%_Total_Defence_and_Accuracy"),
            "baseQuantity": 8,
            "curseQuantityPerLevel": 15,
            "soul": "Soul5",
            "costMult": 100,
            "unlockZone": "Clash of Cans",
            "unlockWave": 21,
            "maxLevel": 30,
            "curseCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 13.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(17, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Balance_of_Proficiency"),
            "id": 5,
            "bonus": new GameText("+{%_Skill_EXP_Gain"),
            "curse": new GameText("-{%_Skill_Efficiency"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 20,
            "soul": "Soul5",
            "costMult": 1000,
            "unlockZone": "Clash of Cans",
            "unlockWave": 51,
            "maxLevel": 50,
            "curseCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(18, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Glitterbug"),
            "id": 5,
            "bonus": new GameText("+{%_chance_for_Giant_Mobs_to_summon_2_Crystal_Mobs"),
            "curse": new GameText("Giant_Mobs_are_{%_less_likely_to_spawn."),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 20,
            "soul": "Soul5",
            "costMult": 7000,
            "unlockZone": "Clash of Cans",
            "unlockWave": 131,
            "maxLevel": 30,
            "curseCurve": {
                "kind": "add",
                "per": 2,
                "base": 18,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(19, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(20, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(21, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(22, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(23, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("+{%_Max_HP_for_all_monsters"),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new WorshipPrayerBase(24, <WorshipPrayerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 27,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Some_Prayer_Name0"),
            "id": 1,
            "bonus": new GameText("+{%_EXP_from_all_monsters"),
            "curse": new GameText("None._Even_curses_need_time_off_every_now_and_then."),
            "baseQuantity": 30,
            "curseQuantityPerLevel": 150,
            "soul": "Soul1",
            "costMult": 100,
            "unlockZone": "Goblin Gorefest",
            "unlockWave": 999,
            "maxLevel": 999,
            "curseCurve": {
                "kind": "add",
                "per": 15,
                "base": 135,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        })    
]
}
