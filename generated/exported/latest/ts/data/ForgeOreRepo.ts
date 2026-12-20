import { ForgeOreModel } from '../model/forgeOreModel';
import { GameText } from '../model/gameText';

export class ForgeOreBase { constructor(public index: number, public data: ForgeOreModel) { } }



export const initForgeOreRepo = () => {
    return [    
        new ForgeOreBase(0, <ForgeOreModel>{
            "item": "Copper",
            "bar": "CopperBar",
            "barName": new GameText("Copper_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 15
        }),
        new ForgeOreBase(1, <ForgeOreModel>{
            "item": "Iron",
            "bar": "IronBar",
            "barName": new GameText("Iron_Bar"),
            "oresPerBar": 4,
            "secondsPerBar": 30
        }),
        new ForgeOreBase(2, <ForgeOreModel>{
            "item": "Gold",
            "bar": "GoldBar",
            "barName": new GameText("Gold_Bar"),
            "oresPerBar": 7,
            "secondsPerBar": 60
        }),
        new ForgeOreBase(3, <ForgeOreModel>{
            "item": "Plat",
            "bar": "PlatBar",
            "barName": new GameText("Platinum_Bar"),
            "oresPerBar": 16,
            "secondsPerBar": 200
        }),
        new ForgeOreBase(4, <ForgeOreModel>{
            "item": "Dementia",
            "bar": "DementiaBar",
            "barName": new GameText("Dementia_Bar"),
            "oresPerBar": 40,
            "secondsPerBar": 400
        }),
        new ForgeOreBase(5, <ForgeOreModel>{
            "item": "Void",
            "bar": "VoidBar",
            "barName": new GameText("Void_Bar"),
            "oresPerBar": 100,
            "secondsPerBar": 750
        }),
        new ForgeOreBase(6, <ForgeOreModel>{
            "item": "Lustre",
            "bar": "LustreBar",
            "barName": new GameText("Lustre_Bar"),
            "oresPerBar": 250,
            "secondsPerBar": 1300
        }),
        new ForgeOreBase(7, <ForgeOreModel>{
            "item": "Starfire",
            "bar": "StarfireBar",
            "barName": new GameText("Starfire_Bar"),
            "oresPerBar": 500,
            "secondsPerBar": 2000
        }),
        new ForgeOreBase(8, <ForgeOreModel>{
            "item": "Dreadlo",
            "bar": "DreadloBar",
            "barName": new GameText("Dreadlo_Bar"),
            "oresPerBar": 1000,
            "secondsPerBar": 3000
        }),
        new ForgeOreBase(9, <ForgeOreModel>{
            "item": "Marble",
            "bar": "MarbleBar",
            "barName": new GameText("Marble_Bar"),
            "oresPerBar": 3000,
            "secondsPerBar": 5000
        }),
        new ForgeOreBase(10, <ForgeOreModel>{
            "item": "Godshard",
            "bar": "GodshardBar",
            "barName": new GameText("Godshard_Bar"),
            "oresPerBar": 6000,
            "secondsPerBar": 10000
        }),
        new ForgeOreBase(11, <ForgeOreModel>{
            "item": "Prehistrium",
            "bar": "PrehistriumBar",
            "barName": new GameText("Prehistrium_Bar"),
            "oresPerBar": 20000,
            "secondsPerBar": 15000
        }),
        new ForgeOreBase(12, <ForgeOreModel>{
            "item": "Ore1",
            "bar": "Ore1Bar",
            "barName": new GameText("Sparkie_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 25000
        }),
        new ForgeOreBase(13, <ForgeOreModel>{
            "item": "Ore2",
            "bar": "Ore2Bar",
            "barName": new GameText("Flintil_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 50000
        }),
        new ForgeOreBase(14, <ForgeOreModel>{
            "item": "Ore3",
            "bar": "Ore3Bar",
            "barName": new GameText("Lunarite_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 100000
        }),
        new ForgeOreBase(15, <ForgeOreModel>{
            "item": "Ore4",
            "bar": "Ore4Bar",
            "barName": new GameText("Celestium_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 250000
        }),
        new ForgeOreBase(16, <ForgeOreModel>{
            "item": "Ore5",
            "bar": "Ore5Bar",
            "barName": new GameText("Faberge_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 1000000
        }),
        new ForgeOreBase(17, <ForgeOreModel>{
            "item": "Ore6",
            "bar": "Ore6Bar",
            "barName": new GameText("Vampirium_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 2000000
        }),
        new ForgeOreBase(18, <ForgeOreModel>{
            "item": "Ore7",
            "bar": "Ore7Bar",
            "barName": new GameText("Glausse_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 5000000
        }),
        new ForgeOreBase(19, <ForgeOreModel>{
            "item": "Ore8",
            "bar": "Ore8Bar",
            "barName": new GameText("Evermere_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 10000000
        }),
        new ForgeOreBase(20, <ForgeOreModel>{
            "item": "Ore9",
            "bar": "Ore9Bar",
            "barName": new GameText("Molt_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 30000000
        }),
        new ForgeOreBase(21, <ForgeOreModel>{
            "item": "Ore10",
            "bar": "Ore10Bar",
            "barName": new GameText("Bauble_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 125000000
        }),
        new ForgeOreBase(22, <ForgeOreModel>{
            "item": "Ore11",
            "bar": "Ore11Bar",
            "barName": new GameText("Gemerald_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 250000000
        }),
        new ForgeOreBase(23, <ForgeOreModel>{
            "item": "Ore12",
            "bar": "Ore12Bar",
            "barName": new GameText("Topazium_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 800000000
        }),
        new ForgeOreBase(24, <ForgeOreModel>{
            "item": "Ore13",
            "bar": "Ore13Bar",
            "barName": new GameText("Quartz_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 1200000000
        }),
        new ForgeOreBase(25, <ForgeOreModel>{
            "item": "Ore14",
            "bar": "Ore14Bar",
            "barName": new GameText("Behemoure_Bar"),
            "oresPerBar": 2,
            "secondsPerBar": 2000000000
        })    
]
}
