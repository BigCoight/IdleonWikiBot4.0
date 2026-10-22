import { GodRankTermModel } from '../model/godRankTermModel';

export class GodRankTermBase { constructor(public index: number, public data: GodRankTermModel) { } }



export const initGodRankTermRepo = () => {
    return [    
        new GodRankTermBase(0, <GodRankTermModel>{
            "block": "DamageDealed",
            "key": "Max",
            "by": "getbonus2(1, 507, -1)",
            "past": 0,
            "form": "times",
            "scale": 1,
            "unless": []
        }),
        new GodRankTermBase(1, <GodRankTermModel>{
            "block": "DamageDealed",
            "key": "Max",
            "by": "Thingies(\"CoralKidUpgBonus\", 11, 0) / 100 + 1",
            "past": 25,
            "form": "power",
            "scale": 1,
            "unless": []
        }),
        new GodRankTermBase(2, <GodRankTermModel>{
            "block": "ExpMulti",
            "key": "0",
            "by": "Thingies(\"CoralKidUpgBonus\", 2, 0) / 100 + 1",
            "past": 0,
            "form": "power",
            "scale": 1,
            "unless": []
        }),
        new GodRankTermBase(3, <GodRankTermModel>{
            "block": "Divinity",
            "key": "BlesssBonus",
            "by": "Ninja(\"EmporiumBonus\", 33, 0)",
            "past": 0,
            "form": "times",
            "scale": 0.05,
            "unless": [
                2
            ]
        }),
        new GodRankTermBase(4, <GodRankTermModel>{
            "block": "Divinity",
            "key": "DivPerHr_EXP",
            "by": "10",
            "past": 0,
            "form": "times",
            "scale": 1,
            "unless": []
        })    
]
}
