import { WorshipRulesRowModel } from '../model/worshipRulesRowModel';

export class WorshipRulesRowBase { constructor(public index: number, public data: WorshipRulesRowModel) { } }



export const initWorshipRules = () => {
    return [    
        new WorshipRulesRowBase(0, <WorshipRulesRowModel>{
            "prayerSlotLevels": [
                1,
                60,
                85,
                110,
                150,
                170,
                200,
                250,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "sizes": [
                "Zoomo",
                "Normo",
                "Largo",
                "Gigao"
            ],
            "skullCap": 16,
            "soulPrefix": "Soul",
            "soulFrom": 1,
            "towerFrom": 9
        })    
]
}
