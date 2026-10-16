import { GameText } from '../model/gameText';
import { GemShopEvolvingBundleModel } from '../model/gemShopEvolvingBundleModel';

export class GemShopEvolvingBundleBase { constructor(public index: number, public data: GemShopEvolvingBundleModel) { } }



export const initGemShopEvolvingBundleRepo = () => {
    return [    
        new GemShopEvolvingBundleBase(0, <GemShopEvolvingBundleModel>{
            "companion": 52,
            "gems": 2500,
            "petCrystals": 800,
            "priceDollars": 7,
            "code": "bin_a",
            "name": new GameText("JELLY_JOY_PACK:")
        }),
        new GemShopEvolvingBundleBase(1, <GemShopEvolvingBundleModel>{
            "companion": 53,
            "gems": 3400,
            "petCrystals": 1350,
            "priceDollars": 13,
            "code": "bin_b",
            "name": new GameText("KOISOME_PACK:")
        }),
        new GemShopEvolvingBundleBase(2, <GemShopEvolvingBundleModel>{
            "companion": 54,
            "gems": 4200,
            "petCrystals": 2100,
            "priceDollars": 20,
            "code": "bin_c",
            "name": new GameText("NEONSCALE_PACK")
        }),
        new GemShopEvolvingBundleBase(3, <GemShopEvolvingBundleModel>{
            "companion": 55,
            "gems": 5500,
            "petCrystals": 3100,
            "priceDollars": 30,
            "code": "bin_d",
            "name": new GameText("PIRATE_PACK")
        }),
        new GemShopEvolvingBundleBase(4, <GemShopEvolvingBundleModel>{
            "companion": 56,
            "gems": 8200,
            "petCrystals": 4500,
            "priceDollars": 40,
            "code": "bin_e",
            "name": new GameText("MAGNIFISH_PACK")
        }),
        new GemShopEvolvingBundleBase(5, <GemShopEvolvingBundleModel>{
            "companion": 57,
            "gems": 10000,
            "petCrystals": 5500,
            "priceDollars": 50,
            "code": "bin_f",
            "name": new GameText("DREADNAUGHT_PACK")
        }),
        new GemShopEvolvingBundleBase(6, <GemShopEvolvingBundleModel>{
            "companion": 58,
            "gems": 12500,
            "petCrystals": 7200,
            "priceDollars": 65,
            "code": "bin_g",
            "name": new GameText("SUPADUPA_BUBBA")
        }),
        new GemShopEvolvingBundleBase(7, <GemShopEvolvingBundleModel>{
            "companion": 153,
            "gems": 6600,
            "petCrystals": 3600,
            "priceDollars": 35,
            "code": "bin_h",
            "name": new GameText("NIGHTMARE_PACK")
        }),
        new GemShopEvolvingBundleBase(8, <GemShopEvolvingBundleModel>{
            "companion": 88,
            "gems": 4700,
            "petCrystals": 2500,
            "priceDollars": 23,
            "code": "bin_i",
            "name": new GameText("HIVEMIND_PACK")
        }),
        new GemShopEvolvingBundleBase(9, <GemShopEvolvingBundleModel>{
            "companion": 99,
            "gems": 1000,
            "petCrystals": 500,
            "priceDollars": 4,
            "code": "bin_j",
            "name": new GameText("CRYOLOGY_PACK")
        }),
        new GemShopEvolvingBundleBase(10, <GemShopEvolvingBundleModel>{
            "companion": 157,
            "gems": 1450,
            "petCrystals": 700,
            "priceDollars": 6,
            "code": "bin_k",
            "name": new GameText("MECHANIC_PACK")
        }),
        new GemShopEvolvingBundleBase(11, <GemShopEvolvingBundleModel>{
            "companion": 147,
            "gems": 4100,
            "petCrystals": 2000,
            "priceDollars": 19,
            "code": "bin_l",
            "name": new GameText("MANTA_RAY_PACK")
        }),
        new GemShopEvolvingBundleBase(12, <GemShopEvolvingBundleModel>{
            "companion": 128,
            "gems": 2600,
            "petCrystals": 1100,
            "priceDollars": 10,
            "code": "bin_m",
            "name": new GameText("BABY_TROLL_PACK")
        }),
        new GemShopEvolvingBundleBase(13, <GemShopEvolvingBundleModel>{
            "companion": 0,
            "gems": 2500,
            "petCrystals": 1000,
            "priceDollars": 10,
            "code": "bin_n",
            "name": new GameText("KING_DOOT_PACK")
        }),
        new GemShopEvolvingBundleBase(14, <GemShopEvolvingBundleModel>{
            "companion": 111,
            "gems": 1250,
            "petCrystals": 750,
            "priceDollars": 5,
            "code": "bin_o",
            "name": new GameText("CLAMMIE_PACK")
        }),
        new GemShopEvolvingBundleBase(15, <GemShopEvolvingBundleModel>{
            "companion": 132,
            "gems": 5250,
            "petCrystals": 2650,
            "priceDollars": 25,
            "code": "bin_p",
            "name": new GameText("MAMA_TROLL_PACK")
        }),
        new GemShopEvolvingBundleBase(16, <GemShopEvolvingBundleModel>{
            "companion": 148,
            "gems": 5300,
            "petCrystals": 2500,
            "priceDollars": 27,
            "code": "bin_q",
            "name": new GameText("GLOWING_PACK")
        }),
        new GemShopEvolvingBundleBase(17, <GemShopEvolvingBundleModel>{
            "companion": 149,
            "gems": 5250,
            "petCrystals": 3000,
            "priceDollars": 34,
            "code": "bin_r",
            "name": new GameText("ANCIENT_PACK")
        })    
]
}
