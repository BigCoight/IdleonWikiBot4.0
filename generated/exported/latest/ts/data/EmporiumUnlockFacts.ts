import { EmporiumUnlockModel } from '../model/emporiumUnlockModel';

export class EmporiumUnlockBase { constructor(public index: number, public data: EmporiumUnlockModel) { } }



export const initEmporiumUnlockFacts = () => {
    return [    
        new EmporiumUnlockBase(0, <EmporiumUnlockModel>{
            "upgrade": 8,
            "labBonus": 14,
            "setList": "",
            "setAt": [],
            "setValue": undefined,
            "rangeFrom": undefined,
            "rangeTo": undefined
        }),
        new EmporiumUnlockBase(1, <EmporiumUnlockModel>{
            "upgrade": 9,
            "labBonus": 15,
            "setList": "",
            "setAt": [],
            "setValue": undefined,
            "rangeFrom": undefined,
            "rangeTo": undefined
        }),
        new EmporiumUnlockBase(2, <EmporiumUnlockModel>{
            "upgrade": 10,
            "labBonus": 16,
            "setList": "",
            "setAt": [],
            "setValue": undefined,
            "rangeFrom": undefined,
            "rangeTo": undefined
        }),
        new EmporiumUnlockBase(3, <EmporiumUnlockModel>{
            "upgrade": 11,
            "labBonus": 17,
            "setList": "",
            "setAt": [],
            "setValue": undefined,
            "rangeFrom": undefined,
            "rangeTo": undefined
        }),
        new EmporiumUnlockBase(4, <EmporiumUnlockModel>{
            "upgrade": 34,
            "labBonus": undefined,
            "setList": "IslandInfobox",
            "setAt": [
                14,
                2
            ],
            "setValue": 4,
            "rangeFrom": undefined,
            "rangeTo": undefined
        }),
        new EmporiumUnlockBase(5, <EmporiumUnlockModel>{
            "upgrade": 37,
            "labBonus": undefined,
            "setList": "",
            "setAt": [],
            "setValue": undefined,
            "rangeFrom": 18,
            "rangeTo": 20
        })    
]
}
