import { ForgeOreModel } from '../model/forgeOreModel';

export class ForgeOreBase { constructor(public index: number, public data: ForgeOreModel) { } }



export const initForgeOreRepo = () => {
    return [    
        new ForgeOreBase(0, <ForgeOreModel>{
            "item": "Copper",
            "bar": "CopperBar",
            "oresPerBar": 2,
            "secondsPerBar": 15
        }),
        new ForgeOreBase(1, <ForgeOreModel>{
            "item": "Iron",
            "bar": "IronBar",
            "oresPerBar": 4,
            "secondsPerBar": 30
        }),
        new ForgeOreBase(2, <ForgeOreModel>{
            "item": "Gold",
            "bar": "GoldBar",
            "oresPerBar": 7,
            "secondsPerBar": 60
        }),
        new ForgeOreBase(3, <ForgeOreModel>{
            "item": "Plat",
            "bar": "PlatBar",
            "oresPerBar": 16,
            "secondsPerBar": 200
        }),
        new ForgeOreBase(4, <ForgeOreModel>{
            "item": "Dementia",
            "bar": "DementiaBar",
            "oresPerBar": 40,
            "secondsPerBar": 400
        }),
        new ForgeOreBase(5, <ForgeOreModel>{
            "item": "Void",
            "bar": "VoidBar",
            "oresPerBar": 100,
            "secondsPerBar": 750
        }),
        new ForgeOreBase(6, <ForgeOreModel>{
            "item": "Lustre",
            "bar": "LustreBar",
            "oresPerBar": 250,
            "secondsPerBar": 1300
        }),
        new ForgeOreBase(7, <ForgeOreModel>{
            "item": "Starfire",
            "bar": "StarfireBar",
            "oresPerBar": 500,
            "secondsPerBar": 2000
        }),
        new ForgeOreBase(8, <ForgeOreModel>{
            "item": "Dreadlo",
            "bar": "DreadloBar",
            "oresPerBar": 1000,
            "secondsPerBar": 3000
        }),
        new ForgeOreBase(9, <ForgeOreModel>{
            "item": "Marble",
            "bar": "MarbleBar",
            "oresPerBar": 3000,
            "secondsPerBar": 5000
        }),
        new ForgeOreBase(10, <ForgeOreModel>{
            "item": "Godshard",
            "bar": "GodshardBar",
            "oresPerBar": 6000,
            "secondsPerBar": 10000
        }),
        new ForgeOreBase(11, <ForgeOreModel>{
            "item": "Prehistrium",
            "bar": "PrehistriumBar",
            "oresPerBar": 20000,
            "secondsPerBar": 15000
        })    
]
}
