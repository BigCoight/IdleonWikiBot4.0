import { GameText } from '../model/gameText';
import { ResearchShapeModel } from '../model/researchShapeModel';

export class ResearchShapeBase { constructor(public index: number, public data: ResearchShapeModel) { } }



export const initResearchShapeRepo = () => {
    return [    
        new ResearchShapeBase(0, <ResearchShapeModel>{
            "index": 0,
            "name": new GameText("Purple_Diamond"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 25,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.25x"),
            "vertices": "16,0;32,29;16,59;0,30",
            "size": "33,60"
        }),
        new ResearchShapeBase(1, <ResearchShapeModel>{
            "index": 1,
            "name": new GameText("Blue_Circle"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 15,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.15x"),
            "vertices": "29,0;45,5;55,16;58,28;54,44;47,52;31,58;15,54;4,44;0,30;3,16;14,4",
            "size": "59,59"
        }),
        new ResearchShapeBase(2, <ResearchShapeModel>{
            "index": 2,
            "name": new GameText("Green_Microsquare"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 50,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.50x"),
            "vertices": "1,1;31,1;31,31;1,31",
            "size": "33,33"
        }),
        new ResearchShapeBase(3, <ResearchShapeModel>{
            "index": 3,
            "name": new GameText("Cyan_Hexagon"),
            "description": new GameText("+{%_Research_EXP_per_highlighted_bonus"),
            "bonus": 20,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.20x"),
            "vertices": "17,0;58,0;75,33;58,67;17,67;0,34",
            "size": "76,68"
        }),
        new ResearchShapeBase(4, <ResearchShapeModel>{
            "index": 4,
            "name": new GameText("Golden_Rectangle"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 20,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.20x"),
            "vertices": "0,0;111,0;111,80;0,80",
            "size": "111,83"
        }),
        new ResearchShapeBase(5, <ResearchShapeModel>{
            "index": 5,
            "name": new GameText("Orange_Star"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 35,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.35x"),
            "vertices": "42,0;53,26;83,29;63,50;71,80;42,67;12,80;20,50;0,29;30,26",
            "size": "84,82"
        }),
        new ResearchShapeBase(6, <ResearchShapeModel>{
            "index": 6,
            "name": new GameText("Maroon_Triangle"),
            "description": new GameText("+{%_Research_EXP_per_highlighted_bonus"),
            "bonus": 25,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.25x"),
            "vertices": "110,0;141,63;0,58",
            "size": "142,64"
        }),
        new ResearchShapeBase(7, <ResearchShapeModel>{
            "index": 7,
            "name": new GameText("White_Moon"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 30,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.30x"),
            "vertices": "62,0;92,8;103,21;67,18;46,30;35,52;37,82;48,99;71,109;102,105;100,113;86,122;65,127;40,123;20,110;5,90;0,70;2,45;15,22;36,6",
            "size": "104,128"
        }),
        new ResearchShapeBase(8, <ResearchShapeModel>{
            "index": 8,
            "name": new GameText("Pink_Heart"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 35,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.35x"),
            "vertices": "20,0;31,3;35,7;39,3;50,0;63,5;70,19;64,34;35,63;4,32;0,18;7,5",
            "size": "71,64"
        }),
        new ResearchShapeBase(9, <ResearchShapeModel>{
            "index": 9,
            "name": new GameText("Bat_Symbol"),
            "description": new GameText("Multiplies_highlighted_bonuses_by_}x"),
            "bonus": 60,
            "screenText": new GameText("Multiplies Grid Bonuses by 1.60x"),
            "vertices": "14,0;33,10;40,0;47,11;55,11;62,0;69,10;88,0;102,25;99,30;102,34;89,60;57,45;51,54;45,45;13,60;0,34;3,30;0,25",
            "size": "103,61"
        })    
]
}
