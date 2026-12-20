import { WeaponTypeFrameModel } from '../model/weaponTypeFrameModel';

export class WeaponTypeFrameBase { constructor(public index: number, public data: WeaponTypeFrameModel) { } }



export const initWeaponTypeFrameRepo = () => {
    return [    
        new WeaponTypeFrameBase(0, <WeaponTypeFrameModel>{
            "weaponType": "FILLER?",
            "offset": 0
        }),
        new WeaponTypeFrameBase(1, <WeaponTypeFrameModel>{
            "weaponType": "FISTICUFF",
            "offset": 0
        }),
        new WeaponTypeFrameBase(2, <WeaponTypeFrameModel>{
            "weaponType": "SPEAR",
            "offset": 13
        }),
        new WeaponTypeFrameBase(3, <WeaponTypeFrameModel>{
            "weaponType": "BOW",
            "offset": 30
        }),
        new WeaponTypeFrameBase(4, <WeaponTypeFrameModel>{
            "weaponType": "WAND",
            "offset": 45
        }),
        new WeaponTypeFrameBase(5, <WeaponTypeFrameModel>{
            "weaponType": "CLASS4",
            "offset": 59
        })    
]
}
