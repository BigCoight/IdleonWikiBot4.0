import { GameText } from '../model/gameText';
import { TomeBonusListingRepoRowModel } from '../model/tomeBonusListingRepoRowModel';

export class TomeBonusListingRepoRowBase { constructor(public index: number, public data: TomeBonusListingRepoRowModel) { } }



export const initTomeBonusListingRepo = () => {
    return [    
        new TomeBonusListingRepoRowBase(0, <TomeBonusListingRepoRowModel>{
            "bonus": 0,
            "coefficient": 10,
            "fromPoints": 0,
            "step": 100,
            "power": 0.7,
            "slot": undefined,
            "upgrade": undefined,
            "bubble": undefined,
            "beside": undefined,
            "label": 0,
            "text": new GameText("+{%_DMG"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(1, <TomeBonusListingRepoRowModel>{
            "bonus": 1,
            "coefficient": 4,
            "fromPoints": 4000,
            "step": 100,
            "power": 0.7,
            "slot": 196,
            "upgrade": undefined,
            "bubble": undefined,
            "beside": undefined,
            "label": 1,
            "text": new GameText("+{%_Skill_Eff"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(2, <TomeBonusListingRepoRowModel>{
            "bonus": 2,
            "coefficient": 2,
            "fromPoints": 8000,
            "step": 100,
            "power": 0.7,
            "slot": 197,
            "upgrade": undefined,
            "bubble": undefined,
            "beside": undefined,
            "label": 2,
            "text": new GameText("+{%_Drop_Rate"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(3, <TomeBonusListingRepoRowModel>{
            "bonus": 3,
            "coefficient": undefined,
            "fromPoints": 0,
            "step": undefined,
            "power": undefined,
            "slot": undefined,
            "upgrade": undefined,
            "bubble": "W8",
            "beside": undefined,
            "label": 3,
            "text": new GameText("+{%_STR"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(4, <TomeBonusListingRepoRowModel>{
            "bonus": 4,
            "coefficient": undefined,
            "fromPoints": 0,
            "step": undefined,
            "power": undefined,
            "slot": undefined,
            "upgrade": undefined,
            "bubble": "A9",
            "beside": undefined,
            "label": 4,
            "text": new GameText("+{%_AGI"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(5, <TomeBonusListingRepoRowModel>{
            "bonus": 5,
            "coefficient": undefined,
            "fromPoints": 0,
            "step": undefined,
            "power": undefined,
            "slot": undefined,
            "upgrade": undefined,
            "bubble": "M9",
            "beside": undefined,
            "label": 5,
            "text": new GameText("+{%_WIS"),
            "upgradeName": undefined
        }),
        new TomeBonusListingRepoRowBase(6, <TomeBonusListingRepoRowModel>{
            "bonus": 6,
            "coefficient": 4,
            "fromPoints": 0,
            "step": 1000,
            "power": 0.4,
            "slot": undefined,
            "upgrade": 0,
            "bubble": undefined,
            "beside": 0,
            "label": 0,
            "text": new GameText("+{%_DMG"),
            "upgradeName": new GameText("Golden_Tome")
        }),
        new TomeBonusListingRepoRowBase(7, <TomeBonusListingRepoRowModel>{
            "bonus": 7,
            "coefficient": 3,
            "fromPoints": 0,
            "step": 1000,
            "power": 0.3,
            "slot": undefined,
            "upgrade": 27,
            "bubble": undefined,
            "beside": 2,
            "label": 2,
            "text": new GameText("+{%_Drop_Rate"),
            "upgradeName": new GameText("Singed_Tome")
        })    
]
}
