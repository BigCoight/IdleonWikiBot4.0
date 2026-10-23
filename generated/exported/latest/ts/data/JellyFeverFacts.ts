import { GameText } from '../model/gameText';
import { JellyFeverModel } from '../model/jellyFeverModel';

export class JellyFeverBase { constructor(public index: number, public data: JellyFeverModel) { } }



export const initJellyFeverFacts = () => {
    return [    
        new JellyFeverBase(0, <JellyFeverModel>{
            "index": 0,
            "name": new GameText("COLD"),
            "effect": [
                "{1.01x_DMG",
                "every_second"
            ]
        }),
        new JellyFeverBase(1, <JellyFeverModel>{
            "index": 1,
            "name": new GameText("RASH"),
            "effect": [
                "2.00x_DMG"
            ]
        }),
        new JellyFeverBase(2, <JellyFeverModel>{
            "index": 2,
            "name": new GameText("SEPSIS"),
            "effect": [
                "4.00x_all",
                "Bloodcell",
                "gains"
            ]
        }),
        new JellyFeverBase(3, <JellyFeverModel>{
            "index": 3,
            "name": new GameText("NAUSEA"),
            "effect": [
                "2.00x_EXP",
                "gains_for",
                "all_Cells"
            ]
        }),
        new JellyFeverBase(4, <JellyFeverModel>{
            "index": 4,
            "name": new GameText("RABIES"),
            "effect": [
                "1.50x_DMG",
                "and",
                "1.25x_SPD"
            ]
        }),
        new JellyFeverBase(5, <JellyFeverModel>{
            "index": 5,
            "name": new GameText("PLAGUE"),
            "effect": [
                "1.40x_SPD"
            ]
        })    
]
}
