import { CardSetModel } from '../model/cardSetModel';
import { GameText } from '../model/gameText';

export class CardSetBase { constructor(public index: number, public data: CardSetModel) { } }



export const initCardSetRepo = () => {
    return [    
        new CardSetBase(0, <CardSetModel>{
            "name": "Blunder Hills",
            "bonus": new GameText("{%_EXP_if_below_Lv_50"),
            "scaling": 8,
            "image": "CardSet0.png"
        }),
        new CardSetBase(1, <CardSetModel>{
            "name": "Yum-Yum Desert",
            "bonus": new GameText("{%_All_Food_Effect"),
            "scaling": 10,
            "image": "CardSet1.png"
        }),
        new CardSetBase(2, <CardSetModel>{
            "name": "Easy Resources",
            "bonus": new GameText("{%_Skill_Efficiency"),
            "scaling": 8,
            "image": "CardSet2.png"
        }),
        new CardSetBase(3, <CardSetModel>{
            "name": "Medium Resources",
            "bonus": new GameText("{%_Skill_EXP_Gain"),
            "scaling": 5,
            "image": "CardSet3.png"
        }),
        new CardSetBase(4, <CardSetModel>{
            "name": "Frostbite Tundra",
            "bonus": new GameText("{%_DEF_and_ACC"),
            "scaling": 5,
            "image": "CardSet4.png"
        }),
        new CardSetBase(5, <CardSetModel>{
            "name": "Hard Resources",
            "bonus": new GameText("{%_Skill_AFK_Gain_Rate"),
            "scaling": 2,
            "image": "CardSet5.png"
        }),
        new CardSetBase(6, <CardSetModel>{
            "name": "Hyperion Nebula",
            "bonus": new GameText("{%_Crit_Chance"),
            "scaling": 6,
            "image": "CardSet6.png"
        }),
        new CardSetBase(7, <CardSetModel>{
            "name": "Smolderin' Plateau",
            "bonus": new GameText("{%_Fight_AFK_Gain_Rate"),
            "scaling": 2,
            "image": "CardSet8.png"
        }),
        new CardSetBase(8, <CardSetModel>{
            "name": "Spirited Valley",
            "bonus": new GameText("{%_Multikill_Per_Tier"),
            "scaling": 6,
            "image": "CardSet9.png"
        }),
        new CardSetBase(9, <CardSetModel>{
            "name": "Shimmerfin Deep",
            "bonus": new GameText("{%_Class_Exp_(Multi)"),
            "scaling": 10,
            "image": "CardSet10.png"
        }),
        new CardSetBase(10, <CardSetModel>{
            "name": "Extreme Resources",
            "bonus": new GameText("{%_Skill_Exp_(Multi)"),
            "scaling": 25,
            "image": "CardSet11.png"
        }),
        new CardSetBase(11, <CardSetModel>{
            "name": "Dungeons",
            "bonus": new GameText("{%_more_Dungeon_Credits"),
            "scaling": 5,
            "image": "CardSet7.png"
        }),
        new CardSetBase(12, <CardSetModel>{
            "name": "Bosses",
            "bonus": new GameText("{%_Dmg,_Drop,_and_EXP"),
            "scaling": 6,
            "image": "CardSet26.png"
        }),
        new CardSetBase(13, <CardSetModel>{
            "name": "Event",
            "bonus": new GameText("{%_Drop_Rate"),
            "scaling": 7,
            "image": "CardSet25.png"
        }),
        new CardSetBase(14, <CardSetModel>{
            "name": "Set 14",
            "bonus": new GameText("_"),
            "scaling": 7,
            "image": "Blank.png"
        })    
]
}
