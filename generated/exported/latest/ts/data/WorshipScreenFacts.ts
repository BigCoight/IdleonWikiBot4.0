import { WorshipScreenModel } from '../model/worshipScreenModel';

export class WorshipScreenBase { constructor(public index: number, public data: WorshipScreenModel) { } }



export const initWorshipScreenFacts = () => {
    return [    
        new WorshipScreenBase(0, <WorshipScreenModel>{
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
