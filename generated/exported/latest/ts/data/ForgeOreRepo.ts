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
        }),
        new ForgeOreBase(12, <ForgeOreModel>{
            "item": "Ore1",
            "bar": "Ore1Bar",
            "oresPerBar": 2,
            "secondsPerBar": 25000
        }),
        new ForgeOreBase(13, <ForgeOreModel>{
            "item": "Ore2",
            "bar": "Ore2Bar",
            "oresPerBar": 2,
            "secondsPerBar": 50000
        }),
        new ForgeOreBase(14, <ForgeOreModel>{
            "item": "Ore3",
            "bar": "Ore3Bar",
            "oresPerBar": 2,
            "secondsPerBar": 100000
        }),
        new ForgeOreBase(15, <ForgeOreModel>{
            "item": "Ore4",
            "bar": "Ore4Bar",
            "oresPerBar": 2,
            "secondsPerBar": 250000
        }),
        new ForgeOreBase(16, <ForgeOreModel>{
            "item": "Ore5",
            "bar": "Ore5Bar",
            "oresPerBar": 2,
            "secondsPerBar": 1000000
        }),
        new ForgeOreBase(17, <ForgeOreModel>{
            "item": "Ore6",
            "bar": "Ore6Bar",
            "oresPerBar": 2,
            "secondsPerBar": 2000000
        }),
        new ForgeOreBase(18, <ForgeOreModel>{
            "item": "Ore7",
            "bar": "Ore7Bar",
            "oresPerBar": 2,
            "secondsPerBar": 5000000
        }),
        new ForgeOreBase(19, <ForgeOreModel>{
            "item": "Ore8",
            "bar": "Ore8Bar",
            "oresPerBar": 2,
            "secondsPerBar": 10000000
        }),
        new ForgeOreBase(20, <ForgeOreModel>{
            "item": "Ore9",
            "bar": "Ore9Bar",
            "oresPerBar": 2,
            "secondsPerBar": 30000000
        }),
        new ForgeOreBase(21, <ForgeOreModel>{
            "item": "Ore10",
            "bar": "Ore10Bar",
            "oresPerBar": 2,
            "secondsPerBar": 125000000
        }),
        new ForgeOreBase(22, <ForgeOreModel>{
            "item": "Ore11",
            "bar": "Ore11Bar",
            "oresPerBar": 2,
            "secondsPerBar": 250000000
        }),
        new ForgeOreBase(23, <ForgeOreModel>{
            "item": "Ore12",
            "bar": "Ore12Bar",
            "oresPerBar": 2,
            "secondsPerBar": 800000000
        }),
        new ForgeOreBase(24, <ForgeOreModel>{
            "item": "Ore13",
            "bar": "Ore13Bar",
            "oresPerBar": 2,
            "secondsPerBar": 1200000000
        }),
        new ForgeOreBase(25, <ForgeOreModel>{
            "item": "Ore14",
            "bar": "Ore14Bar",
            "oresPerBar": 2,
            "secondsPerBar": 2000000000
        })    
]
}
