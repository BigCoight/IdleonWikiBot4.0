import { CapeVineRulesModel } from '../model/capeVineRulesModel';

export class CapeVineRulesBase { constructor(public index: number, public data: CapeVineRulesModel) { } }



export const initCapeVineRulesFacts = () => {
    return [    
        new CapeVineRulesBase(0, <CapeVineRulesModel>{
            "unlockMap": 100,
            "deposited": 54,
            "companion": 105,
            "per": 100,
            "plain": 0.25,
            "goldenStart": 1,
            "boughtSlot": 669,
            "bundleVines": 3,
            "bundle": "ban_o",
            "eventShopVine": 69,
            "stats": [
                "Weapon_Power",
                "STR",
                "AGI",
                "WIS",
                "LUK",
                "Defence"
            ],
            "total": "DNSM.h.CapeVineBonTOT",
            "statStart": "DNSM.h.CapeVineBonTOT",
            "levelBase": 1000,
            "levelStep": 500,
            "autoSkipped": "EquipmentCape1",
            "kind": "aCape",
            "itemType": undefined,
            "uncraftable": 69420
        })    
]
}
