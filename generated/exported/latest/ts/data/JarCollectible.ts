import { GameText } from '../model/gameText';
import { JarCollectibleRowModel } from '../model/jarCollectibleRowModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class JarCollectibleRowBase { constructor(public index: number, public data: JarCollectibleRowModel) { } }



export const initJarCollectible = () => {
    return [    
        new JarCollectibleRowBase(0, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 0,
            "name": new GameText("ABNORMAL RUPIE"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("Rupies found are worth +{% more. @ Current Rupie Value:$"),
            "page": 1
        }),
        new JarCollectibleRowBase(1, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 1,
            "name": new GameText("SAPPHIRE DROPLET"),
            "bonusPerLevel": 10,
            "unreadValue2": "Filler",
            "description": new GameText("Jar production rate is +{% faster."),
            "page": 1
        }),
        new JarCollectibleRowBase(2, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "name": new GameText("EFFERVESCENT DIAMOND"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to find Opals in Tall Jars."),
            "page": 1
        }),
        new JarCollectibleRowBase(3, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "name": new GameText("TORTOLE ROCK"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("All rupies found are worth a whopping }x more!"),
            "page": 1
        }),
        new JarCollectibleRowBase(4, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "name": new GameText("NATURAL PEARL"),
            "bonusPerLevel": 15,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 1
        }),
        new JarCollectibleRowBase(5, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 5,
            "name": new GameText("AMETHYST HEARTSTONE"),
            "bonusPerLevel": 10,
            "unreadValue2": "Filler",
            "description": new GameText("All skilling caverns require {% less Resources to get opals!"),
            "page": 1
        }),
        new JarCollectibleRowBase(6, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "name": new GameText("AMBER SQUARE"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("Rupies found are worth +{% more."),
            "page": 1
        }),
        new JarCollectibleRowBase(7, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "name": new GameText("VERDANT THORNS"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to find new Collectibles."),
            "page": 1
        }),
        new JarCollectibleRowBase(8, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 8,
            "name": new GameText("VIOLENT VIOLETS"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("All buckets get }x Bucket Fill Rate!"),
            "page": 1
        }),
        new JarCollectibleRowBase(9, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 9,
            "name": new GameText("BLUE FABERGE EGG"),
            "bonusPerLevel": 15,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to enchant a Collectible"),
            "page": 1
        }),
        new JarCollectibleRowBase(10, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 10,
            "name": new GameText("SHADOW PRISM"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 1
        }),
        new JarCollectibleRowBase(11, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 11,
            "name": new GameText("BIG BEEF ROCK"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("}x faster Bell Ring Rate!"),
            "page": 1
        }),
        new JarCollectibleRowBase(12, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 12,
            "name": new GameText("EMERALD ORE"),
            "bonusPerLevel": 30,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 1
        }),
        new JarCollectibleRowBase(13, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 13,
            "name": new GameText("DAWN PRISM"),
            "bonusPerLevel": 30,
            "unreadValue2": "Filler",
            "description": new GameText("Rupies found are worth +{% more."),
            "page": 1
        }),
        new JarCollectibleRowBase(14, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 14,
            "name": new GameText("SWAMPSTONE"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to find Opals in Tall Jars."),
            "page": 1
        }),
        new JarCollectibleRowBase(15, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 15,
            "name": new GameText("FROST SPIRESTONE"),
            "bonusPerLevel": 12,
            "unreadValue2": "Filler",
            "description": new GameText("Jar production rate is +{% faster."),
            "page": 1
        }),
        new JarCollectibleRowBase(16, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 16,
            "name": new GameText("ROSEMERALD"),
            "bonusPerLevel": 10,
            "unreadValue2": "Filler",
            "description": new GameText("}x Faster study rate for villager Bolaia"),
            "page": 2
        }),
        new JarCollectibleRowBase(17, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 17,
            "name": new GameText("BLOOD GLASS"),
            "bonusPerLevel": 40,
            "unreadValue2": "Filler",
            "description": new GameText("All rupies found are worth a whopping }x more!"),
            "page": 2
        }),
        new JarCollectibleRowBase(18, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 18,
            "name": new GameText("SUNRISE DIAMOND"),
            "bonusPerLevel": 25,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to enchant a Collectible"),
            "page": 2
        }),
        new JarCollectibleRowBase(19, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 19,
            "name": new GameText("MINCERAFT GEM"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("+{% Monument AFK Gain rate."),
            "page": 2
        }),
        new JarCollectibleRowBase(20, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 20,
            "name": new GameText("CRIMSON SPADE"),
            "bonusPerLevel": 20,
            "unreadValue2": "Filler",
            "description": new GameText("The harp produces }x more Notes!"),
            "page": 2
        }),
        new JarCollectibleRowBase(21, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 35,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 21,
            "name": new GameText("STAINED GLASSDROP"),
            "bonusPerLevel": 35,
            "unreadValue2": "Filler",
            "description": new GameText("Rupies found are worth +{% more."),
            "page": 2
        }),
        new JarCollectibleRowBase(22, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 32,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 22,
            "name": new GameText("TABULA RASASTONE"),
            "bonusPerLevel": 32,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 2
        }),
        new JarCollectibleRowBase(23, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 23,
            "name": new GameText("DEEP BLUE SQUARE"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("+{% Gambit PTS"),
            "page": 2
        }),
        new JarCollectibleRowBase(24, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 24,
            "name": new GameText("EARTHBOUND GEODE"),
            "bonusPerLevel": 15,
            "unreadValue2": "Filler",
            "description": new GameText("Jar production rate is +{% faster."),
            "page": 2
        }),
        new JarCollectibleRowBase(25, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 25,
            "name": new GameText("INFERNO DROPLET"),
            "bonusPerLevel": 40,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to find new Collectibles."),
            "page": 2
        }),
        new JarCollectibleRowBase(26, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 26,
            "name": new GameText("OCTOGONAL GEM"),
            "bonusPerLevel": 30,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to enchant a Collectible"),
            "page": 2
        }),
        new JarCollectibleRowBase(27, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 32,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 27,
            "name": new GameText("SOLARFANG"),
            "bonusPerLevel": 32,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to find Opals in Tall Jars."),
            "page": 2
        }),
        new JarCollectibleRowBase(28, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 28,
            "name": new GameText("MYSTIC ORE"),
            "bonusPerLevel": 50,
            "unreadValue2": "Filler",
            "description": new GameText("All rupies found are worth a whopping }x more!"),
            "page": 2
        }),
        new JarCollectibleRowBase(29, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 38,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 29,
            "name": new GameText("ARCANE PRISM"),
            "bonusPerLevel": 38,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 2
        }),
        new JarCollectibleRowBase(30, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 30,
            "name": new GameText("MURKY FABREGE EGG"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("+{% Gambit PTS"),
            "page": 2
        }),
        new JarCollectibleRowBase(31, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 31,
            "name": new GameText("CORPORE ROCK"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("Boosts a future cavern... futuuure..!"),
            "page": 2
        }),
        new JarCollectibleRowBase(32, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 32,
            "name": new GameText("TWILIGHT PRISM"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("Boosts a future cavern... futuuure..!"),
            "page": 2
        }),
        new JarCollectibleRowBase(33, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 33,
            "name": new GameText("TEWBALL ORBSTONE"),
            "bonusPerLevel": 40,
            "unreadValue2": "Filler",
            "description": new GameText("Rupies found are worth +{% more."),
            "page": 2
        }),
        new JarCollectibleRowBase(34, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 34,
            "name": new GameText("MAD MUSCLE ROCK"),
            "bonusPerLevel": 40,
            "unreadValue2": "Filler",
            "description": new GameText("}x higher chance to enchant a Collectible"),
            "page": 2
        }),
        new JarCollectibleRowBase(35, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 35,
            "name": new GameText("SUNROOT SPLINTERS"),
            "bonusPerLevel": 40,
            "unreadValue2": "Filler",
            "description": new GameText("All villagers gain +{% more EXP."),
            "page": 2
        }),
        new JarCollectibleRowBase(36, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 36,
            "name": new GameText("TWISTED RUPIE"),
            "bonusPerLevel": 75,
            "unreadValue2": "Filler",
            "description": new GameText("}x faster Bell Ring Rate!"),
            "page": 2
        }),
        new JarCollectibleRowBase(37, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 37,
            "name": new GameText("OVERLOADED RELIC"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("Boosts a future cavern... futuuure..!"),
            "page": 2
        }),
        new JarCollectibleRowBase(38, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 38,
            "name": new GameText("SUNBURST PEARL"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("Boosts a future cavern... futuuure..!"),
            "page": 2
        }),
        new JarCollectibleRowBase(39, <JarCollectibleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 39,
            "name": new GameText("BLOODFANG SPIRES"),
            "bonusPerLevel": 1,
            "unreadValue2": "Filler",
            "description": new GameText("Boosts a future cavern... futuuure..!"),
            "page": 2
        })    
]
}
