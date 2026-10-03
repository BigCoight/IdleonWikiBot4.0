import { GameText } from '../model/gameText';
import { JellyCellModel } from '../model/jellyCellModel';

export class JellyCellBase { constructor(public index: number, public data: JellyCellModel) { } }



export const initJellyCellRepo = () => {
    return [    
        new JellyCellBase(0, <JellyCellModel>{
            "index": 0,
            "name": new GameText("Amoeba"),
            "damage": 5,
            "attackFrames": 217.5,
            "passive": new GameText("+10%_All_DMG"),
            "special": new GameText(""),
            "shape": [
                0
            ],
            "obtainable": true
        }),
        new JellyCellBase(1, <JellyCellModel>{
            "index": 1,
            "name": new GameText("Plasmid"),
            "damage": 6,
            "attackFrames": 90,
            "passive": new GameText("+15%_All_SPD"),
            "special": new GameText(""),
            "shape": [
                0,
                1
            ],
            "obtainable": true
        }),
        new JellyCellBase(2, <JellyCellModel>{
            "index": 2,
            "name": new GameText("Ribosome"),
            "damage": 60,
            "attackFrames": 600,
            "passive": new GameText("_+50%_All_DMG"),
            "special": new GameText(""),
            "shape": [
                0,
                18,
                36
            ],
            "obtainable": true
        }),
        new JellyCellBase(3, <JellyCellModel>{
            "index": 3,
            "name": new GameText("Organelle"),
            "damage": 30,
            "attackFrames": 240,
            "passive": new GameText("+25%_All_SPD"),
            "special": new GameText("Boosts_SPD_of_Adjacent_Cells_by_{x"),
            "shape": [
                0,
                1,
                -1,
                18,
                -18
            ],
            "obtainable": true
        }),
        new JellyCellBase(4, <JellyCellModel>{
            "index": 4,
            "name": new GameText("Immunoid"),
            "damage": 100,
            "attackFrames": 1125,
            "passive": new GameText("None"),
            "special": new GameText("Takes_Aggro_during_Critical_Condition"),
            "shape": [
                0,
                1,
                18,
                19
            ],
            "obtainable": true
        }),
        new JellyCellBase(5, <JellyCellModel>{
            "index": 5,
            "name": new GameText("Virus"),
            "damage": 5,
            "attackFrames": 300,
            "passive": new GameText("None"),
            "special": new GameText("Each_狙_multiplies_all_DMG_by_+0.1x"),
            "shape": [
                0
            ],
            "obtainable": true
        }),
        new JellyCellBase(6, <JellyCellModel>{
            "index": 6,
            "name": new GameText("Mitochondria"),
            "damage": 10,
            "attackFrames": 15,
            "passive": new GameText("1.5x_All_SPD"),
            "special": new GameText(""),
            "shape": [
                0,
                1,
                2,
                3,
                18,
                19,
                20,
                21,
                36,
                37,
                38,
                39,
                54,
                55,
                56,
                57
            ],
            "obtainable": true
        }),
        new JellyCellBase(7, <JellyCellModel>{
            "index": 7,
            "name": new GameText("Gigacyst"),
            "damage": 20,
            "attackFrames": 30,
            "passive": new GameText("3x_All_DMG"),
            "special": new GameText(""),
            "shape": [
                -36,
                -19,
                -18,
                -17,
                -2,
                -1,
                0,
                1,
                2,
                17,
                18,
                19,
                36
            ],
            "obtainable": true
        }),
        new JellyCellBase(8, <JellyCellModel>{
            "index": 8,
            "name": new GameText("Bruhollio"),
            "damage": 5,
            "attackFrames": 45,
            "passive": new GameText(""),
            "special": new GameText(""),
            "shape": [
                0
            ],
            "obtainable": false
        })    
]
}
