import { GameText } from '../model/gameText';
import { MonumentUnlockModel } from '../model/monumentUnlockModel';

export class MonumentUnlockBase { constructor(public index: number, public data: MonumentUnlockModel) { } }



export const initMonumentUnlockRepo = () => {
    return [    
        new MonumentUnlockBase(0, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Swords_deal_{~}_damage")
        }),
        new MonumentUnlockBase(1, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("+2_additional_Sword")
        }),
        new MonumentUnlockBase(2, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("You_can_Re-Throw_5_swords_per_story")
        }),
        new MonumentUnlockBase(3, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("+1_additional_Sword")
        }),
        new MonumentUnlockBase(4, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("You_get_1_Retelling_per_story")
        }),
        new MonumentUnlockBase(5, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("+1_additional_Sword")
        }),
        new MonumentUnlockBase(6, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 6,
            "hoursRequired": 10000,
            "description": new GameText("+10_Re-Throws_per_story")
        }),
        new MonumentUnlockBase(7, <MonumentUnlockModel>{
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 7,
            "hoursRequired": 24000,
            "description": new GameText("+1_additional_Sword")
        }),
        new MonumentUnlockBase(8, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Start_with_$_coins")
        }),
        new MonumentUnlockBase(9, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("Start_with_2_Mental_Health")
        }),
        new MonumentUnlockBase(10, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("You_can_Dismiss_1_case_per_story")
        }),
        new MonumentUnlockBase(11, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("Start_with_1.5x_more_coins")
        }),
        new MonumentUnlockBase(12, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("+1_Mental_Health_and_Dismissal")
        }),
        new MonumentUnlockBase(13, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("Start_with_10_popularity")
        }),
        new MonumentUnlockBase(14, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 6,
            "hoursRequired": 10000,
            "description": new GameText("Start_with_3x_more_coins")
        }),
        new MonumentUnlockBase(15, <MonumentUnlockModel>{
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 7,
            "hoursRequired": 24000,
            "description": new GameText("+2_Mental_Health_and_Dismissals")
        }),
        new MonumentUnlockBase(16, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Start_with_#_Attempts")
        }),
        new MonumentUnlockBase(17, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("Get_+2_Attempts_per_Board_Clear")
        }),
        new MonumentUnlockBase(18, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("1st_attempt_each_Board_reveals_row")
        }),
        new MonumentUnlockBase(19, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("Start_with_4_Insta_Matches_per_story")
        }),
        new MonumentUnlockBase(20, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("+4_additional_Starting_Attempts")
        }),
        new MonumentUnlockBase(21, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("4th_attempt_each_Board_reveals_square")
        }),
        new MonumentUnlockBase(22, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 6,
            "hoursRequired": 10000,
            "description": new GameText("Get_+1_Attempts_per_Board_Clear")
        }),
        new MonumentUnlockBase(23, <MonumentUnlockModel>{
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 7,
            "hoursRequired": 24000,
            "description": new GameText("+5_additional_Insta_Matches")
        }),
        new MonumentUnlockBase(24, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(25, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(26, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(27, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(28, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(29, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("Monument_4")
        }),
        new MonumentUnlockBase(30, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 6,
            "hoursRequired": 10000,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(31, <MonumentUnlockModel>{
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 7,
            "hoursRequired": 24000,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(32, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(33, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(34, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(35, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(36, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(37, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("Monument_5")
        }),
        new MonumentUnlockBase(38, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 6,
            "hoursRequired": 10000,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(39, <MonumentUnlockModel>{
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 7,
            "hoursRequired": 24000,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(40, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 0,
            "hoursRequired": 1,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(41, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 1,
            "hoursRequired": 80,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(42, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 2,
            "hoursRequired": 300,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(43, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 3,
            "hoursRequired": 750,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(44, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 4,
            "hoursRequired": 2000,
            "description": new GameText("Monument_6")
        }),
        new MonumentUnlockBase(45, <MonumentUnlockModel>{
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 5,
            "hoursRequired": 5000,
            "description": new GameText("Monument_6")
        })    
]
}
