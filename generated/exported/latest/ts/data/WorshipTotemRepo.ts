import { WorshipTotemModel } from '../model/worshipTotemModel';

export class WorshipTotemBase { constructor(public index: number, public data: WorshipTotemModel) { } }



export const initWorshipTotemRepo = () => {
    return [    
        new WorshipTotemBase(0, <WorshipTotemModel>{
            "index": 0,
            "mapIndex": 26,
            "name": "Goblin Gorefest",
            "monsterHpMultiplier": 3,
            "monsterHue": 130,
            "monster": "goblinG",
            "totemFrame": 0,
            "portalX": 170,
            "portalY": 570,
            "chargeCost": 25,
            "efficiencyRequirement": 60,
            "levelRequirement": 1
        }),
        new WorshipTotemBase(1, <WorshipTotemModel>{
            "index": 1,
            "mapIndex": 63,
            "name": "Wakawaka War",
            "monsterHpMultiplier": 5,
            "monsterHue": 70,
            "monster": "moonman",
            "totemFrame": 21,
            "portalX": 42,
            "portalY": 357,
            "chargeCost": 40,
            "efficiencyRequirement": 250,
            "levelRequirement": 10
        }),
        new WorshipTotemBase(2, <WorshipTotemModel>{
            "index": 2,
            "mapIndex": 30,
            "name": "Acorn Assault",
            "monsterHpMultiplier": 9,
            "monsterHue": 40,
            "monster": "acorn",
            "totemFrame": 38,
            "portalX": 655,
            "portalY": 200,
            "chargeCost": 60,
            "efficiencyRequirement": 1000,
            "levelRequirement": 30
        }),
        new WorshipTotemBase(3, <WorshipTotemModel>{
            "index": 3,
            "mapIndex": 107,
            "name": "Frosty Firefight",
            "monsterHpMultiplier": 15,
            "monsterHue": 190,
            "monster": "snowball",
            "totemFrame": 56,
            "portalX": 42,
            "portalY": 357,
            "chargeCost": 90,
            "efficiencyRequirement": 3000,
            "levelRequirement": 40
        }),
        new WorshipTotemBase(4, <WorshipTotemModel>{
            "index": 4,
            "mapIndex": 155,
            "name": "Clash of Cans",
            "monsterHpMultiplier": 30,
            "monsterHue": 300,
            "monster": "w4b2",
            "totemFrame": 74,
            "portalX": 2,
            "portalY": 493,
            "chargeCost": 120,
            "efficiencyRequirement": 8000,
            "levelRequirement": 50
        }),
        new WorshipTotemBase(5, <WorshipTotemModel>{
            "index": 5,
            "mapIndex": 208,
            "name": "Citric Conflict",
            "monsterHpMultiplier": 55,
            "monsterHue": 45,
            "monster": "w5b3",
            "totemFrame": 91,
            "portalX": 158,
            "portalY": 362,
            "chargeCost": 250,
            "efficiencyRequirement": 20000,
            "levelRequirement": 60
        }),
        new WorshipTotemBase(6, <WorshipTotemModel>{
            "index": 6,
            "mapIndex": 259,
            "name": "Breezy Battle",
            "monsterHpMultiplier": 120,
            "monsterHue": 65,
            "monster": "w6b4",
            "totemFrame": 108,
            "portalX": 53,
            "portalY": 842,
            "chargeCost": 500,
            "efficiencyRequirement": 150000,
            "levelRequirement": 80
        }),
        new WorshipTotemBase(7, <WorshipTotemModel>{
            "index": 7,
            "mapIndex": 308,
            "name": "",
            "monsterHpMultiplier": 250,
            "monsterHue": 210,
            "monster": "w7a8",
            "totemFrame": 126,
            "portalX": 109,
            "portalY": 508,
            "chargeCost": 1000,
            "efficiencyRequirement": 2500000,
            "levelRequirement": 100
        })    
]
}
