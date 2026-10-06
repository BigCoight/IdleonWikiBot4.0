import { GameText } from '../model/gameText';
import { GemShopEvolvingBundleModel } from '../model/gemShopEvolvingBundleModel';

export class GemShopEvolvingBundleBase { constructor(public index: number, public data: GemShopEvolvingBundleModel) { } }



export const initGemShopEvolvingBundleRepo = () => {
    return [    
        new GemShopEvolvingBundleBase(0, <GemShopEvolvingBundleModel>{
            "shopItem": 52,
            "lowerNumber": 2500,
            "upperNumber": 800,
            "priceDollars": 7,
            "code": "bin_a",
            "name": new GameText("JELLY_JOY_PACK:")
        }),
        new GemShopEvolvingBundleBase(1, <GemShopEvolvingBundleModel>{
            "shopItem": 53,
            "lowerNumber": 3400,
            "upperNumber": 1350,
            "priceDollars": 13,
            "code": "bin_b",
            "name": new GameText("KOISOME_PACK:")
        }),
        new GemShopEvolvingBundleBase(2, <GemShopEvolvingBundleModel>{
            "shopItem": 54,
            "lowerNumber": 4200,
            "upperNumber": 2100,
            "priceDollars": 20,
            "code": "bin_c",
            "name": new GameText("NEONSCALE_PACK")
        }),
        new GemShopEvolvingBundleBase(3, <GemShopEvolvingBundleModel>{
            "shopItem": 55,
            "lowerNumber": 5500,
            "upperNumber": 3100,
            "priceDollars": 30,
            "code": "bin_d",
            "name": new GameText("PIRATE_PACK")
        }),
        new GemShopEvolvingBundleBase(4, <GemShopEvolvingBundleModel>{
            "shopItem": 56,
            "lowerNumber": 8200,
            "upperNumber": 4500,
            "priceDollars": 40,
            "code": "bin_e",
            "name": new GameText("MAGNIFISH_PACK")
        }),
        new GemShopEvolvingBundleBase(5, <GemShopEvolvingBundleModel>{
            "shopItem": 57,
            "lowerNumber": 10000,
            "upperNumber": 5500,
            "priceDollars": 50,
            "code": "bin_f",
            "name": new GameText("DREADNAUGHT_PACK")
        }),
        new GemShopEvolvingBundleBase(6, <GemShopEvolvingBundleModel>{
            "shopItem": 58,
            "lowerNumber": 12500,
            "upperNumber": 7200,
            "priceDollars": 65,
            "code": "bin_g",
            "name": new GameText("SUPADUPA_BUBBA")
        }),
        new GemShopEvolvingBundleBase(7, <GemShopEvolvingBundleModel>{
            "shopItem": 153,
            "lowerNumber": 6600,
            "upperNumber": 3600,
            "priceDollars": 35,
            "code": "bin_h",
            "name": new GameText("NIGHTMARE_PACK")
        }),
        new GemShopEvolvingBundleBase(8, <GemShopEvolvingBundleModel>{
            "shopItem": 88,
            "lowerNumber": 4700,
            "upperNumber": 2500,
            "priceDollars": 23,
            "code": "bin_i",
            "name": new GameText("HIVEMIND_PACK")
        }),
        new GemShopEvolvingBundleBase(9, <GemShopEvolvingBundleModel>{
            "shopItem": 99,
            "lowerNumber": 1000,
            "upperNumber": 500,
            "priceDollars": 4,
            "code": "bin_j",
            "name": new GameText("CRYOLOGY_PACK")
        }),
        new GemShopEvolvingBundleBase(10, <GemShopEvolvingBundleModel>{
            "shopItem": 157,
            "lowerNumber": 1450,
            "upperNumber": 700,
            "priceDollars": 6,
            "code": "bin_k",
            "name": new GameText("MECHANIC_PACK")
        }),
        new GemShopEvolvingBundleBase(11, <GemShopEvolvingBundleModel>{
            "shopItem": 147,
            "lowerNumber": 4100,
            "upperNumber": 2000,
            "priceDollars": 19,
            "code": "bin_l",
            "name": new GameText("MANTA_RAY_PACK")
        }),
        new GemShopEvolvingBundleBase(12, <GemShopEvolvingBundleModel>{
            "shopItem": 128,
            "lowerNumber": 2600,
            "upperNumber": 1100,
            "priceDollars": 10,
            "code": "bin_m",
            "name": new GameText("BABY_TROLL_PACK")
        }),
        new GemShopEvolvingBundleBase(13, <GemShopEvolvingBundleModel>{
            "shopItem": 0,
            "lowerNumber": 2500,
            "upperNumber": 1000,
            "priceDollars": 10,
            "code": "bin_n",
            "name": new GameText("KING_DOOT_PACK")
        }),
        new GemShopEvolvingBundleBase(14, <GemShopEvolvingBundleModel>{
            "shopItem": 111,
            "lowerNumber": 1250,
            "upperNumber": 750,
            "priceDollars": 5,
            "code": "bin_o",
            "name": new GameText("CLAMMIE_PACK")
        }),
        new GemShopEvolvingBundleBase(15, <GemShopEvolvingBundleModel>{
            "shopItem": 132,
            "lowerNumber": 5250,
            "upperNumber": 2650,
            "priceDollars": 25,
            "code": "bin_p",
            "name": new GameText("MAMA_TROLL_PACK")
        }),
        new GemShopEvolvingBundleBase(16, <GemShopEvolvingBundleModel>{
            "shopItem": 148,
            "lowerNumber": 5300,
            "upperNumber": 2500,
            "priceDollars": 27,
            "code": "bin_q",
            "name": new GameText("GLOWING_PACK")
        }),
        new GemShopEvolvingBundleBase(17, <GemShopEvolvingBundleModel>{
            "shopItem": 149,
            "lowerNumber": 5250,
            "upperNumber": 3000,
            "priceDollars": 34,
            "code": "bin_r",
            "name": new GameText("ANCIENT_PACK")
        })    
]
}
