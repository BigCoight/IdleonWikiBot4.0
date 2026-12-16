import { TypeGenEnum } from '../enum/typeGenEnum';
import { EquipSlotModel } from '../model/equipSlotModel';

export class EquipSlotBase { constructor(public index: number, public data: EquipSlotModel) { } }



export const initEquipSlotRepo = () => {
    return [    
        new EquipSlotBase(0, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aHelmet,
            "row": 0,
            "slot": 0,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(1, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aWeapon,
            "row": 0,
            "slot": 1,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(2, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aShirt,
            "row": 0,
            "slot": 2,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(3, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aPendant,
            "row": 0,
            "slot": 3,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(4, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aPants,
            "row": 0,
            "slot": 4,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(5, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aRing,
            "row": 0,
            "slot": 5,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(6, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aShoes,
            "row": 0,
            "slot": 6,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(7, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aHelmetMTX,
            "row": 0,
            "slot": 8,
            "summed": true,
            "gate": "PremHatBonusesSystemON",
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(8, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aKeychain,
            "row": 0,
            "slot": 9,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(9, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aTrophy,
            "row": 0,
            "slot": 10,
            "summed": true,
            "gate": "GalleryBonusSystemON",
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(10, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aCape,
            "row": 0,
            "slot": 12,
            "summed": true,
            "gate": "CapevineBonusesSystemON",
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(11, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aChatRingMTX,
            "row": 0,
            "slot": 13,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(12, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aNametag,
            "row": 0,
            "slot": 14,
            "summed": true,
            "gate": "GalleryBonusSystemON",
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(13, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aGown,
            "row": 0,
            "slot": 15,
            "summed": true,
            "gate": undefined,
            "weaponPower": true,
            "powerSuffix": undefined
        }),
        new EquipSlotBase(14, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aPick,
            "row": 1,
            "slot": 0,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Mining"
        }),
        new EquipSlotBase(15, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aHatchet,
            "row": 1,
            "slot": 1,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Choppin"
        }),
        new EquipSlotBase(16, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aFishingRod,
            "row": 1,
            "slot": 2,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Fishing"
        }),
        new EquipSlotBase(17, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aBugNet,
            "row": 1,
            "slot": 3,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Catching"
        }),
        new EquipSlotBase(18, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aTrap,
            "row": 1,
            "slot": 4,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Trapping"
        }),
        new EquipSlotBase(19, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aSkull,
            "row": 1,
            "slot": 5,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Worship"
        }),
        new EquipSlotBase(20, <EquipSlotModel>{
            "typeGen": TypeGenEnum.aDNAgun,
            "row": 1,
            "slot": 6,
            "summed": true,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": "Dung"
        }),
        new EquipSlotBase(21, <EquipSlotModel>{
            "typeGen": TypeGenEnum.cFood,
            "row": 2,
            "slot": 0,
            "summed": false,
            "gate": undefined,
            "weaponPower": false,
            "powerSuffix": undefined
        })    
]
}
