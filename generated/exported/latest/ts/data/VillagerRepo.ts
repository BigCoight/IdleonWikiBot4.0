import { CampEntryModel } from '../model/campEntryModel';
import { GameText } from '../model/gameText';

export class CampEntryBase { constructor(public index: number, public data: CampEntryModel) { } }



export const initVillagerRepo = () => {
    return [    
        new CampEntryBase(0, <CampEntryModel>{
            "index": 0,
            "text": new GameText("Explorer @   @ Each LV of this villager unlocks a new cavern! @   @ Invest opals to increase their XP/hr using that blue button!")
        }),
        new CampEntryBase(1, <CampEntryModel>{
            "index": 1,
            "text": new GameText("Engineer @   @ Each LV unlocks 3 new schematics to create! @ Every 5 LVs unlocks an additional schematic!  @")
        }),
        new CampEntryBase(2, <CampEntryModel>{
            "index": 2,
            "text": new GameText("Conjuror @   @ Each LV gives +1 Majik Point to put into permanent bonuses!")
        }),
        new CampEntryBase(3, <CampEntryModel>{
            "index": 3,
            "text": new GameText("Measurer @   @ Each LV gives a new bonus to upgrade! The multi goes up as you increase its IdleOn stat, shown in parenthesis!  @")
        }),
        new CampEntryBase(4, <CampEntryModel>{
            "index": 4,
            "text": new GameText("Librarian @   @ Send them to study specific caverns to discover powerful bonuses! Each LV boosts his study rate by +5%")
        }),
        new CampEntryBase(5, <CampEntryModel>{
            "index": 5,
            "text": new GameText("Elder")
        }),
        new CampEntryBase(6, <CampEntryModel>{
            "index": 6,
            "text": new GameText("???")
        }),
        new CampEntryBase(7, <CampEntryModel>{
            "index": 7,
            "text": new GameText("???")
        })    
]
}
