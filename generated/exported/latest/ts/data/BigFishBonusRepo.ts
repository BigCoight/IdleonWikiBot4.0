import { BigFishBonusModel } from '../model/bigFishBonusModel';

export class BigFishBonusBase { constructor(public index: number, public data: BigFishBonusModel) { } }



export const initBigFishBonusRepo = () => {
    return [    
        new BigFishBonusBase(0, <BigFishBonusModel>{
            "name": "Advice on Life and Death",
            "description": "Well uhh dying is bad. @ +{% faster W7 mob respawn rate",
            "x0": 10,
            "x1": 26
        }),
        new BigFishBonusBase(1, <BigFishBonusModel>{
            "name": "Advice on Being Tired",
            "description": "It feels better to not be. @ +{% Max Stamina in Spelunking",
            "x0": 8,
            "x1": 29
        }),
        new BigFishBonusBase(2, <BigFishBonusModel>{
            "name": "Advice on Sleeping",
            "description": "Don't do it while awake. @ +{% Spelunking AFK Gains",
            "x0": 20,
            "x1": 31
        }),
        new BigFishBonusBase(3, <BigFishBonusModel>{
            "name": "Advice on Murder One",
            "description": "Only do it in video games. @ +{% Kill per Kill in W7",
            "x0": 10,
            "x1": 33
        }),
        new BigFishBonusBase(4, <BigFishBonusModel>{
            "name": "Advice on Being Smart",
            "description": "Use 100% of your brain. @ }x Class EXP Gain",
            "x0": 25,
            "x1": 35
        }),
        new BigFishBonusBase(5, <BigFishBonusModel>{
            "name": "Advice on Materialism",
            "description": "Two things better than one tbh. @ +{% Double Gold Food drop chance",
            "x0": 10,
            "x1": 38
        }),
        new BigFishBonusBase(6, <BigFishBonusModel>{
            "name": "Advice on Settlement",
            "description": "Clear mobs build outpost ez. @ +{% extra mob clear for Royal Guardian",
            "x0": 15,
            "x1": 41
        })    
]
}
