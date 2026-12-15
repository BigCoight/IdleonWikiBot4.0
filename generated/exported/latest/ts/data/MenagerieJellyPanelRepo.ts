import { MenagerieJellyPanelModel } from '../model/menagerieJellyPanelModel';

export class MenagerieJellyPanelBase { constructor(public index: number, public data: MenagerieJellyPanelModel) { } }



export const initMenagerieJellyPanelRepo = () => {
    return [    
        new MenagerieJellyPanelBase(0, <MenagerieJellyPanelModel>{
            "jelly": "Pink",
            "position": 0,
            "name": "Shell",
            "text": "Gives you +1 Shell for your Luminous Menagerie",
            "perLevel": undefined,
            "base": undefined,
            "costFormula": "pow(10, 35) * pow(350 + 150 * L, L)",
            "firstCost": 1e+35,
            "costUnit": "coins",
            "maxLevel": undefined
        }),
        new MenagerieJellyPanelBase(1, <MenagerieJellyPanelModel>{
            "jelly": "Pink",
            "position": 1,
            "name": "Lumi",
            "text": "Boost your hourly Lumi gains rate by +1%",
            "perLevel": undefined,
            "base": undefined,
            "costFormula": "pow(10, 30) * pow(6, L)",
            "firstCost": 1e+30,
            "costUnit": "coins",
            "maxLevel": undefined
        }),
        new MenagerieJellyPanelBase(2, <MenagerieJellyPanelModel>{
            "jelly": "Silver",
            "position": 0,
            "name": "Obol MISC",
            "text": "Multiply the MISC bonuses of all obols by: }x",
            "perLevel": 1,
            "base": 0,
            "costFormula": "2 * (100 + 25 * L + pow(L, 3)) * pow(1.065, L)",
            "firstCost": 200,
            "costUnit": " Obol Fragments",
            "maxLevel": 100
        }),
        new MenagerieJellyPanelBase(3, <MenagerieJellyPanelModel>{
            "jelly": "Silver",
            "position": 1,
            "name": "Fragments",
            "text": "Fragments earned per auto trash: {",
            "perLevel": 0.01,
            "base": 0.1,
            "costFormula": "(25 + 10 * L + pow(L, 2)) * pow(1.056, L)",
            "firstCost": 25,
            "costUnit": " Obol Fragments",
            "maxLevel": 190
        }),
        new MenagerieJellyPanelBase(4, <MenagerieJellyPanelModel>{
            "jelly": "Yellow",
            "position": 0,
            "name": "Build 1",
            "text": "Construction Build Rate +{%",
            "perLevel": 25,
            "base": undefined,
            "costFormula": undefined,
            "firstCost": undefined,
            "costUnit": undefined,
            "maxLevel": undefined
        }),
        new MenagerieJellyPanelBase(5, <MenagerieJellyPanelModel>{
            "jelly": "Yellow",
            "position": 1,
            "name": "Build 2",
            "text": "Construction EXP Gain +{%",
            "perLevel": 15,
            "base": undefined,
            "costFormula": undefined,
            "firstCost": undefined,
            "costUnit": undefined,
            "maxLevel": undefined
        }),
        new MenagerieJellyPanelBase(6, <MenagerieJellyPanelModel>{
            "jelly": "Yellow",
            "position": 2,
            "name": "Build 3",
            "text": "Flaggy Rate +{%",
            "perLevel": 10,
            "base": undefined,
            "costFormula": undefined,
            "firstCost": undefined,
            "costUnit": undefined,
            "maxLevel": undefined
        }),
        new MenagerieJellyPanelBase(7, <MenagerieJellyPanelModel>{
            "jelly": "Yellow",
            "position": 3,
            "name": "Build 4",
            "text": "hourly Lumi gains rate +{%",
            "perLevel": 3,
            "base": undefined,
            "costFormula": undefined,
            "firstCost": undefined,
            "costUnit": undefined,
            "maxLevel": undefined
        })    
]
}
