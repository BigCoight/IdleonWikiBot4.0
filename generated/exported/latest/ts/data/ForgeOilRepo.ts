import { ForgeOilModel } from '../model/forgeOilModel';

export class ForgeOilBase { constructor(public index: number, public data: ForgeOilModel) { } }



export const initForgeOilRepo = () => {
    return [    
        new ForgeOilBase(0, <ForgeOilModel>{
            "item": "OilBarrel1",
            "effect": "SpeedForge",
            "boost": 15,
            "consumed": 75
        }),
        new ForgeOilBase(1, <ForgeOilModel>{
            "item": "OilBarrel2",
            "effect": "DoubleBarsForge",
            "boost": 20,
            "consumed": 60
        }),
        new ForgeOilBase(2, <ForgeOilModel>{
            "item": "OilBarrel3",
            "effect": "SpeedForge",
            "boost": 30,
            "consumed": 30
        }),
        new ForgeOilBase(3, <ForgeOilModel>{
            "item": "OilBarrel4",
            "effect": "SpeedForge",
            "boost": 999,
            "consumed": 200
        }),
        new ForgeOilBase(4, <ForgeOilModel>{
            "item": "OilBarrel5",
            "effect": "SpeedForge",
            "boost": 10,
            "consumed": 30
        }),
        new ForgeOilBase(5, <ForgeOilModel>{
            "item": "OilBarrel6",
            "effect": "DoubleBarsForge",
            "boost": 40,
            "consumed": 50
        }),
        new ForgeOilBase(6, <ForgeOilModel>{
            "item": "OilBarrel7",
            "effect": "DoubleBarsForge",
            "boost": 60,
            "consumed": 30
        })    
]
}
