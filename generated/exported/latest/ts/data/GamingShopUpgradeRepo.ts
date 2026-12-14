import { GamingShopUpgradeModel } from '../model/gamingShopUpgradeModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class GamingShopUpgradeBase { constructor(public index: number, public data: GamingShopUpgradeModel) { } }



export const initGamingShopUpgradeRepo = () => {
    return [    
        new GamingShopUpgradeBase(0, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 0,
            "name": "Little Sprinkler",
            "text": "Recharges +{% faster",
            "bonusFormula": "jsround(L)",
            "costFormula": "2 * pow(10, 5) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(1, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "floor(10 * (1 + pow(60 * L / (250 + L), 1.7))) / 10"
            },
            "shop": "import",
            "index": 1,
            "name": "Dirty Shovel",
            "text": "+{% big nugget luck",
            "bonusFormula": "floor(10 * (1 + pow(60 * L / (250 + L), 1.7))) / 10",
            "costFormula": "3 * pow(10, 6) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(2, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "import",
            "index": 2,
            "name": "Autumn Squirrel",
            "text": "+{% acorns found",
            "bonusFormula": "jsround(5 * L)",
            "costFormula": "5 * pow(10, 8) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(3, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 3,
            "name": "Elegant Seashell",
            "text": "+{% ₣ per Rank",
            "bonusFormula": "jsround(L)",
            "costFormula": "1 * pow(10, 12) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(4, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 4,
            "name": "Kitsune Roxie",
            "text": "+{% faster active bonus",
            "bonusFormula": "jsround(L)",
            "costFormula": "15 * pow(10, 14) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(5, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "floor(60 * L / (100 + L) * 10) / 10"
            },
            "shop": "import",
            "index": 5,
            "name": "Bog Log",
            "text": "{% chance for free game",
            "bonusFormula": "floor(60 * L / (100 + L) * 10) / 10",
            "costFormula": "80 * pow(10, 17) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(6, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 6,
            "name": "POiNG Controller",
            "text": "No bonus. It's all skill.",
            "bonusFormula": "jsround(L)",
            "costFormula": "375 * pow(10, 21) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(7, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 7,
            "name": "Immortal Snail",
            "text": "+{% chance for 2x daily mail",
            "bonusFormula": "jsround(L)",
            "costFormula": "611 * pow(10, 27) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(8, <GamingShopUpgradeModel>{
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
            "shop": "import",
            "index": 8,
            "name": "King Rat of Olde",
            "text": "+{% chance to find Crowns",
            "bonusFormula": "jsround(L)",
            "costFormula": "1 * pow(10, 50) / 4 * pow(1.4, L)"
        }),
        new GamingShopUpgradeBase(9, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 1,
                "every": 0,
                "x1": 8,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "shop": "acorn",
            "index": 0,
            "name": "Autumn Squirrel (Upgrade 1)",
            "text": "x{₣",
            "bonusFormula": "1 + 8 * L / (250 + L)",
            "costFormula": "1 + L + 2 * max(0, L - 5)"
        }),
        new GamingShopUpgradeBase(10, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "rat",
            "index": 0,
            "name": "King Rat of Olde (Upgrade 1)",
            "text": "+{% extra King Tokens/hr",
            "bonusFormula": "5 * L",
            "costFormula": "2 * (pow(1.15, L) + L)"
        }),
        new GamingShopUpgradeBase(11, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "pow(3 * L, 0.8)"
            },
            "shop": "acorn",
            "index": 1,
            "name": "Autumn Squirrel (Upgrade 2)",
            "text": "+{% faster",
            "bonusFormula": "pow(3 * L, 0.8)",
            "costFormula": "1 + L + 2 * max(0, L - 5)"
        }),
        new GamingShopUpgradeBase(12, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "rat",
            "index": 1,
            "name": "King Rat of Olde (Upgrade 2)",
            "text": "}x Palette Luck Multi",
            "bonusFormula": "3 * L",
            "costFormula": "2 * (pow(1.15, L) + L)"
        }),
        new GamingShopUpgradeBase(13, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "pow(L, 0.8)"
            },
            "shop": "acorn",
            "index": 2,
            "name": "Autumn Squirrel (Upgrade 3)",
            "text": "Luck by +{%",
            "bonusFormula": "pow(L, 0.8)",
            "costFormula": "4 + L + 3 * max(0, L - 5)"
        }),
        new GamingShopUpgradeBase(14, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "rat",
            "index": 2,
            "name": "King Rat of Olde (Upgrade 3)",
            "text": "}x chance to find Crowns",
            "bonusFormula": "2 * L",
            "costFormula": "2 * (pow(1.15, L) + L)"
        }),
        new GamingShopUpgradeBase(15, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 13,
                "every": 0,
                "x1": 11,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "shop": "mutate",
            "index": 0,
            "name": "Mutation (Upgrade)",
            "text": "Sprouts have a {% chance to evolve each growth cycle, and give more ₣",
            "bonusFormula": "0.13 + 0.11 * L / (150 + L)",
            "costFormula": "(25 + (10 * (L + 1) + pow(L + 1, 2))) * pow(1.3, L)"
        }),
        new GamingShopUpgradeBase(16, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "max(1, pow(1.2, L - 1))"
            },
            "shop": "log",
            "index": 0,
            "name": "Bog Log (Highest Round)",
            "text": "x{₣",
            "bonusFormula": "max(1, pow(1.2, L - 1))",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(17, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "ifless(24, L, min(1, (1 - 0.6 * pow(L - 24, 0.16)) * (1 + 0 / 100) * (1 + 50 * 0 / (3 + 0) / 100)), min(1, (1 - 0.1 * pow(L, 0.71)) * (1 + 0 / 100) * (1 + 110 * 0 / (25 + 0) / 100)))"
            },
            "shop": "snail",
            "index": 0,
            "name": "Immortal Snail (Success Chance)",
            "text": "",
            "bonusFormula": "ifless(24, L, min(1, (1 - 0.6 * pow(L - 24, 0.16)) * (1 + 0 / 100) * (1 + 50 * 0 / (3 + 0) / 100)), min(1, (1 - 0.1 * pow(L, 0.71)) * (1 + 0 / 100) * (1 + 110 * 0 / (25 + 0) / 100)))",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(18, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "ifless(24, L, max(0, (pow(L + (0 - 24), 0.19) - 0.9) / (1 + 60 * 0 / (3 + 0) / 100)), max(0, (pow(L + 1, 0.07) - 1) / (1 + 300 * 0 / (100 + 0) / 100)))"
            },
            "shop": "snail",
            "index": 1,
            "name": "Immortal Snail (Reset Chance If It Fails)",
            "text": "",
            "bonusFormula": "ifless(24, L, max(0, (pow(L + (0 - 24), 0.19) - 0.9) / (1 + 60 * 0 / (3 + 0) / 100)), max(0, (pow(L + 1, 0.07) - 1) / (1 + 300 * 0 / (100 + 0) / 100)))",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(19, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "pow(2, max(0, min(25, L))) * pow(1.5, max(0, min(25, L - 25)))"
            },
            "shop": "snail",
            "index": 2,
            "name": "Immortal Snail (Bits Multiplier)",
            "text": "All sprouts give x{₣",
            "bonusFormula": "pow(2, max(0, min(25, L))) * pow(1.5, max(0, min(25, L - 25)))",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(20, <GamingShopUpgradeModel>{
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
            "shop": "nugget",
            "index": 0,
            "name": "Biggest Gold Nugget",
            "text": "",
            "bonusFormula": "max(1, L)",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(21, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 99,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "palette",
            "index": 0,
            "name": "Palette Screen On",
            "text": "",
            "bonusFormula": "1 + 99 * L",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(22, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "max(1 + pow(L, 0.5) / 100, 1)"
            },
            "shop": "poing",
            "index": 0,
            "name": "POiNG High Score",
            "text": "",
            "bonusFormula": "max(1 + pow(L, 0.5) / 100, 1)",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(23, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "max(1, pow(1.13, L) + (100 * min(10, L) + 50 * max(0, L - 10)) / 100)"
            },
            "shop": "crowns",
            "index": 0,
            "name": "King Rat Crowns Found",
            "text": "You've reclaimed ] of the Rat King's crowns, which gives you a x{₣ multiplier",
            "bonusFormula": "max(1, pow(1.13, L) + (100 * min(10, L) + 50 * max(0, L - 10)) / 100)",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(24, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "power",
                "per": 1.08,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shop": "logbook",
            "index": 0,
            "name": "Log Book Species Discovered",
            "text": "You have discovered ] sprout species, which gives you a x{₣ multiplier",
            "bonusFormula": "max(1, pow(1.08, L) + 0 * L / 100)",
            "costFormula": ""
        }),
        new GamingShopUpgradeBase(25, <GamingShopUpgradeModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "min(1, 0.05 * (1 + 0.5 * 0) * (1 + 0 / 100) * (1 + 0 / 100) * (1 + (0 + (0 + 0)) / 100) * pow(1.5, L))"
            },
            "shop": "crown",
            "index": 0,
            "name": "King Rat of Olde (Crown Chance)",
            "text": "",
            "bonusFormula": "min(1, 0.05 * (1 + 0.5 * 0) * (1 + 0 / 100) * (1 + 0 / 100) * (1 + (0 + (0 + 0)) / 100) * pow(1.5, L))",
            "costFormula": ""
        })    
]
}
