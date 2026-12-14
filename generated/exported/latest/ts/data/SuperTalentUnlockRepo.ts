import { GameText } from '../model/gameText';
import { SuperTalentUnlockModel } from '../model/superTalentUnlockModel';

export class SuperTalentUnlockBase { constructor(public index: number, public data: SuperTalentUnlockModel) { } }



export const initSuperTalentUnlockRepo = () => {
    return [    
        new SuperTalentUnlockBase(0, <SuperTalentUnlockModel>{
            "upgrade": 56,
            "upgradeName": new GameText("Super Talent Unban"),
            "level": 1
        })    
]
}
